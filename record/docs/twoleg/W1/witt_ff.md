# TWOLEG W1: Witt ghost graphs over F_q[t] versus Weil's C×C (tl-witt-ff, 2026-10-13)

**Summary (6 lines)**
1. **Definition (CITED).** The function-field analogue of Borger's square is W_S(S): Borger's E-typical Witt vectors W_{R,E} with R = F_q[t] (or O(C−∞)) and E = all closed points (0801.1691 §1; 0906.3146 §7.1-7.3). The ghost graphs Γ_D are indexed by effective divisors D, with Frobenius lifts ψ_P lifting x ↦ x^{q^{deg P}}. The Carlitz module is NOT the square: it is a Λ-structure on A¹ (0906.3146 §7.8), the analogue of the toric x ↦ x^p, and here it is used only as a source of Witt vectors.
2. **Ghost intersections (PROVED + COMPUTED).** Γ_f ∩ Γ_g = Spec R/P^{1+min(v_P f, v_P g)} when g/f = P^{±k}, and is empty otherwise. This is exactly the Z pattern with p ↦ P and log p ↦ deg P·log q. 1,710 pairs agree for q = 2, 3, 5. The Δ-row is Λ_FF(f) = deg P on f = P^k. Summed over deg f = n it gives q^n for R = F_q[t], and N_n − 1 for the genus-2 curve over F₅. With base S = C projective, Borger's §7.2 allows ∞ as an ordinary closed point, and the sum is **exactly N_n** (= q^n + 1 for P¹; = 3, 31, 117, 619 for genus 2).
3. **The FF map to Weil's square (CITED, plus PROVED/COMPUTED refinement).** Borger 0906.3146 §7.3-7.4 gives W_S(S) → S ×_k S with Γ_D ↦ Γ_{Fr^{deg D}}. It is not a monomorphism and has Zariski-dense image. I add the gluing:
   - In the image, Γ_a ∩ Γ_b = ∏_{deg P | b−a} P^{q^a}. This is Weil's multiplicity q^a (COMPUTED).
   - W itself glues only to order 1 + v_P(f) and separates labels of equal degree.
   - The map exists because Teichmüller is additive in characteristic p. Over Z it has no analogue (Borger: "essential use of equal characteristic").
4. **Off the Δ-row there is no match (PROVED).**
   - The local multiplicity is 1 + v_P(f) instead of q^{deg f}. This is the FF form of the Q gap "1 + v_p(m) vs m".
   - The degree-aggregated Witt matrix is not Toeplitz (defect 0.71, 0.58, 0.45 for q = 2, 3, 5); Weil's is exactly Toeplitz.
   - The normalised Witt Gram is indefinite, with inertia roughly balanced, e.g. (51, 59, 17) on 127 labels.
5. **Missing (PROVED):**
   - the fibres f₁, f₂ (for g = 0 these carry Weil's ENTIRE Gram, which has rank 2 and signature (1,1));
   - Δ² = 2 − 2g. The conormal of Δ in Spec W is torsion of length Σ_{f≠1} Γ₁·Γ_f, so there is no normal line bundle and no intrinsic term (COMPUTED |I/I²| = lcm(1..N), Z model);
   - every ample class and RR, since Spec W is 1-dimensional.
   - The ∞ term is recovered in FF only because ∞ is a closed point with finite residue field; over Q, ∞ cannot enter a Λ-structure.
6. **Verdict: PARTIAL match, and the Witt square is NOT Weil's square. STOP the Witt route as T3's ambient surface.** What survives is the Δ-row (a derived prime side, plus ∞ in FF) and the reality of the entries (G5). Everything sign-bearing (fibres, Δ², the q^a multiplicities, ampleness) comes in FF from S ×_k S over the absolute point Spec k. W_S(S) only maps densely into that. Borger says no arithmetic analogue of Spec k is known. conjecture1_proved = False.

AI work (one agent of this session), not reviewed by a human or by an agent of another session. No Lean, no git. Labels:
- PROVED: argument given here, or an elementary standard fact.
- COMPUTED: script in `W1/scripts/`, output in `W1/out/`.
- CITED: read in the saved source; file and line given.
- CONJECTURED.
- UNVERIFIED: not read in a primary source.

Sources read: Borger 0801.1691 ("Basic geometry of Witt vectors I") §1, §2.6, §3.7-3.9 and l.80-130; Borger 0906.3146 ("Λ-rings and the field with one element") §7.1-7.8; Borger 1006.0092, introduction only. All are in `twoleg/A/refs/global2/`. I also read the team inputs `gates/gate0.md`, `A/landscape.md` §1 and §4.6, `A/scripts/witt_graphs.py` and `B/local.md` §1.

NOT read (UNVERIFIED for anything attributed to them): Anderson's and Thakur's Carlitz/Drinfeld Witt-type constructions, Borger–Wieland "Plethystic algebra", and Drinfeld 1976 and Hazewinkel (18.6.13), which are cited only through Borger's sentence naming them.

---

## 1. The right definition

**1.1 Borger's E-typical Witt vectors (CITED, 0801.1691 l.92-130, §1.2-1.12).** The data are:
- R, a Dedekind domain;
- E, a family of pairwise coprime "supramaximal" ideals: maximal with finite residue field, or the unit ideal. The unit ideal is allowed "only so that a supramaximal ideal remains supramaximal after any localization" (l.352-353);
- N(E) = ⊕_E N, the index monoid.

A Λ_{R,E}-structure on an E-flat R-algebra is a family of commuting R-algebra endomorphisms ψ_m, where ψ_m reduces mod m to x ↦ x^{#R/m} (§1.6). W^{fl}_{R,E}(A) is the largest ψ-stable sub-R-algebra of the ghost ring A^{N(E)} that is a Λ-ring (§1.8). It is the cofree Λ-ring, i.e. the right adjoint of the forgetful functor (Prop 1.9(c)). The ghost map is w: W(A) → ∏_{N(E)} A (§1.14).

Borger states that the theory includes "less common variants of the p-typical ones due to Drinfeld and to Hazewinkel" (l.87). These are the ramified Witt vectors, the single-prime FF case (also 1006.0092 l.72). He also notes: "if the integer q_α maps to 0 in R, for example when R is a ring of integers in a function field, then δ_α is additive" (l.795-796).

**1.2 The function-field square (CITED, 0906.3146 §7.1-7.3, l.1214-1312).** Borger allows "S a scheme of finite type over Z, and E a set of regular closed points of codimension 1"; a Λ_{S,E}-action is a family of commuting ψ_s agreeing with the q_s-power Frobenius on the fibre over s (l.1214-1222). "The general theory works just as well when S is arbitrary" (l.1225). §7.2 treats S as a smooth, geometrically connected curve over k = F_q and builds the factorisation Sp_S → Sp_{F₁^S} → Sp_{Spec k}.

So the FF analogue of "Spec Z ×_{F₁} Spec Z := Spec W(Z)" is **W_S(S)**:
- **affine case:** S = Spec F_q[t], or S = C − ∞ for the genus-2 curve;
- **projective case:** S = C itself.

The labels N(E) are the effective divisors D on S; for S = A¹ these are the monic f ∈ F_q[t]. The ghost graphs are Γ_D := Spec of the ghost component w_D: W_S(S) → O_S. Everything in this report is about this object. (DEFINITION as in Borger; the identification "this is the FF analogue of Borger's square" is Borger's own framework, 0906.3146 §1.2 and §7.)

**1.3 Where the Carlitz module sits (CITED, 0906.3146 §7.8, l.1413-1435).** A rank-1 Drinfeld module ϕ gives a Λ_S-structure on G_a with ψ_s = ϕ(Π_s). For Carlitz, "ψ_m is ρ(f(t)), where f(t) denotes the monic generator of m" (l.1431-1433). These "Drinfeld Λ_S-structures" do not descend to Spec k (l.1434-1438). So Carlitz is the FF analogue of the toric Λ-ring Z[x] with ψ_p(x) = x^p. It is an object OVER F₁^S, not the square. In the scripts it serves as an independent source of Witt vectors via the universal property (§2.3).

**1.4 The Λ-structure on R itself (PROVED).** id_R is a Λ_{R,E}-structure, because R/P = F_{|P|} and x^{|P|} = x there. This is the analogue of Z with ψ_p = id.

## 2. Ghost graphs and their intersections

**2.1 Dwork characterisation (PROVED; consistent with CITED 0801.1691 §3.8).** For R = F_q[t] or any Dedekind R with finite residue fields, E = all maximal ideals and trivial ψ on R:

  W^{fl}(R) = S := { (a_D) ∈ R^{N(E)} : a_{D+P} ≡ a_D mod P^{1+v_P(D)} for all D and all P ∈ E }.

- *S ⊆ W.* S is a subring, stable under ψ_P (the shift D ↦ D + P). For a ∈ S, put c_D := (a_{D+P} − a_D^{|P|})/P. Then c ∈ S:
  - at P′ ≠ P, both terms satisfy the P′-congruences;
  - at P, a_{D+2P} − a_{D+P} ≡ 0 mod P^{2+v} and a_{D+P}^{|P|} − a_D^{|P|} = (a_{D+P} − a_D)^{|P|} ≡ 0 mod P^{|P|(1+v)}, with |P|(1+v) ≥ 2 + v.

  So S is a Λ-ring, and S ⊆ W by maximality.
- *W ⊆ S.* Write ψ_P(x) = x^{|P|} + P·δ_P(x) with δ_P(x) ∈ W. Induct on v_P(D):
  - for v = 0, a_{D+P} ≡ a_D^{|P|} ≡ a_D mod P;
  - for D = D′ + P, a_{D+P} − a_D = (a_D − a_{D′})^{|P|} + P(d_D − d_{D′}). Both terms are divisible by P^{1+v_P(D)}: the second by induction applied to d = δ_P(x) ∈ W, the first since |P|(1 + v_P(D′)) ≥ 1 + v_P(D). □

  In characteristic p the key step "a ≡ b mod P^k ⇒ a^{|P|} ≡ b^{|P|} mod P^{k+1}" holds in the much stronger form P^{k|P|}, but W is cut out by the weakest congruence, so the exponents are the same as over Z.
- Single prime, CITED: Borger 3.8 (l.1275-1278) gives W_{R,m,n}(R) = R[x₁..x_n]/(x_i x_j − π^i x_j) with x_i = V_π^i(1). Its ghost vectors are ⟨π^i·1[k ≥ i]⟩ (§3.7, l.1248-1257), whose R-span is exactly {a_{k+1} ≡ a_k mod π^{k+1}}.

**2.2 Intersection ideals (PROVED).** Let N(f,g) := {a_g − a_f : a ∈ W(R)}. This is an ideal, because the image of (w_f, w_g) is a subring of R² that contains the diagonal.

  N(f,g) = P^{1 + min(v_P f, v_P g)} if g/f = P^{±k} (k ≥ 1), and N(f,g) = R otherwise.

- *⊆:* chain the congruences along f, fP, …, fP^k.
- *⊇:* e^{P,j} := ghost(V_P^j(1)) = ⟨P^j·1[v_P(D) ≥ j]⟩ lies in S. With j = 1 + min, it gives a_g − a_f = P^{1+min}.
- *Not a chain:* if g/f is not a prime power, then f and g differ at two primes P₁, P₂. For every prime P, some e^{P_i, j} gives a difference P_i^{j}, which is a unit at P. So N(f,g) lies in no prime and N(f,g) = R.

So **Γ_f ∩ Γ_g = Spec R/P^{1+min}**. Its F_q-length is (1 + min(v_P f, v_P g))·deg P, and "log size" multiplies that by log q. This is A §4.6's Z result verbatim, with p ↦ P and log p ↦ deg P·log q. The same proof works for O(C − ∞) of the genus-2 curve: everything is local at P, and principality is not needed (Borger 1.1-1.2).

**2.3 COMPUTED (`scripts/w1_ghost_ff.py` → `out/w1_ghost_ff.txt`; q = 2, 3, 5 with deg ≤ 4, 3, 2; 31, 40, 31 labels).**
- (1) Witt vectors produced *independently of S* via the universal property: the Λ-ring R[x₁, x₂] with ψ_P(x₁) = C_P(x₁) (Carlitz) and ψ_P(x₂) = x₂^{|P|} (Teichmüller), evaluated at random points. These satisfy all the congruences: 1380/1380, 1416/1416 and 960/960.
- (1c) The Λ-closure of S, i.e. (ψ_P a − a^{|P|})/P ∈ S, holds in 96/96, 168/168 and 180/180 cases.
- (2) The gcd over samples equals the closed form on **465/465, 780/780 and 465/465 pairs** (69, 74 and 45 non-trivial).
- (3) Side finding: Carlitz and Teichmüller vectors ALONE generate a strictly smaller ideal on 315/465 pairs (q = 2). For example, C_g(r) ≡ r mod t(t+1) for g = t² + t + 1 over F₂. These are the FF analogue of the "r^n ≡ r mod p when (p−1) | (n−1)" coincidences of toric elements. The full W needs the V_P-type vectors.

**2.4 The Δ-row (PROVED; COMPUTED in `w1_gram_ff.py` A1, A5, A7, B3).** Γ₁·Γ_f = deg P if f = P^k, and 0 otherwise. This is the FF von Mangoldt function Λ_FF(f) (in units of log q). Normalised by |f|^{−1/2}, it is the prime-side coefficient Λ_FF(f)|f|^{−1/2}, exactly as Λ(n)n^{−1/2} over Z. Aggregated by degree:
- **S = A¹:** Σ_{deg f = n} Λ_FF(f) = Σ_{d|n} d·π_q(d) = q^n. Weil has Δ·Γ_{F^n} = N_n = q^n + 1. **The gap is exactly 1 = deg ∞** for every n and q = 2, 3, 5.
- **S = P¹:** ∞ is one more closed point of degree 1. Borger's §7.1-7.2 allows a non-affine curve S, and in the affine chart without ∞ that point is the unit ideal, which is allowed by l.352 and makes the index free. The row is **exactly N_n = q^n + 1** (COMPUTED, A7).
- **Genus 2 over F₅, S = C − ∞:** the rows are 2, 30, 116, 618 = N_n − 1; Weil has N_n = 3, 31, 117, 619 (brute-forced, matching B). With S = C the rows are **exactly N_n**. They equal q^n − Σα_j^n (checked for n ≤ 4), so the zeros enter through the derived prime side, as over Q.

  Status of the projective-base claim:
  - the per-point lengths are PROVED, since they are local and every point of C is a smooth point with finite residue field;
  - that W_C(C) exists as a global object by gluing charts is CITED-asserted (0906.3146 l.1225, "works just as well when S is arbitrary") but the gluing was NOT checked in a source (UNVERIFIED in detail).
- Ideal counts of O(C − ∞) by degree are 1, 2, 17, 70, matching the coefficients of P(T)/(1 − 5T). Class number 15 (COMPUTED, B4).

## 3. The map from Borger's FF square to Weil's square, and what it does to multiplicities

**3.1 (CITED, 0906.3146 §7.3-7.4, l.1289-1325).** The unit of f_! ⊣ f* is a map

  W_S(T) → S ×_k T,

whose composite with the ghost map is (pr, Fr_T^{deg n}) on the n-th component (l.1296-1305). For T = S, "the image of this map is the union in S ×_k S of the graphs of all powers of the Frobenius map on S. These components are not disjoint." Two distinct closed points of the same degree give distinct components with the same image, "so (7.3.1) is not a monomorphism". "One can also show that (7.3.1) is not an epimorphism" (l.1309-1315). Prop 7.4 adds: "has Zariski dense image" (l.1323-1325).

**3.2 The map in coordinates (PROVED).** For R = F_q[t], let σ: R → W(R) be the structure map (ghost ⟨t⟩) and τ: R → W(R) the Teichmüller map t ↦ [t] (ghost ⟨t^{|f|}⟩, Borger 3.9). τ is a RING map because (a+b)^{|f|} = a^{|f|} + b^{|f|} in characteristic p. Then Φ = σ ⊗ τ: R ⊗_{F_q} R = F_q[x,y] → W(R) satisfies w_f∘Φ: (x,y) ↦ (t, t^{q^{deg f}}). So Φ* sends Γ_f onto the Frobenius graph Γ_{F^{deg f}} (transposed convention), which is Borger's (7.3.2).

  Over Z the analogous τ is only multiplicative: in ghost coordinates, (a+b)^n ≠ a^n + b^n. So there is no ring map Z ⊗ Z → W(Z) of this kind, and no ambient "S ×_k S". Borger says so: "Of course this makes essential use of equal characteristic … we do not know if there is a uniformity property, which is what we would need to create a true arithmetic analogue of the base point Spec k" (l.1405-1409).

**3.3 Gluing multiplicities: image versus W (COMPUTED, `w1_ghost_ff.py` (3); PROVED by factoring).**
- In the image Spec Φ(R⊗R) = ∪_n Γ_{F^n} ⊂ A¹ × A¹, the ideal of Γ_a ∩ Γ_b is generated by t^{q^b} − t^{q^a} = (t^{q^{b−a}} − t)^{q^a} = ∏_{deg P | b−a} P^{q^a}. This holds for all a < b ≤ D and q = 2, 3, 5. Its length is q^a·q^{b−a} = q^b, which is Weil's affine Γ_a·Γ_b. On a smooth surface the intersection number of two curves meeting properly is the length of their scheme-theoretic intersection. So the image curve carries Weil's graph-graph numbers, with local multiplicity q^a = the inseparable degree of F^a.
- In W itself, the lift pair (f, fP^k) with deg f = a meets only to order 1 + v_P(f) ≤ 1 + a/deg P ≤ q^a. Equality holds only for a = 0, or for a = 1 with q = 2 and f = P linear; for a ≥ 2 the order is always strictly smaller.

So **Spec W_S(S) → ∪Γ_{F^n} is a partial normalisation** (PROVED from the two formulas). It separates the graphs of equal degree and lowers every gluing order from q^{deg f} to 1 + v_P(f). The Weil numbers live on the image inside the surface S ×_k S, not on W. This is the FF form of gate 0's "1 + v_p(m) vs m" mismatch: the degree of F^a, q^a = |f|, is the analogue of m.

## 4. Term-by-term comparison with C × C (C = P¹, then genus 2)

COMPUTED in `scripts/w1_gram_ff.py` → `out/w1_gram_ff.txt`.

| Weil C×C term | value | Witt W_S(S) | status |
|---|---|---|---|
| Δ·Γ_{F^n} (per point x, deg x \| n) | deg x | Γ₀·Γ_{kx} = deg x | **MATCH** (PROVED) |
| Δ·Γ_{F^n} summed | N_n = q^n + 1 | q^n (S = A¹); **q^n + 1 (S = P¹)** | **MATCH with projective base**; gap = ∞ for the affine base (COMPUTED) |
| ∞-place term | +1 in N_n; pole factor (1−T) | present iff ∞ ∈ E, i.e. base S = C | FF only: ∞ has a finite residue field and a Frobenius. Over Q, ∞ is archimedean and cannot be in E. **Not transportable** (PROVED: Borger's E consists of points with finite residue field) |
| Γ_a·Γ_b, local multiplicity | q^a | 1 + v_P(f) | **MISMATCH** (PROVED, §3.3) |
| Γ_a·Γ_b, totals (q=2, P¹ base, a=2: b=3..6) | 12, 20, 36, 68 | 33, 49, 75, 133 | **MISMATCH**; the affine base gives 14, 24, 38, 72 vs Weil-affine 8, 16, 32, 64 (COMPUTED) |
| Toeplitz in b − a (half-density) | exact (B §1.1) | defect 0.71 / 0.58 / 0.45 (q = 2/3/5) | **MISMATCH** (COMPUTED, A6) |
| labels | n ∈ Z (degree) | effective divisors D (finer) | Witt is finer; the map D ↦ deg D is Borger's non-mono (CITED) |
| fibres f₁, f₂, f₁·f₂ = 1, Γ_n·f_i = q^n, 1 | the hyperbolic plane; pole terms | **absent** | (PROVED: Spec W is a 1-dim union of copies of S, with no projections to "the other factor") |
| Δ² = 2 − 2g | 2 (P¹), −2 (genus 2) | **absent** | (PROVED/COMPUTED, §4.1) |
| ample H = f₁ + f₂, RR on the surface, Hodge index | signature (1, ρ−1) | **absent**; normalised Witt Gram indefinite, e.g. (51, 59, 17) on 127 labels for q = 2; (19, 20, 51) on 90 ideals for genus 2 | (COMPUTED) |
| G5 reality / twist sensitivity | entries are real counts | entries are real lengths | **MATCH** (as in A §1.2) |

**Genus 0 is decisive (COMPUTED, A4).** For C = P¹, Γ_n = q^n f₁ + f₂ and Δ = f₁ + f₂. Weil's whole Gram on span{f₁, f₂, e₀..e_K} has **rank 2 and inertia (1, 1, K+1)**, and Δ² = 2: it lives entirely in the fibre plane. Witt has no fibre classes, so it reproduces none of the sign-carrying Gram. What it does reproduce, the Δ-row, is in Weil's picture the consequence Δ·Γ_n = (f₁ + f₂)(q^n f₁ + f₂) = q^n + 1 of the fibre structure. Witt gets it by counting points instead.

**Coincidence, noted so nobody mistakes it for a match.** With the affine base, a = 1, the degree-aggregated Witt row equals Weil's projective row exactly (q·q^n + q both ways). The Witt extra q comes from the q linear primes' chains (1 + v_P(f) − 1 = 1 each), not from ∞. At a = 2 it already fails (14 vs 12 for q = 2).

**4.1 Δ² and the normal direction (PROVED; COMPUTED in the Z model).** Let I = ker(w₁) be the ideal of Δ = Γ₁ in the truncated W.
- *Single prime (from CITED 3.8):* I = (x₁..x_n) and x_i x_j = π^{min(i,j)} x_{max}, so I² = πI and I/I² ≅ (R/P)^n. Its length is n·deg P = Σ_{k≤n} Γ₁·Γ_{P^k}.
- *Big truncation {1..N}, Z model:* |I/I²| = lcm(1..N) = exp Σ_{n≤N} Λ(n) for N = 4, 6, 8, 9, 12 (COMPUTED, part C). The FF case is locally identical with p ↦ P (PROVED: the congruence lattice depends only on the DVR).

So the conormal of Δ is a torsion module whose length is Δ·(all the other graphs). There is no rank-1 normal bundle, and nothing plays deg N_Δ = 2 − 2g. In Weil, Δ·(Δ + Σ others) = (2 − 2g) + Σ; Witt has only the Σ.

## 5. Higher genus (task 3)

G2_F5 (y² = x⁵ + x³ + 3x + 2 over F₅, S = C − ∞, R not a PID, Cl(R) ≅ Pic⁰(C) of order 15):
- **Definition and intersections:** Borger's theory applies, since supramaximal ideals need not be principal (CITED 1.1). §2.1-2.2 go through verbatim, with labels = ideals of R (PROVED).
- **Δ-row:** = N_n − 1 = 2, 30, 116, 618, or N_n with S = C (COMPUTED).
- **Missing:** Δ² = −2, the fibres, the multiplicities 5^a, and B's Weil Gram of signature (1, 5, 12) on 18 classes (rank 2 + 4).
- **Witt Gram:** indefinite, (19, 20, 51) on 90 ideals of degree ≤ 3. It has no rank law tied to the 4 Frobenius eigenvalues. The α_j enter only through the point counts in the Δ-row.

## 6. Verdict

**PARTIAL match. In the decisive sense of gate 0, the Witt square is NOT Weil's square: STOP the Witt route as the source of T3.**

- **Matches (PROVED/COMPUTED):**
  - the Δ-row, per point and aggregated: N_n with a projective base, N_n − 1 with an affine base;
  - hence the derived prime side, including the FF zeros through point counts;
  - real, twist-sensitive entries (G5).
- **Missing classes and terms (PROVED):**
  - (i) the fibre classes f₁, f₂ and the pole terms (all of Weil's Gram for g = 0);
  - (ii) Δ² = 2 − 2g; the conormal of Δ is torsion and records only the other graphs;
  - (iii) the multiplicities q^{deg f} (Witt has 1 + v_P(f));
  - (iv) Toeplitz invariance in b − a;
  - (v) any ample class or RR, since the object is 1-dimensional;
  - (vi) over Q, the ∞ term. FF recovers ∞ only because ∞ is a finite-residue closed point, which has no Q analogue.
- **Where these come from in FF:** all of (i)-(v) come from S ×_k S, the product over the absolute point Spec k. Borger proves W_S(S) only maps to it, densely and not monomorphically (7.3-7.4). The map uses the additivity of Teichmüller, i.e. characteristic p. Borger states that an arithmetic analogue of Spec k is not known. Over Q, the Witt construction therefore yields at best the FF analogue of W_S(S), which provably lacks every sign-bearing ingredient of Weil's proof.
- **For W2 (CONJECTURED consequence, not proved):** the Habiro/Witt completion of Spec W(Z) along Δ can at most enlarge the conormal torsion. It cannot create f₁, f₂ or a 2 − 2g term, because in FF the corresponding W_S(S) has none, even though there S ×_k S exists to compare against.
  - A Q-analogue of the ambient surface would have to be a new object playing the role of S ×_k S: a "uniform" descent to an absolute point, Borger 7.7.
  - That is gate 0's ambient-surface obstruction restated, not a new lead.

## Files
- `W1/scripts/w1_ghost_ff.py` (output in `W1/out/w1_ghost_ff.txt`; about 3 s): the Dwork characterisation, intersection ideals over F_q[t] for q = 2, 3, 5, the Carlitz/Teichmüller samples, and the Teichmüller-image gluing.
- `W1/scripts/w1_gram_ff.py` (output in `W1/out/w1_gram_ff.txt`; about 1 s):
  - P¹ Δ-rows with affine and projective base;
  - aggregated off-diagonals with a closed form;
  - the Weil P¹ Gram;
  - Witt Gram inertia and the Toeplitz defect;
  - genus-2 point counts, Δ-row and ideal counts;
  - the conormal |I/I²| in the Z model.

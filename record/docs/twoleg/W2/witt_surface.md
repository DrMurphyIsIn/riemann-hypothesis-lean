# TWOLEG W2 (tl-witt-surface): the ambient surface around Borger's ghost graphs (2026-10-13)

**Summary (6 lines)**
1. **The surface exists, and it is the wrong one.** At every finite level, Spec W_⟨N⟩(Z) = μ_N/(Z/N)^×, the Adams/Galois quotient of the cyclotomic curves C_d = Spec Z[ζ_d] on the regular arithmetic surface A¹_Z = Spec Z[q]. The dictionary is reversed: Witt ghost Γ_n ↔ C_{N/n}. Wagner's q-Witt vectors, q-W_N(Z) = Z[q]/(q^N−1), are the un-quotiented version, and the Habiro ring is the completion of A¹_Z along μ_∞. PROVED (Burnside ring = rational representation ring for cyclic groups) and COMPUTED (exact lattices, N ≤ 64 and up to 360).
2. **Normal data.** Spec W_S(Z) itself embeds in no regular surface. The union lengths are non-additive, and the embedding dimension at p is k+1 on the chain {1,…,p^k}. The conormal module of a ghost component is torsion, of length exactly Σ_m log N(m,n) (COMPUTED). Upstairs on A¹_Z the pairing is honest: C_a·C_b = log|Res(Φ_a,Φ_b)| = φ(min)·log p, and the Δ-row is log Φ_n(1) = Λ(n) (PROVED; 1770 pairs checked).
3. **The degree.** q-Witt/Habiro gives the FF projection formula with deg C_d = φ(d), the q^{min} of C×C. With normalisation by the true degree, the Gram EQUALS Weil's comb on every pair with p | m. It is off by exactly (1−1/p)^{−1/2} on the first (ramified) step of each p-chain and on the Δ-row (PROVED, error 4e-16). That is the multiplicative n^{1/2} that was asked for, up to the local Euler factor.
4. **Harness.** Grafting the derived prime sides (Witt (1+v_p m)/m, Habiro φ(m)/m, Habiro-degree) onto Weil's archimedean term and poles makes ζ FAIL on every window, with λ_min between −0.22 and −1.8. Weil itself passes, with closure to zeros at 3e-15 to 9e-15. The end-constant shift needed to rescue ζ grows with the window for Witt (0.32 → 0.75) and Habiro-degree (0.42 → 0.51), and plateaus near 0.34 for Habiro. No constant rescues the derived lengths (COMPUTED).
5. **Archimedean and ample.** The Arakelov completion (P¹_Z) has an ample class (O(1) with the FS metric) and a Hodge index, but ĈH¹ ⊗ R is 2-dimensional. Every ghost curve is numerically φ(d)·O(1) plus a constant, so the Gram has rank ≤ 2. The finite Witt/Habiro lengths are cancelled EXACTLY by their archimedean mirror Σ_ζ log|Φ_d(ζ)| (product formula; 1e-13). No derived constant matches ψ(¼) − log π: the candidates are 0, ½, log 2π, −½log 2π (THH) and Γ_C (off by exactly π/2).
6. **Verdict for Gate 1: NO.** There is no derived Δ², no end term and no useful ample class. The missing piece is precise. The ghost/Habiro surface is P¹_{F₁} × Spec Z, a RULED surface (NS rank 2, the pole plane), not Spec Z × Spec Z. Its archimedean fibre carries the torsion circle |q| = 1, while Weil's term lives on the radial R*₊. Along Δ the Habiro completion reproduces Connes's local terms, i.e. C's design (i), which collapses to −Weil. conjecture1_proved = False.

AI work, not reviewed; no Lean, no git; written only under `twoleg/W2/`. Labels: PROVED (argument here or a standard theorem), COMPUTED (script + output named), CITED (read in the primary text, location given), CITED-ABS (abstract only), UNVERIFIED (from memory), CONJECTURED. No message from tl-witt-ff arrived during this run.

Scripts (`W2/scripts/`, BLAS pinned to 1 thread, run with `[local engine dir]/venv/bin/python`, each takes a few seconds):
- `lattice.py`: exact integer lattices.
- `w2_1_cyclotomic_model.py` → `out/w2_1_cyclotomic_model.txt`: §1 and §2.
- `w2_2_harness_witt.py` → `out/w2_2_harness_witt.{txt,json}`: §4, using C's harness.
- `w2_3_shift_constants.py` → `out/w2_3_shift_constants.txt`: the shift growth, unsmeared Grams and constants.
- `w2_4_shifted_habiro.py` → `out/w2_4_shifted_habiro.txt`: whether shifted candidates still discriminate.

---

## 1. The ambient surface

### 1.1 Witt = Burnside = Galois invariants of the q-line (PROVED + COMPUTED)

Fix N and the truncation set S = divisors of N. Three standard facts give the chain:
- W_S(Z) ≅ B(C_N), the Burnside ring. The ghost map is the table of marks, and ghost index n ↔ the subgroup of index n. (Dress–Siebeneicher; UNVERIFIED citation. Re-proved here by computation: the ghost image equals the span of the marks vectors w(V_k[1]) = (k·[k|n])_n, and equals Dwork's lattice, with index Π_{n∈S} n.)
- For cyclic G, B(G) ≅ R_Q(G) (Serre, *Linear representations*, ch. 13; UNVERIFIED citation).
- R_Q(C_N) = R(C_N)^{Gal}, which is Schur index 1 for cyclic groups, and R(C_N) = Z[q]/(q^N − 1).

So

  **W_⟨N⟩(Z) ≅ (Z[q]/(q^N − 1))^{(Z/N)^×}, where a acts by q ↦ q^a (the Adams operations).**

The permutation character of an element g of order h is evaluation at a primitive h-th root of unity. The mark at the subgroup of index n is evaluation at ζ_{N/n}. So the dictionary is REVERSED: **Γ_n ↔ C_{N/n}**, and Witt's Δ = Γ_1 corresponds to the primitive N-th roots, not to q = 1.

COMPUTED (`w2_1` (a)): the lattice equality holds for every N ≤ 64 and for N = 72, 96, 120, 144, 180, 210, 240, 360. The non-reversed dictionary fails, except where it coincides with the reversed one for squarefree N. A's closed form N(m,n) = p^{1+min v_p} was re-derived from these lattices on the divisors of 720, 576 and 840.

**Consequence.** Spec W_⟨N⟩(Z) = μ_{N,Z}/(Z/N)^× ⊂ A¹_Z/Adams. The surface is A¹_Z (projectively P¹_Z, i.e. G_m ⊂ P¹ over Z). It is regular and 2-dimensional, and the ghost graphs are images of the cyclotomic curves.

The levels do not glue geometrically. The truncation W_⟨N'⟩ → W_⟨N⟩ moves C_{N'/n} to C_{N/n}, which is not induced by a map of μ's. Wagner says the same about q-Witt: "the restriction maps … do not extend", with no un-truncated q-W(R) (2410.23078 §2.14; CITED).

### 1.2 The un-quotiented level: q-Witt vectors and the Habiro ring (CITED)

- **Wagner 2410.23078.**
  - q-W_m(Z) ≅ Z[q]/(q^m − 1) (Cor. 2.37; l.109).
  - Ghost maps gh_{m/d}: q-W_m(R) → R[q]/Φ_d(q) (§2.13; l.659–700). The index m/d goes to the curve Φ_d, which is the same reversal as in §1.1.
  - W_m(R) ↪ q-W_m(R), compatibly with the ghosts (Prop 2.28; l.106).
  - F∘V = m/d and **V∘F = [m/d]_{q^d} = (q^m−1)/(q^d−1)** ((1.1); l.82–87).
- **GSWZ 2412.04241.**
  - H = lim Z[q]/(q;q)_n (eq. (3), l.162).
  - The evaluation maps f ↦ f(ζ_m + x) ∈ Z[ζ_m][[x]] (eq. (6)).
  - The Galois-invariant functions near roots of unity P_R = (Π_ζ R[ζ][[x]])^{Gal(Q^ab/Q)} (eq. (8)).
  - The gluing f_m(x + ζ_{pm} − ζ_m) = f_{pm}(x) holds p-adically (eq. (9)).
  - So Spec H is the formal neighbourhood of μ_∞ = ∪C_m in A¹_Z, and the incidence "m ~ pm" is exactly the support of Res(Φ_m, Φ_{pm}) ≠ ±1.
- **Scholze 1606.01796, l.149–157:** "the ring Spf Z[[q−1]] occurring globally is related to the completion of the unknown Spec Z ×_{F1} Spec Z along the diagonal". In the model above this is the completion of A¹_Z along C_1 = {q = 1}, which is the Habiro diagonal. It is not Witt's Γ_1 (§1.1 reversal).
- **Wagner thesis l.1373–1377:** a figure "Spec F₁[q]" in which roots of unity are "fibres over F₁[q]" that "collide p-adically". This is the same picture, CITED.

**Reading (PROVED as a description).** A¹_Z = Spec Z ⊗_{F₁} F₁[q], and Z[q]/(q^N − 1) = Z ⊗_{F₁} F_{1^N}. Borger's "Spec Z ×_{F₁} Spec Z" is therefore, levelwise, Spec(Z ⊗_{F₁} F_{1^N})^{Gal}: Spec Z times the F₁-points of G_m, divided by Galois. The ambient surface is **Spec Z ×_{F₁} P¹_{F₁}**, a ruled surface over Spec Z. It is not a square of Spec Z.

## 2. Intersection and normal data (task 1)

### 2.1 Upstairs on A¹_Z (PROVED, COMPUTED)

- C_a·C_b = log #Z[q]/(Φ_a, Φ_b) = log|Res(Φ_a, Φ_b)|. This equals **φ(min(a,b))·log p if b/a = p^{±k}, and 0 otherwise** (Apostol 1970; UNVERIFIED citation). It holds on all 1770 pairs a < b ≤ 60 (`w2_1` (b)).
- **Δ-row: C_1·C_n = log|Φ_n(1)| = Λ(n), exactly** (classical; COMPUTED for n ≤ 60). So the q-surface has the same derived prime side as Witt, and it is an honest bilinear intersection pairing of curves on a regular surface.
- Normal bundle of Δ = C_1 = div(q − 1) on A¹_Z: the conormal (q−1)/(q−1)² ≅ Z is free, so the finite part of Δ² is 0. This is Δ² of a constant section of a ruled surface, not 2 − 2g. The archimedean part is the norm of dq at q = 1, a metric choice (§5).

### 2.2 Downstairs on Spec W_S(Z) (COMPUTED, `w2_1` (c))

Spec W_S(Z) is 1-dimensional, so Γ_n² is undefined intrinsically. Its normal data:
- **Conormal I_n/I_n².** It is torsion, and **#(I_n/I_n²) = Π_{m≠n} N(m,n)** on all ten truncation sets tested (divisors of 4, 8, 16, 9, 27, 6, 12, 36, 30, 72). In length: ℓ(I_n/I_n²) = Σ_{m≠n} Γ_m·Γ_n, the "planar" value Γ_n·(rest).
- **Hironaka union length.** ℓ(O/(I_n + J_n)) is strictly smaller whenever a p-chain has length ≥ 3. For S = {1, 2, 4}, n = 1, it is log 2, against a pairwise sum of 2 log 2. Squarefree N (6, 30) is planar-consistent.
- **Embedding dimension** at the point over p, for S = {1, p, …, p^k}: **k + 1** (p = 2, 3, 5; k ≤ 4). The k+1 ghost branches through the point have independent tangents, like coordinate axes.
- **Consequence (PROVED).** Spec W_S(Z), with S containing a chain {1, p, p²}, is not a closed subscheme of any regular 2-dimensional scheme. In a regular surface the union length is additive, since ord_C(gh) = ord_C g + ord_C h, and the embedding dimension is ≤ 2. **The Witt lengths are not intersection numbers on any regular surface.** They are gluing lengths of the Adams quotient μ_N/(Z/N)^× (§1.1), whose upstairs intersection numbers are φ(min)·log p.
- δ-invariant of Spec W_S(Z): log [Z^S : W_S(Z)] = Σ_{n∈S} log n (PROVED, triangular ghost map).

### 2.3 Fibre classes

On the q-surface the natural fibre class is the vertical fibre over p, and the horizontal section ∞. Every C_d has degree φ(d) over Spec Z, the "second fibre degree". There is no first-fibre / second-fibre pair (f₁, f₂) with degrees (1, n): one factor is P¹_{F₁}, not Spec Z. The two structure maps of W(Z) (the ghost/w₁ projection and the Frobenius family) do not give fibrations of a surface; Spec W(Z) is a curve.

## 3. The projection-formula degree (task 3)

| model | multiplicity on (m, mp^k) | degree of the class | Δ-row |
|---|---|---|---|
| FF C×C | q^{min} | q^n (deg of 2nd projection) | N_k |
| Weil (target) | m | n | Λ(n)n^{−1/2} |
| Witt W(Z) (A) | 1 + v_p(m) | 1 | Λ(n)n^{−1/2} (n^{−1/2} put in by hand) |
| **q-Witt / Habiro, A¹_Z (new)** | **φ(m)** = deg C_m | **φ(n)** | Λ(n) |

- **PROVED (elementary; COMPUTED to 4e-16).** Normalise by the true degree: e_d = φ(d)^{−1/2}C_d. Then
  e_m·e_{mp^k} = log p·√(φ(m)/φ(mp^k)), which is **Weil's log p·p^{−k/2} exactly when p | m**, and Weil's value times **√(p/(p−1))** when p ∤ m (the totally ramified step Q(ζ_{mp})/Q(ζ_m) of degree p − 1).
  - The Δ-row becomes Λ(n)n^{−1/2}·√(p/(p−1)).
  - So the q-Witt/Habiro model supplies the FF projection formula, with q^{min} ↦ φ(min), and the multiplicative n^{1/2}, except for the local Euler factor (1 − 1/p)^{−1/2} on the first step of each p-chain.
  - With the Weil normalisation n^{−1/2} instead, the Δ-row is exact and the multiplicity is φ(m)/m.
  - Witt's 1 + v_p(m) is the length of the Galois QUOTIENT of these curves, i.e. the image after dividing by (Z/N)^×.
- **Wagner's q-twist.** V∘F = [n]_q takes the value n on Δ = C_1 and 0 on C_d for 1 < d | n. So the q-Witt Verschiebung–Frobenius composite carries Weil's degree n exactly on the diagonal component (CITED (1.1); the evaluation is PROVED). This is the precise sense in which "the degree becomes multiplicative" in q-Witt vectors.
- **Witt vectors with archimedean completion.** Over R, the Adams ψ_u: q ↦ q^u extends to u ∈ R*₊ on the positive real locus of G_m (§5.2). That is where Weil's archimedean term lives. Its graphs are not algebraic for irrational u, because {(q, q^u)} is algebraic iff u ∈ Q (PROVED, elementary). This is gate 8's "irrational Ψ(λ) not Cartier", in the q-variable.
- **No exact match (PROVED).** No normalisation gives Weil's Gram from Witt: the chain {1, p, p², p³} admits no diagonal D with D_mD_n(1 + v_p(min)) = min(m,n). For Habiro the √(p/(p−1)) defect is forced by φ(p) = p − 1.

## 4. Harness (task 4; `w2_2`, `w2_3`, `w2_4`; COMPUTED)

### 4.1 Setup

- **Family.** Graph classes e_n for integer labels n are smeared as Gaussian bumps at log n. The pieces are the poles, C's archimedean term in u-space, and the prime side with multiplicity ratio r(m,k):
  - Weil: 1;
  - Witt: (1 + v_p m)/m;
  - Habiro: φ(m)/m;
  - HabDeg: √(kφ(m)/φ(mk));
  - r = 0 for non-prime-power k (empty intersections).
- **Closure.** The Weil case equals the zero side over 2000 zeros to 3.0e-15, 7.0e-15 and 8.8e-15.
- **Calibration caveat.** These label families do not resolve DH (C needs L ≥ 2 at γ = 85.7), so G3 FAILS for Weil itself here. G3 below is not informative.

### 4.2 ζ, inertia (+, 0, −) and distance to Weil

| family | Weil | Witt | Habiro | HabDeg |
|---|---|---|---|---|
| {1..12}, s = .04 | (12,0,0), λ_min 2.3e-4 | (11,0,1), −0.34; ‖Δ‖ 0.42 | (11,0,1), −0.22; 0.36 | (10,0,2), −0.42; 0.22 |
| 3-smooth ≤ 72, s = .05 | (18,0,0), 9.7e-5 | (13,0,5), −1.81; 1.30 | (14,0,4), −1.26; 0.96 | (12,0,6), −0.56; 0.26 |
| {1..24}, s = .025 | (24,0,0), 3.1e-5 | (21,0,3), −0.64; 0.45 | (22,0,2), −0.33; 0.31 | (20,0,4), −0.48; 0.16 |

**The derived prime sides, completed by Weil's own archimedean term and poles, are NOT positive for ζ.** The largest entry change sits on deep pairs ((4, 72), (2, 36), (8, 24)) for Witt and Habiro, and on the Δ-row (1, 2) for HabDeg (the √2 defect).

### 4.3 Guards

| candidate | G1 | G2 | G3 | G4 | G5 | twist slope |
|---|---|---|---|---|---|---|
| Weil (formal) | FAIL (inserted) | PASS | FAIL (family) | PASS | PASS | 1.08–1.39 |
| Witt, Habiro, HabDeg (formal hybrid) | PASS | FAIL | FAIL | FAIL | FAIL (ζ fails, so the base fails) | 0.00–0.04: twist-blind margins, dominated by ζ's own failure |
| honest mode (Witt lengths exist only for ζ) | PASS | N/A | PASS (undefined) | N/A | N/A | — |
| Arakelov q-surface (FS) | PASS | FAIL | FAIL | FAIL | FAIL (world-independent, rank one) | — |

In honest mode only G1 is informative. G5 holds only "by reality" (A §1.2), which is a property of T2, not a test.

### 4.4 Rescue by an end-constant shift (inserted)

The shift δ* = −λ_min needed for ζ, on windows {1..K} with s = 0.6/K:

| K | 6 | 12 | 24 | 48 |
|---|---|---|---|---|
| Witt | 0.32 | 0.43 | 0.64 | 0.75 |
| Habiro | 0.30 | 0.32 | 0.33 | 0.34 |
| HabDeg | 0.42 | 0.44 | 0.48 | 0.51 |

- Witt and HabDeg grow with the window, so no constant works for them. Habiro plateaus near 0.34, so a constant may work for it.
- With the minimal shift, all twists still fail.
- HabDeg keeps G2 and G4. Witt and Habiro lose G2: the t₀ = 30 off-line quadruple is hidden.
- The shift is inserted, not derived, so this is not a construction.

### 4.5 Unsmeared graph Grams ((mn)^{−1/2})

- The off-diagonal inertia is nearly identical for all three multiplicities: (13,14) at N = 30 (A's observation) and (43,45) vs (42,46) at N = 100. **So the sign structure of the bare graph Gram does not distinguish the multiplicities.** The difference appears only against the archimedean term (4.2).
- The Hodge threshold for Δ² with fibres (1, n) runs to −142 at N = 200 for all three. Discrete labels have no finite end constant, as expected (Weil's diagonal is a principal value).

## 5. Archimedean term, Δ², ampleness (tasks 2 and 5)

### 5.1 Global: Arakelov completion of the q-surface

- **The ample class exists.** O(1) on P¹_Z with the Fubini–Study metric is arithmetically ample, Ô(1)² = ½ (Bost–Gillet–Soulé; UNVERIFIED value), and its degree on every C_d is positive (its archimedean height ½log 2 per conjugate). Faltings–Hriljac Hodge index holds on P¹_Z.
- **But the graph span is degenerate (PROVED).**
  - Pic(P¹_Q) = Z, and the fibres of P¹_Z are irreducible, so ĈH¹(P¹_Z) ⊗ R = R·Ô(1) ⊕ R·a(1) has signature (1,1).
  - Each Ĉ_d = div̂(Φ_d^{hom}) + (constant) ≡ φ(d)·Ô(1) + t_d·a(1).
  - **The Gram on all ghost/cyclotomic curves has rank ≤ 2, the pole plane.**
- **Mirror cancellation (PROVED; COMPUTED to 9.8e-14 for d ≠ e ≤ 30).** The finite part log|Res(Φ_d,Φ_e)| = Witt/Habiro length is exactly cancelled by the archimedean part −Σ_{ζ∈C_e(C)} log|Φ_d(ζ)|. On the Δ-row, Σ_{ζ prim. n-th} log|1−ζ| = Λ(n).
- **So the q-surface DOES produce an archimedean term, derived and with no zeros inserted, but it is the mirror −(prime side).** It lives on the torsion circle |q| = 1, not Γ_R. In FF language the surface is ruled: Hom(J_{Spec Z}, J_{P¹}) = 0 kills every zero-carrying class, exactly as NS(P¹ × C) = Z².
- **Δ² options are free metric constants** (`w2_3` (iii)). The value is 0 (canonical metric), ½ (FS), log 2π (|dq/2πiq| = 1), −½ log 2π (ζ-regularised χ of THH(Z), using THH_{2k−1}(Z) = Z/k, UNVERIFIED citation), or Γ_C′/Γ_C(½) = ψ(½) − log 2π, which differs from c_∞ by exactly π/2. **None equals c_∞ = ψ(¼) − log π = −γ − π/2 − log 8π = −5.3721834.** It is reached only by Tate's local integral at R, i.e. inserting Γ_R. Since the Arakelov constant is one free real parameter (a(1)), setting it to c_∞ is a choice, not a derivation.

### 5.2 Local: the formal neighbourhood of Δ (Scholze's Z[[q−1]])

- **PROVED (reformulation).** Over each completion, Q_v^× acts by germs ψ_u: q ↦ q^u = exp(u log q) on the formal group Ĝ_m ⊗ Q_v at q = 1. Under h = log q this is h ↦ uh. Its fixed-point index at Δ is 1/|1−u|_v at every place: the p-adic term of B/lefschetz, and at ∞ the term on G_m(R)_{>0} for u ∈ R*. These are exactly Connes's local trace terms.
- **So the Habiro completion along Δ, base-changed to the adeles, IS C's design (i).** T2 and T4 are derived, the end constant comes from the standard additive character, and the Gram is −Weil, so the sign is the collapse (`RRSquare.collapse`).
- The only new input from the q-variable is that it identifies Connes's tangent line at Δ with Spf Z[[q−1]] ⊗ Q_v. It adds no second leg and no sign.
- **Does the formal neighbourhood give a derived Δ²?** No. The conormal is free of rank 1, so the finite part is 0, and the archimedean part is the metric constant of 5.1. The Q^× action does not fix it.
- Connes–Consani (arXiv 1211.4239, CITED-ABS) obtain Serre's archimedean local factors as regularised determinants on cyclic homology with λ-operations, i.e. Adams operations, the Λ-structure behind Witt/Habiro. That is a ONE-leg archimedean factor, not a Δ², and it is the nearest published bridge between the Λ-ring side and Γ_R.

### 5.3 Answer to task 5

- **The ample class exists in the completed theory**: Ô(1)_FS on P¹_Z, with positive square and positive degree on every graph. It is useless, because the graph span is numerically rank ≤ 2.
- **On Spec W(Z) itself there is none.** It is a curve, and does not embed in a regular surface (§2.2).
- **No class has positive degree on all C_d and still sees a primitive part**, because the primitive part is 0 (PROVED).

## 6. Verdict for Gate 1

**NO-GO from W2.**
- There is no derived Δ² or end term matching ψ(¼) − log π without insertion.
- The completed theory's ample class is degenerate on the graphs.
- The derived prime sides fail positivity for ζ once the archimedean term is added.

**The precise missing piece.**
- Every Witt/Habiro/q-Witt structure is Spec Z ×_{F₁} (F₁-geometry of G_m): a ruled surface whose graph classes are torsion sections, with NS rank 2 (the poles).
- Its archimedean fibre is the torsion circle, where its own archimedean term is the product-formula mirror of the prime side.
- Weil needs instead:
  - (a) the radial R*₊ direction of G_m(C) (the scaling), where the Adams graphs {q^u} are non-algebraic for irrational u;
  - (b) a second factor with non-trivial "Jacobian", so that Hom(J, J) can carry the zeros.
- Along Δ the radial data are recovered locally, but only as design (i), which collapses to −Weil.
- What would have to be built: an algebraic or analytic two-dimensional object containing the radial Adams flow as curves, with an NS beyond the pole plane. Nothing in Witt, q-Witt, Habiro or THH provides it (CITED/PROVED above).

**Positive by-products** (handed to A, B, C and W1):
- (i) Witt = Galois quotient of q-Witt, with the reversed dictionary.
- (ii) Upstairs multiplicity φ(min) and the exact Weil match under degree normalisation, up to (1−1/p)^{−1/2}.
- (iii) Witt ghost components have conormal length Σ Γ_m·Γ_n but are not planar.
- (iv) The archimedean mirror identity.

For W1: the FF analogue of §1.1 would be Carlitz torsion (F_q[t] ⊗ cyclotomic function fields) on A¹_{F_q[t]}. By (iv) its Arakelov-type completion should likewise be ruled. I predict it reproduces P¹ × C, NOT C × C (CONJECTURED). If W1 finds the ghost graphs reproduce C×C's off-diagonal NS, that would contradict this, and should be checked against it.

conjecture1_proved = False. Nothing here is progress on RH.

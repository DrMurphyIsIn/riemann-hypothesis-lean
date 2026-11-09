# ABS-1 (abs-sphere): the sphere spectrum S as the arithmetic absolute point (2026-10-14)

**Summary (6 lines)**
1. **The premise needs one correction, and then it collapses.** Z ⊗_S Z is not THH(Z). Z ⊗_S Z is the "square". THH(Z) = Z ⊗_{Z⊗_S Z} Z is the derived self-intersection of its diagonal. Since π_0 S = Z, the square has π_0 = Z, K_0 = Z, and rationally HQ ⊗_S HQ = HQ. So every rational invariant of "Spec Z ×_S Spec Z" is that of Spec Z: no graph class off the diagonal, no NS, no Hodge index (PROVED).
2. **Frobenius plus circle.** The cyclotomic Frobenii φ_p (one per prime, each landing in a p-adic Tate target) together with the circle's weight grading give an N^× action k ↦ k^{weight}, which extends to a flow u^Θ. This is Connes–Consani's Θ, the λ-operation generator. Its spectrum is the integer weights of Tate motives, so its regularised determinants are Γ-factors (trivial zeros), never ζ's nontrivial zeros (PROVED for the weight flow; CITED-READ CC (1), Hesselholt Thm A).
3. **Δ-row.** log #THH_{2n−1}(Z) = log n = Σ_{d|n} Λ(d), so the Möbius-primitive Δ-row is exactly Λ(n) (COMPUTED n ≤ 60). The n^{−1/2} does not appear: it needs a half Tate twist that integral weights cannot supply, which is the same defect as Witt/W2. The Frobenius-equalizer "Lefschetz object" TC(Z) outputs ζ at negative integers (image of J, Bernoulli denominators; COMPUTED k ≤ 30), never zeros.
4. **Archimedean term, exactly (PROVED, COMPUTED to 20 digits):** c_∞ = ψ(¼) − log π = **ψ(½)** + **(−log 2π)** + **(−π/2)**.
   - ψ(½) is the only part THH sees: Bökstedt torsion gives Π_{k<n}#THH_{2k−1}(Z) = (n−1)! = Γ(n), which is Morin's S-vs-Z divided-power correction.
   - −log 2π comes from periods (2πi)^n. −π/2 comes from the real structure F̄∞ (Γ_R vs Γ_C, i.e. the O(2) reflection). Neither part is in THH(Z).
   - W2's −½log 2π is ζ'(0) of the same series. It is EXACTLY half of the MS-bar point (log μ = −γ, c = −log 2π) on gate 12.1's dim-reg line MS(μ). So it is a scheme choice, not a mismatch (§3.5; COMPUTED). It is not half of either canonical scheme (character or Lévy). "c_∞ = −2ζ'/ζ(½)" is reproduced exactly by the THH homotopy zeta Σ#π_{2k−1}^{−s} = ζ(s), but only through ζ's functional equation (ξ'/ξ(½) = 0, true with or without RH): tautological, no sign.
5. **FF calibration.** For char-p rings, π_0(A ⊗_S A) = A ⊗_{F_p} A is Weil's C × C (over F_p), and the classical Hodge index reproduces Hasse exactly (COMPUTED: E/F_p Gram signature (1,3) iff |a_p| < 2√p, p = 5, 7, 101). TP does NOT carry the sign: it is p-adic and unordered. **The FF case works only because π_0 S = Z → F_p is the honest base. Over Z the same mechanism gives Z ⊗_Z Z = Z.**
6. **Verdict: NO.** The missing piece is a base whose π_0 sits strictly below Z: π_0(base) ≠ Z, with Z ⊗_base Z having rational rank > 1 off the diagonal (a non-Tate "H¹/Jacobian"). S fails this by definition. Everything S adds is torsion in positive degrees (Bökstedt/image-of-J), which supplies Γ(n), ζ(1−2k) and Λ(n), but no zeros, no √n, no Δ² and no sign. conjecture1_proved = False.

AI work, not reviewed. No Lean, no git. Written only under `next/abs/`.

Labels:
- PROVED: an argument given here, or a standard textbook fact with the reason stated.
- COMPUTED: script `scripts/abs1_sphere.py`, output `out/abs1_sphere.txt`. It runs with `[local engine dir]/venv/bin/python`, BLAS pinned, mpmath at 30 digits, in about 5 s.
- CITED-READ: read in the primary text saved in `refs/`, with the location given.
- UNVERIFIED: from memory.
- CONJECTURED.

Session-23 gates 9–12 and TWOLEG W2 are cited, not redone.

Sources read (in `refs/`):
- Hesselholt 1602.01980.
- Nikolaus–Scholze 1707.01799.
- Connes–Consani:
  - 1211.4239 (cyclic homology, Serre factors, λ-ops);
  - 2205.01391 (RR for Spec Z̄);
  - 2004.08879 (Γ-rings, universal arithmetic);
  - 1909.09796 (absolute AG, affine).
- Devalapurkar–Raksit 2505.02218 (THH(Z) and image of J).
- Morin 2011.11549 (THH and zeta values).
- Antieau–Mathew–Morrow–Nikolaus 2003.12541 (abstract only).
- Deninger 2204.02714.

---

## 0. Correcting the dictionary (PROVED)

| object | meaning | π_* |
|---|---|---|
| S | proposed absolute point | π_0 = Z, π_{>0} finite (Serre) |
| Z ⊗_S Z = HZ ∧ HZ | the "square" Spec Z ×_S Spec Z | π_n = H_n(HZ; Z): Z for n = 0, finite for n > 0 (integral dual Steenrod algebra) |
| THH(Z) = Z ⊗_{Z⊗_S Z} Z | derived self-intersection Δ ×_{square} Δ (free loops) | Z, then Z/k in degree 2k−1 (Bökstedt; CITED-READ via DR 2505.02218 §0.1) |

- **Finiteness for n > 0.** H_*(HZ; Q) = H_*(HQ; Q) = Q in degree 0, because HZ ⊗ Q = HQ and HQ ∧ HQ = HQ (S_Q = HQ).
- **π_0 = Z.** π_0(HA ∧ HB) = A ⊗_{π_0 S} B = A ⊗_Z B.

So the team brief's "Z ⊗_S Z = THH(Z)" conflates the square with its Δ². Both are treated below.

Connes–Consani's "S" is a different object, which matters for reading the CC papers. It is the discrete Segal Γ-ring, a monoid in pointed functors Fin* → Set* (CITED-READ 2004.08879 p.2: "the theory of discrete Segal's Γ-rings ... the simplest Γ-ring S corresponds to the identity functor"). The homotopy (E_∞) sphere enters their work only "when doing homological algebra" (2205.01391 p.2–3). Their Riemann–Roch is curve-level: Spec Z̄ with base S[±1] and Z seen as balanced-ternary polynomials (2205.01391 Thm 1.1). No square or intersection pairing is constructed there (CITED-READ). Nothing below transfers automatically to their discrete setting, and I did not compute HZ ∧ HZ in discrete Γ-sets (UNVERIFIED: I expect its value at 1+ to be Z ⊗ Z = Z as well).

## 1. The square Spec(Z ⊗_S Z): Q1 and the collapse

**1.1 Rational collapse (PROVED).**
- π_0(Z ⊗_S Z) = Z, so the underlying classical scheme is Spec Z, which is the diagonal.
- K_0(Z ⊗_S Z) = K_0(π_0) = K_0(Z) = Z (K_0 of a connective E_∞ ring equals K_0 of π_0; standard).
- (Z ⊗_S Z) ⊗ Q = Q.

So every graph class, correspondence or "fibre" is numerically a multiple of [O] = [Δ]. The fibre classes f₁ = Spec Z × pt and f₂ = pt × Spec Z do not exist as distinct classes, because the two projections Spec(Z⊗_S Z) → Spec Z agree on π_0. NS(square) ⊗ Q has rank 1, and there is no Hodge index statement to make. This is Durov's collapse Z ⊗_{F₁} Z = Z (ASSESSMENT §2.5), recovered in the homotopy setting: S is "below Z" only in positive homotopical degrees, and those are torsion.

**1.2 Two partial Frobenii?**
- For any E_∞ ring R, NS define the Tate-valued Frobenius φ_p: R → (R^{⊗p})^{tC_p} → R^{tC_p}, built from the Tate diagonal (CITED-READ NS 1707.01799 Thm 1.7 and §IV.1, l.5347ff). The Tate construction is lax symmetric monoidal (NS Thm I.3.1). So on R = Z ⊗_S Z there are partial Frobenii φ_p ⊗ 1 and 1 ⊗ φ_p, and composing either with the other and the lax structure map gives the total φ_p (PROVED from lax monoidality).
- On π_0 both partial Frobenii are the same map Z → π_0 Z^{tC_p} = Ĥ^0(C_p; Z) = Z/p, reduction mod p (UNVERIFIED by reading; standard). They commute trivially and have the same graph, the diagonal. Z has no non-identity endomorphisms (as a λ-ring, ψ^p = id), so the "graph of Frobenius" Γ_p can only be a correspondence from Spec Z to the p-adic object Spec Z^{tC_p}, never a curve on Spec Z × Spec Z.
- **In the function field (§5) the partial Frobenii are honest** (F × 1 and 1 × F on C ×_{F_p} C).

**1.3 Frobenius plus circle (on THH, where the circle acts).**
- THH(Z) carries the T-action, and Frobenii φ_p: THH(Z) → THH(Z)^{tC_p} for every p (NS §II–IV; CITED-READ statements).
- With the weight (motivic/BMS) filtration, φ_p acts on weight n by p^n times the divided Frobenius. In the F_p case, φ: TC^−(F_p) → TP(F_p) sends v ↦ p·t (UNVERIFIED by reading; NS IV.4).
- For all p together this is the multiplicative monoid N^× acting by k ↦ k^{weight}. That is exactly the Connes–Consani formula k^Θ|HC_n = Λ(k)k^{−n}, where the λ-operations' weight action is combined with the grading (CITED-READ 1211.4239 eq. (1), p.2). The action extends uniquely from Q*₊ to the flow u^Θ, u ∈ R*₊.
- **So the "diagonal flow" built from Frobenius and circle exists, and it IS a scaling flow: CC's Θ.** Its spectrum on anything built from Spec Z alone is the set of integer Tate weights (PROVED for the weight flow: k^Θ = k^w forces Θ = w).

Compare F_q (Hesselholt Thm A, CITED-READ 1602.01980 p.2):
- Θ = log_q Fr*_q on TP(X) ⊗_{W,ι} C, with Θ(v) = (2πi/log q)·v.
- The circle's periodicity class carries an imaginary eigenvalue (Fr*(v) = v), which produces the vertical periodicity.
- The zeros enter through the eigenvalues of the one geometric Frobenius on TP_odd ≅ H¹_crys: non-Tate Weil numbers.
- Over Z there is no single Frobenius (each φ_p lands in a different p-adic target), and nothing non-Tate is present. Θ has real integer spectrum.

**Consequence (PROVED).** A regularised determinant of s − Θ with integer spectrum and finite multiplicities is a product of Γ-type factors (Deninger's Lemma 1.2 / Prop. 7.1 formalism; CITED-READ 1602.01980 §7). Its zeros and poles sit at integers, while ζ's nontrivial zeros are not integers. **No THH/TP-type theory of Spec Z built from Frobenius and circle alone can carry the zeros.** The flow is right; its module is the trivial motive.

**Does Hesselholt have Spec Z or an archimedean factor? No (CITED-READ).** Theorem A is stated only for X smooth proper over F_q. The archimedean case appears only as the remark "we may take δ = 1/2π as in the archimedean case [14, Theorem 1.1]", and [14] is Connes–Consani 1211.4239. The paper never mentions Spec Z or number rings (grep of `refs/1602.01980.txt`).

## 2. Graph classes and intersection numbers: Q2

**2.1 No graph classes on the square (PROVED, §1.1).** Every candidate Γ_n is numerically c_n·[Δ]. The only nontrivial "intersection data" are lengths of torsion homotopy in Δ·Γ_n-type derived tensor products, i.e. lengths in THH and its genuine fixed points TR^n. Their π_0 is the Witt vectors W_n(Z) (Hesselholt–Madsen; UNVERIFIED by reading). So the TR side of THH reproduces Borger's Witt model, which W2 already killed: ruled surface P¹_{F₁} × Spec Z, NS rank 2 (CITED W2 §1, §6).

**2.2 The Δ-row from Bökstedt (COMPUTED, `out` §(1)).**
- log #THH_{2n−1}(Z) = log n, and Σ_{d|n} μ(n/d) log #THH_{2d−1}(Z) = **Λ(n)** exactly for n ≤ 60. The p-local length of THH_{2n−1}(Z)_(p) is v_p(n) log p.
- So THH(Z) "is" the Dirichlet convolution log = 1 * Λ. Δ·Γ_n read as primitive torsion length gives Λ(n), the same as Witt's Δ-row and the Habiro Δ-row log Φ_n(1) (W2 §2.1).
- **The factor n^{−1/2} is not produced.** It would be the weight-n class evaluated at s = ½, i.e. a half Tate twist Z(½). Weights are integral (t has weight 1), so n^{−1/2} can only be inserted by hand, exactly as in W2's table.

**2.3 The trace of the Frobenius correspondence is TC, and it outputs special values, not zeros.**
- TC = equalizer(can, φ: TC^− ⇉ TP), the Lefschetz fixed-point object of the Frobenius correspondence (NS Def. II.1.8; UNVERIFIED numbering).
- DR (CITED-READ 2505.02218 Thm 0.1.4): THH(Z)^∧_p ≃ sh(j_p^triv) and TP(Z)^∧_p ≃ j_p^{tS¹} for odd p, where j_p is the connective image-of-J spectrum, and TC(Z)^∧_p ≃ j_p ⊕ j_p[1] ⊕ X (Thm 0.2.4).
- The orders of im J are Bernoulli denominators. COMPUTED (`out` §(6)): for k ≤ 30, the odd part of denom(B_{2k}/4k) equals Π_{p odd, (p−1)|2k} p^{1+v_p(2k)}, which is the order of π_{4k−1}(j_p) summed over p.
- So the Lefschetz numbers of THH's Frobenius correspondence are ζ(1−2k) = −B_{2k}/2k data: Quillen–Lichtenbaum, Tate motives. Morin's programme makes this precise for ζ*(X, n) at all integers n (CITED-READ 2011.11549 abstract).
- In FF, special values at integers determine the zeros, because ζ is rational in q^{−s}. Over Z they do not (infinitely many zeros, Hadamard product). **So the THH trace formula is a special-values formula, not an explicit formula.**

## 3. Derived Δ², the archimedean factor, and c_∞: Q3

**3.1 Exact decomposition of the target (PROVED; COMPUTED to 20 digits, `out` §(3)).**

  c_∞ = ψ(¼) − log π = 2·Γ_R′/Γ_R(½) = −2ζ′/ζ(½) = −5.3721834192256655822

  c_∞ = **ψ(½)** + **(−log 2π)** + **(−π/2)** = −1.9635100 − 1.8378771 − 1.5707963.

- −2ζ′/ζ(½) = 2Γ_R′/Γ_R(½) because ξ = ½s(s−1)Γ_Rζ is symmetric, so ξ′/ξ(½) = 0 and 1/s + 1/(s−1) vanishes at ½.
- −π/2 = Γ_R′/Γ_R(½) − Γ_R′/Γ_R(3/2) = ½(ψ(¼) − ψ(¾)) = −(π/2)cot(π/4). This is the parity half of Γ_C(s) = Γ_R(s)Γ_R(s+1). It is why W2's Γ_C candidate missed by exactly π/2.

**3.2 Where each piece comes from.**
- **ψ(½) from Bökstedt torsion: THH sees exactly this.** Π_{k<n} #THH_{2k−1}(Z) = (n−1)! = Γ(n) (COMPUTED n ≤ 24; PROVED from Bökstedt). This is the Flach–Morin correction factor C(Spec O_F, n) = (n−1)!^{−[F:Q]}. Morin shows it disappears when derived de Rham over Z is replaced by its S-version via THH/TP/TC^− (CITED-READ 2011.11549 eq. (2) and pp.1–2: "provided one replaces ... the base ring Z by the sphere spectrum S"). Conceptually, (n−1)! is the index of the divided-power lattice (HH, which has divided powers) in the polynomial lattice (THH, where Bökstedt kills divided powers). Hesselholt makes this remark on p.3–4 (CITED-READ). Its interpolation to s ∈ C is Γ(s), by Bohr–Mollerup log-convexity, which is a choice rather than a THH output. ψ(½) is its log-derivative at the centre.
- **−log 2π from periods: not in THH.** It enters through the Betti/de Rham comparison: CC's real twisted HP, where the point has HC^ar_{2m}(Spec C) = C/(2πi)^{m+1}R (CITED-READ 1211.4239 §5.3), and Deninger's δ = 1/2π. THH(R) or THH(C) of a discrete ring knows no topology. Hesselholt, too, takes the archimedean case from CC rather than from TP.
- **−π/2 from the real structure: not in THH(Z).**
  - CC 1211.4239 §5.3 (CITED-READ p.23): for Spec R, the de Rham conjugation F̄∞ has a fixed vector in HC^ar_{2m}(Spec C) iff m is even. So Θ has spectrum {−2k} and Γ_R(s)^{−1} = Π_{k≥0}(s+2k)/2π. For Spec C, all m survive, giving Γ_C.
  - COMPUTED (`out` §(4)): ζ-regularised det∞ with spectrum −2N gives Deninger's Γ_R(s) = 2^{−½}π^{−s/2}Γ(s/2), and with spectrum −N gives (2π)^{−s}Γ(s), both to 15 digits at s = 0.5, 1.3, 2.7.
  - Homotopy-theoretic counterpart (PROVED): F̄∞ restricted to the circle is z ↦ z̄, the reflection in O(2) = T ⋊ C₂, which acts on H²(BT) by −1. So H^*(BO(2); Q) = Q[t²] = Q[p₁], and the weight flow Θ = −deg/2 has spectrum −N on BT (Γ_C) and −2N on BO(2) (Γ_R).
  - A Real THH (THR, with O(2)-action) is the natural place for this selection. CONJECTURED: THR's O(2)-Tate construction of Z with the weight flow gives Γ_R. Even if true, this is a one-leg Γ-factor (Tate's local integral at R), not a Δ².

**3.3 The two legs and the "regularisation of TP".**
- One-sided spectra (HC-type: TC^−, the poles of one Γ) give Γ_R′/Γ_R(½) = c_∞/2 = −2.6860917.
- c_∞ is the TWO-leg sum Γ_R′/Γ_R(s) + Γ_R′/Γ_R(1−s) at s = ½ (COMPUTED).
- Two-sided periodic spectra (TP-type, both powers of t, here 2Z) give det∞ ∝ sin(πs/2) = 1/(Γ_R(s)Γ_R(2−s)). This is symmetric about s = 1, not ½, because integral Tate twists pair weight 0 with weight 2. Its log-derivative at ½ is **π/2**, the parity defect itself, not c_∞ (COMPUTED; Γ_R(s)Γ_R(2−s)sin(πs/2) = 1 to 1e−16).
- **TP's periodicity yields the wrong centre.** Symmetry about ½ needs the half-twist again.

**3.4 The THH-derived Δ² and why "c_∞ = −2ζ′/ζ(½) with a sign" is a tautology here.**
- The derived Δ² is THH(Z). Its rank part is χ = 1, from π_0 = Z. Its log-torsion Σ_n (−1)^n log #π_n = −Σ_k log k diverges. Weighted by k^{−s} it is ζ′(s) (COMPUTED `out` §(2) at s = 1.5, 2, 3 to 15 digits).
  - At s = 0 this is ζ′(0) = −½log 2π: **W2's constant, identified.**
  - At s = ½ the raw value is ζ′(½) = −3.9226461.
- The homotopy zeta of THH(Z) is Z_THH(s) := Σ_k #THH_{2k−1}(Z)^{−s} = ζ(s) exactly (PROVED, since #Z/k = k; Euler product by unique factorisation of weights). Then **−2 Z_THH′/Z_THH(½) = −2ζ′/ζ(½) = c_∞ to all 20 digits, sign included.**
- But this is circular. The value at ½ exists only by analytic continuation of Σ Λ(n)n^{−s}. Its equality with the archimedean constant is ξ′/ξ(½) = Σ_ρ 1/(½−ρ) = 0, which holds by the pairing ρ ↔ 1−ρ whether or not RH is true. This is the explicit formula with the zero side cancelled by symmetry, i.e. W2's "mirror" (W2 §5.1) in Dirichlet-series form, and gate-12's "global minimal c = c_∞ iff RH (circular)". **Any regularisation of THH/TP data that returns c_∞ does so by using ζ's functional equation, so it encodes no positivity.**
- Bökstedt periodicity has free constants of its own. In the FF analogue, Δ²_S = Δ²_{F_p} × χ(F_p[u]), and χ_reg(F_p[u]) = Σ_{k≥0} 1 is ½ or −½ depending on whether the k = 0 term is regularised (PROVED: 1 + ζ(0) vs ζ(0)). The correct Weil value 2 − 2g requires discarding u entirely, i.e. working over F_p, not S.

**3.5 Addendum (team-lead query): is THH's −½ log 2π half of some scheme's archimedean term?** Script `scripts/abs1_scheme.py`, output `out/abs1_scheme.txt`.

Inputs (CITED-READ):
- g11_delta_squared.md §2: the character scheme gives δ-mass γ + log 2π, the Lévy scheme gives −c_∞, and scheme dependence is total.
- g12_extension_theory.md §2(c): in c-sign, dim-reg/minimal subtraction gives c = MS(μ) = −(γ + log 2π) − log μ.
  - The character scheme is μ = 1.
  - Lévy is log μ = π/2 + 2 log 2 (reproduced: MS(π/2 + 2log 2) − c_∞ = 0 to 30 digits).
  - Equivalently, c is a torsor under the choice of additive character (shift log|a|).

Results (COMPUTED, 30 digits; c-sign throughout):

| scheme | c | c/2 | c/2 − ζ′(0) |
|---|---|---|---|
| character = MS(1) = Γ_C′/Γ_C(1) | −2.41509 | −1.20755 | −0.289 |
| Lévy = c_∞ | −5.37218 | −2.68609 | −1.77 |
| **MS-bar = MS(log μ = −γ)** | **−log 2π = −1.83788** | **−0.918938533204673** | **0 (exact)** |
| g11 Route 2 (ζ-heat) | ¼ | ⅛ | 1.04 |
| Arakelov adjunction | 0 | 0 | 0.919 |

- **Yes, in a precise sense.** ζ′(0) = −½ log 2π is exactly half of the MS-bar point of gate 12's RG line, i.e. minimal subtraction with the Euler constant absorbed, log μ = −γ, giving c = −log 2π. Equivalently it is half of the character scheme with γ removed. It is not half of either geometrically canonical scheme: character is off by 0.289 and Lévy by 1.77. Not halved, it sits at log μ = −γ − ½log 2π, which is unnatural.
- **Where the ½ and the log 2π come from (PROVED).** ζ′(0) = ζ(0)·(ζ′/ζ)(0) = (−½)·log 2π.
  - ζ(0) = −½ is the ζ-regularised number of odd THH groups, Σ_{k≥1} 1.
  - (log Z_THH)′(0) = log 2π is the log-derivative of the homotopy zeta at the integral-weight point s = 0.
  - So the "½" is a regularised count, not a two-leg halving.
- **Evaluation-point dictionary (COMPUTED).** The same functional −2(log Z_THH)′(s) gives c_∞ at s = ½ (Lévy) and −2 log 2π = 2 × MS-bar at s = 0. In this functional, choosing the scheme is choosing where Z_THH = ζ is differentiated: the centre needs the half-twist, the edge s = 0 is integral.
  - The offset between them, c_∞ − (−log 2π) = ψ(½) − π/2 = −(γ + 2 log 2 + π/2), equals gate 12's Lévy-vs-MS-bar shift in log μ (COMPUTED, matches to 15 digits).
  - This also refines §3.1. In c_∞ = ψ(½) − log 2π − π/2, the −log 2π is the scheme-stable "MS-bar core". The ψ and π/2 terms are exactly the part that moves along the RG line.
- **Naturalness (CONJECTURED).** ζ-function regularisation of a lattice sum such as Σ log k is γ-free, which plausibly is why THH lands on the MS-bar point rather than MS(1), whose γ comes from Γ(s) in FP_{s=0}∫|x|^s K. I have not proved that ζ-regularisation of THH data and MS-bar of the archimedean kernel agree as schemes. Nothing in THH(Z) fixes μ (equivalently the character), so THH does not select a scheme. It inherits one from the regulator used on its torsion.
- **Consequence for the verdict.** Downgrade W2's "−½log 2π does NOT match c_∞" from a mismatch to a scheme choice, consistent with gates 11–12: the δ-term is not a number, and c_∞ is only the Lévy/global-FE value of it. The NO verdict is unchanged, because it never rested on that mismatch. It rests on the rational collapse (§1.1), the integer Θ-spectrum (§1.3) and the missing sign (§4.3). A THH constant agreeing with some scheme carries no positivity, just as c_∞'s own match is the functional equation (§3.4, g11 verdict).

## 4. Function-field calibration: Q4

**4.1 π_0 sees C × C (PROVED).** For an F_p-algebra A, HA ⊗_S HA ≃ HA ⊗_{HF_p} (HF_p ⊗_S HF_p) ⊗_{HF_p} HA, so π_*(A ⊗_S A) = (A ⊗_{F_p} A) ⊗_{F_p} A_*, where A_* is the dual Steenrod algebra.
- π_0 = A ⊗_{F_p} A is the honest product: C ×_{F_p} C. For q = p^r it is the disjoint union of r Frobenius-twisted copies of C ×_{F_q} C^{(σ)}, one of which contains Δ.
- The positive-degree part is a constant Steenrod thickening independent of A. It carries no curve classes, and its regularised Euler characteristic is the free constant of §3.4.
- The partial Frobenii F × 1 and 1 × F are honest, with Γ_{F^n}·Δ = N_n.

**4.2 Hodge index reproduces Hasse–Weil (COMPUTED `out` §(7)).**
- E/F_p, with classes f₁, f₂, Δ, Γ_F: f₁·f₂ = 1, Δ·f_i = 1, Γ_F·f₁ = p, Γ_F·f₂ = 1, Δ² = Γ_F² = 0 (g = 1), Δ·Γ_F = p + 1 − a.
- The Gram has signature (1,3) iff |a| < 2√p, and gains a second positive eigenvalue exactly for |a| > 2√p. This holds for p = 5, 7, 101 over a ∈ [−2√p−3, 2√p+3]. That is Weil's proof, live.

**4.3 But not via TP.** TP(C × C) ⊗ K is periodised crystalline cohomology, a vector space over a p-adic field. It carries cup product and Poincaré duality but no ordering, so "Hodge index via TP" is not even a statement. The sign in FF comes from Riemann–Roch on the classical surface π_0 (Castelnuovo–Severi). Hesselholt's Theorem A recovers the zeta function from TP, but not the inequality. (Deninger 2204.02714, as summarised in ASSESSMENT §6: no real-coefficient Weil cohomology for Spec O_K. I did not re-read it here.)

**4.4 Decision under the brief's rule.** FF passes, so I continued. **The pass is diagnostic, though: it works because π_0 S = Z maps onto F_p, so ⊗_S on π_0 equals ⊗_{F_p}, the honest base.** The identical mechanism over Z gives ⊗_Z, which is the collapse.

## 5. Verdict

**NO.**
1. The square Spec(Z ⊗_S Z) is rationally the diagonal (π_0 = Z, K_0 = Z, ⊗Q = Q). It has no graph classes, fibres or NS, so it cannot carry a Hodge index.
2. THH(Z), the derived Δ², is all torsion above degree 0. That torsion encodes, exactly:
   - the prime side (log n = Σ_{d|n} Λ(d), so the Δ-row is Λ(n));
   - the Γ-function at integers ((n−1)!, Morin);
   - ζ at negative odd integers (image of J, Bernoulli denominators).

   All three are Tate-motive data.
3. Frobenius plus circle gives exactly CC's scaling generator Θ, but with integer spectrum. Determinants are Γ-factors. There are no zeros, no n^{−1/2} (no half-twist) and no centre at ½ (TP's periodicity centres at 1).
4. Of c_∞ = ψ(½) − log 2π − π/2, THH supplies only ψ(½). −log 2π needs periods, and −π/2 needs the real structure (F̄∞ / O(2) reflection; THR is CONJECTURED to supply it at one leg). The only THH-internal route to the full c_∞ = −2ζ′/ζ(½) is the functional equation itself, which is tautological and unsigned.
5. In FF the construction works only because π_0 S → F_p is the true base. S is "F₁" only in positive degrees, which are torsion and vanish rationally.

**Precise missing piece.** A base B with π_0 B strictly below Z, or at least with Z ⊗_B Z of rational rank > 1 off the diagonal, carrying a non-Tate "H¹" on which a single Frobenius-type flow has non-integer spectrum, plus the archimedean real structure (periods and F̄∞) built into the same object. The sphere spectrum fails the first clause for the elementary reason π_0 S = Z. This matches W2's "(b) a second factor with non-trivial Jacobian" and the assessment's list item (a), "a common base seeing all primes and ∞ (off-diagonal, rational bulk)".

**By-products handed on** (all checked to ≥ 15 digits):
- (i) c_∞ = ψ(½) − log 2π − π/2, with each term's provenance (THH / periods / real structure).
- (ii) W2's −½log 2π = ζ′(0) of the THH log-torsion series ζ′(s).
- (iii) Z_THH(s) = ζ(s), and the c_∞ identity is the functional equation.
- (iv) The periodic (TP-type) determinant gives sin(πs/2), centred at 1, with log-derivative π/2 at ½.
- (v) Bökstedt torsion = Morin's divided-power correction Γ(n).
- (vi) The FF π_0 calibration and the Hasse signature test.

conjecture1_proved = False. Nothing here is progress on RH.

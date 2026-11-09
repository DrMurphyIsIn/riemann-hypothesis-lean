# G9 (automorphic). The adelic GL₂ tower against the three-way obstruction

2026-10-13. Agent g9-automorphic. AI work, not reviewed. conjecture1_proved = False. Nothing here is progress on RH.
Scripts and outputs: `gate9/automorphic/` (`a1_split_lengths.py`, `a2_tate_weil.py`,
`a3_fibre_weil.py`, each with `*_output.txt`; BLAS pinned to 1). Labels: PROVED (argument given here, or a standard
result cited), COMPUTED, CONJECTURED, SPECULATIVE. Citations marked "from memory" were not re-checked this session.

## Verdict table

| candidate | P1 scale e^t | P2 nef | P3 non-toric H¹ | G1 own form | G2 positions | G3 DH | G4 band | G5 twist | verdict |
|---|---|---|---|---|---|---|---|---|---|
| **A** norm-extended tower X̃ = Sh¹ × R₊ (Betti, L², Eisenstein H¹) | **no** on the non-toric part (Künneth separation, PROVED) | yes (Hodge bundle; multiplier 1) | yes for cusp H¹; **no** for the Eisenstein H¹ that carries ζ | pass | fail (d = 1; Ramanujan) | pass, cheaply (Euler product) | fail | Kronecker line vs χ present, at d = 1 only | **FAILS P1**: the scaling and the non-toric H¹ sit in different tensor factors |
| **B** GL₂ lattice system M₂(A) with det-scaling (fibre product with the scaling site) | yes (function spaces, as in Connes) | **no**: natural form indefinite even for ζ (COMPUTED, 7/7) | **no**: ζ is in the Tate slot ζ(s)ζ(s−1) | **fail** (pairing via trace formula) | fail | pass | fail | fail | **FAILS P2, P3** |
| **C** geodesic flow on T¹Sh, horocycle foliation, Hecke-twisted | yes (leafwise: Ad(a_t) = e^t on n⁺) | yes (positive leafwise forms; Δ ≥ 0) | yes (Maass cusp forms) | pass | **fail** | pass, cheaply | **fail** (log p lengths only on split tori) | **fail** | **MEETS ALL THREE (leafwise sense), FAILS G2, G4, G5** |
| **W** weight-grading control (Künneth projectors on X_K × X_K) | yes | yes | yes | pass | fail | fail | fail | fail | **MEETS ALL THREE, FAILS G2-G5** (shows the triple alone is cheap) |
| **K** Kudla special cycles (Hilbert, unitary, orthogonal) | **no** | yes | yes | pass | fail | pass | fail | fail | **FAILS P1** |

## The tension, and how it resolves in this family

**Statement.** G5 requires ζ-specific positions: Hecke eigenvalues fix the Kronecker line t ↦ (p^{−it})_p and its
position relative to the archimedean phase χ. G2 says that discrete Hecke data carries no sign. Over F_q the
correspondence-wise Hodge index is Σ_χ d_χ|a^{(χ)}|², a count, and the sign that carries RH comes from the Frobenius
graph, which is the Λ-weighted Hecke sum over a whole degree slice.

**Resolution (PROVED as stated, for GL₂ and its relatives).** The tower does contain one structure in which a geometric
sign and position data meet. It sits at the wrong rung.
1. **Where positions and χ meet.** The unitary Eisenstein continuum has Hecke eigenvalues λ_r(p) = p^{ir} + p^{−ir}.
   Its spectral parameter therefore traces the Kronecker line. Its scattering phase φ(½+ir) = Λ(2ir)/Λ(1+2ir) attaches
   that line to the archimedean factor. The geometric sign is self-adjointness of Δ, which makes φ inner. That is
   PROVED, and it gives ξ ≠ 0 on Re s = 1: the spectral PNT, d = 1. Theorem Q (gate 5) quantises d to Z_{≥1}. Over F_q
   the same statement is the trivial bound |α| < q, which fakes also satisfy. So this structure fails G2 at the RH rung.
2. **Where the H¹ sign is position-sensitive.** The Petersson/Rosati sign on the cusp H¹ is position-sensitive, but
   only for the Satake parameters at each p. By Eichler-Shimura (T_p = F + V, FV = p⟨p⟩) it is Weil's theorem for the
   fibre X_K ⊗ F_p, i.e. Ramanujan. a3 COMPUTES this for X₀(11):
   - the fibre Frobenius-graph Toeplitz form is PSD for the true a_p and strongly negative for a fake a_p beyond Hasse
     (min eigenvalue −29 to −620 at p ≤ 23);
   - the tower's Hecke-span Gram is rank-1 PSD for true and fake data alike.
   The tower therefore passes G2 for the wrong zeta functions: those of its fibres, not ζ.
3. **Why ζ never reaches a non-toric H¹ (PROVED; weights plus Chebotarev).** Suppose an Euler-factor decomposition of
   L(H^i, s) contains ζ(s − j). Then equal Frobenius characteristic polynomials at almost all p, together with Chebotarev
   and Brauer-Nesbitt, give a summand Q_ℓ(−j) in H^{i,ss}. That summand is pure of weight 2j.
   - For smooth projective X_K, H¹ is pure of weight 1 (Deligne), so ζ cannot occur in it.
   - For the open curve Y_K, ζ(s−1) occurs only in the weight-2 Eisenstein part, a sum of copies of Q(−1). Those copies
     are the H¹ of the punctured discs at the cusps, i.e. H¹(G_m)(−1). That is the toric part.

   So in any motivic theory on the tower, ζ is Tate. Gate 4's "pole slot" is a theorem, not an accident of level 1.

The tension therefore resolves negatively for automorphic geometry. The tower couples positions to χ and has geometric
signs, but only at d = 1 (point 1) or locally in p (point 2). The d → 0 sign would have to be attached to the
degree-slice correspondence D(f) = Σ f(log n)Λ(n)n^{−1/2}T_n acting on a non-toric H¹ in which ζ's zeros are
eigenvalues. Point 3 excludes that in every motivic theory. Any automorphic candidate must be non-motivic in its ζ-slot.
Candidate C is, and in C ζ appears as resonances.

## 1. Property 1 for the tower: the three proposed flows

**(i) The centre A^×** (PROVED). A_f^× is totally disconnected, so its connected subgroups are trivial.
- **Z(R)⁺ = R₊.** With the usual K_∞ ⊇ Z(R)⁺ it acts trivially on Sh_K.
- **Keeping R₊.** If K_∞ = SO(2), then GL₂(A) = GL₂(A)¹ × R₊ (central at ∞, |det| bijective) and GL₂(Q) ⊂ GL₂(A)¹ by
  the product formula. Hence X̃ := GL₂(Q)\GL₂(A)/SO(2)K_f = X¹ × R₊, and the flow is translation on the contractible
  factor. It is properly homotopic to the identity, so it is trivial on H^* and on H^*_c.
- **Coefficients.** On H^*(Sh, V_λ) the centre acts through the central character of λ, a scalar independent of the
  degree i. It never produces the pattern 1, e^{t/2}, e^t on H⁰, H¹, H².
- **Hodge bundle.** φ_t^*[ω] = [ω]: multiplier 1.

**(ii) The norm twist π ↦ π ⊗ |det|^t** (PROVED). It shifts the infinitesimal character by t. By Wigner's lemma,
H^*(g, K; π ⊗ |det|^t ⊗ V) ≠ 0 forces the infinitesimal character to equal that of V^∨, so for fixed V at most a
discrete set of t is cohomological. No connected family acts on cohomology. What the twist does act on is the Hecke
algebra, through α_t(T_n) = n^{−t}T_n. That is the Mellin grading by log n, a family of automorphisms of
correspondences, not of a cohomology.

**(iii) A "continuous Hecke" limit** (PROVED). Every continuous homomorphism R → GL₂(A_f) is trivial, so there is no
Hecke flow. The only continuous object is the distribution D(f) above. On X̃ the operator T_n factors as
T_n¹ ⊗ τ_{log n} (diag(p,1)_p has |det| = 1/p). The degree slice is therefore the grading of (ii), carried by the R₊
factor.

**Hecke multipliers** (PROVED). T_n has bidegree (σ₁(n), σ₁(n)), so its similitude ratio is 1. An asymmetric multiplier
p appears only on the fibre mod p, through F^tF = p: a discrete semigroup with no archimedean place.

**Künneth separation** (PROVED, from (i)-(iii)). On L²(X̃) = L²(X¹) ⊗ L²(R₊), every scaling with multiplier e^{ts} acts
on the second factor, which is GL₁ and toric. The cusp H¹ lives in the first factor, where the multiplier is 1.

## 2. Candidates

**A. Norm-extended tower** (brief's example (a)). The objects are X̃ over all K_f. The cohomology is one of Betti,
L², or Eisenstein H¹_Eis = image of H¹ → H¹(∂). Flow: central R₊. Classes: ω and the Hecke graphs T_n.
- P1 fails by §1.
- P2 holds: ω is ample on the Baily-Borel compactification and T_n^*ω = σ₁(n)ω.
- P3: the cusp H¹ is non-toric. H¹_Eis is restricted from the boundary, whose strata are torus bundles under
  B = TN; Eisenstein classes are induced from T = GL₁ × GL₁. So H¹_Eis is toric, and it is the only H¹ carrying ζ
  (§0, point 3).
- G1 passes. Petersson, the Maass-Selberg relations and Faltings-Hriljac/Gross-Zagier heights are the tower's own forms,
  but on X(1) the global height pairing is 0 (gate 4).
- G2 fails: d = 1 or Ramanujan.
- G3 passes cheaply: DH has no Hecke module (gate 4 §4).
- G4 fails: the sign never involves cancellation of the band by prime terms.
- G5: §0 point 1.

One remark. The tower's arithmetic Hodge index does reach the centre s = ½ at one point. Gross-Zagier (L'(f,1) ≥ 0,
since Néron-Tate heights are ≥ 0) and Waldspurger (L(f,½) as a square) both give such signs, from memory. These are
signs of central values, which GRH implies; they say nothing about zero positions. For ζ the analogues are edge values
(Colmez, gate 4 item 5).

**B. GL₂ Q-lattice system × scaling** (brief's example (b): a fibre product with the scaling site). Replace GL₂(A_f)
by M₂(A_f) and keep det-scaling. This is the Connes-Marcolli GL₂ system (from memory): its partition function is
ζ(β)ζ(β−1), and degenerate lattices give periodic orbits, as Connes's adele class space does for GL₁.
- P1 holds in Connes's functional-analytic sense, with multiplier e^{ts} on Mellin classes.
- The Lefschetz side at time log n is the Eichler-Selberg class-number sum Σ_t H(4n − t²) (gate 4 h1). Its spectral
  side is ζ(s)ζ(s−1), which is L(Q ⊕ Q(−1)): Tate. **P3 fails.**
- P2: the natural form is Weil's form for ζ(s)ζ(s−1) at its symmetry centre s = 1. ζ's zeros sit at distance ½ from
  that axis, so the form is indefinite for ζ itself. Weil's criterion makes this PROVED. a2 COMPUTES it on the zero
  side (60 zeros, 24 Gaussian bumps): 7 negative of 14 nonzero eigenvalues, against 0 negative for ζ at ½.
  Renormalising each factor separately gives two copies of GL₁'s Weil form, i.e. Connes's case with nothing gained.
- G1 fails: on the graph span the pairing exists only through the trace formula (Lemma B).

**C. Geodesic flow with horocycle foliation and Hecke twists** (the strongest).
- **Construction.**
  - Space: M = GL₂(Q)\GL₂(A)/Z(R)K_f (at level 1, T¹(PSL₂(Z)\H)).
  - Flow: φ_t = right translation by a_t = diag(e^{t/2}, e^{−t/2}) at ∞, which is connected.
  - Foliation F: the strong-unstable (horocycle) foliation.
  - Correspondences: T_n ∘ φ_t. These commute because Hecke acts at finite places.
  - Cohomology: reduced leafwise cohomology / Ruelle-resonance spaces. This is the Deninger-Juhl picture, from memory.
- **P1** (PROVED for the class). Ad(a_t) acts on n⁺ by e^t, so φ_t multiplies the leafwise length form by e^t. Leafwise
  cohomology is not homotopy invariant, so the C4 obstruction does not apply.
- **P2** (PROVED). Positive leafwise forms form a cone preserved by φ_t and by T_n. The spectral sign is Δ ≥ 0 on L².
  Neither is an intersection-theoretic nef cone.
- **P3** (cited, from memory: first-band Ruelle resonances ↔ Laplace eigenvalues, Dyatlov-Faure-Guillarmou, for compact
  quotients; CONJECTURED with cusps). Maass cusp forms are non-toric.
- **G1 passes.** The Hecke-twisted Selberg trace formula is computed on M itself.
- **Where ζ is** (from memory: Hejhal; Venkov). The Selberg zeta Z_Γ has zeros at s = ρ/2, which are poles of the
  scattering determinant Λ(2s−1)/Λ(2s). Under RH these are resonances on Re s = ¼, parallel to the unitary axis
  Re s = ½ and disjoint from it. This is gate 4 §1.3. Self-adjointness constrains the spectrum, not resonances.
- **G4: split dichotomy** (PROVED, elementary; a1 COMPUTED 127 split / 6534 non-split (n, t) pairs for n ≤ 60, 0
  violations). A class of det n and hyperbolic trace t has e^ℓ = ε/ε′ with ε, ε′ the roots of x² − tx + n.
  - e^ℓ is rational iff t² − 4n is a square, i.e. iff the class is split over Q.
  - Lengths log p occur exactly for the split classes, e.g. diag(p, 1) with t = p + 1, which fix cusps. Their total
    weight Σ_{ad=n} min(a, d) = λ(n) is gate 4's cusp term.
  - Non-toric orbits have lengths 2 log of a quadratic unit.

  So the Λ-weighted prime side of Weil's formula sits entirely in the toric part. G4 fails, because the band could only
  be cancelled by toric terms.
- **G5 fails.** Self-adjointness holds for every lattice Γ, arithmetic or not, so it is blind to the twist class.
- **G3 passes cheaply.** Gindikin-Karpelevich forces φ = ξ-ratios, and no Γ has DH scattering.

**W. Weight-grading control.**
- **Construction.** On X_K × X_K, set Γ_t = π₀ + e^{t/2}π₁ + e^tπ₂, using the Künneth projectors, which are algebraic on
  a curve: Γ_t = (1 − e^{t/2})(pt×C) + e^{t/2}Δ + (e^t − e^{t/2})(C×pt). This is a connected family of real
  correspondences. It escapes the homotopy theorem because it is not a family of maps.
- **Properties.** Γ_t^*[ω] = e^t[ω], the nef cone is preserved, and H¹ is the cusp H¹. All three properties hold.
- **Why it is empty.** Γ_t·Δ = 1 + e^t − 2g e^{t/2} (a3 COMPUTED), and the primitive Gram is −2g(Σ a_k e^{t_k/2})²,
  rank 1 (a3: one eigenvalue −60.2, the rest 0). Every "Frobenius eigenvalue" is placed at the real point e^{t/2}, so the
  construction is position-blind.

W proves that the three properties are cheap. The guards carry the content.

**K. Kudla special cycles** (Hilbert modular surfaces, U(n,1), GSpin; from memory: Hirzebruch-Zagier, Kudla-Rapoport-
Yang, Li-Zhang's proof of Kudla-Rapoport).
- G1 passes: these are genuine arithmetic intersections.
- Their generating series are derivatives of Siegel-Eisenstein series in the Siegel-Weil parameter s. That s is a
  deformation parameter of a section, not a flow on a cohomology, so **P1 fails**.
- ζ (or ζ_F) appears only in normalising factors at integer-shifted arguments (Theorem Q).
- Hilbert modular varieties add a central torus R₊^{[F:Q]}. Its norm-one directions descend to compact tori (units),
  where the flow is again trivial on H^*.

## 3. Function-field version

Work over K = F_q(C). The tower becomes Drinfeld modular curves and Bruhat-Tits quotients Γ\T, inside moduli of
shtukas Sht^r with r legs on C (from memory: Drinfeld, L. Lafforgue, Yun-Zhang).
- **A ↦ Drinfeld modular curves (one leg).** The cusp H¹ realises cusp forms. The Hodge index on the fibres over closed
  points x ∈ C gives Ramanujan at x. ζ_C enters Harder's constant terms as ζ_C(z)/ζ_C(z+1), which is d = 1, the trivial
  bound. **This reproduces Weil's proof only for the fibres, not for ζ_C.**
- **C ↦ Γ\T.** The Ihara/Selberg positivity is the self-adjointness of the adjacency operator. It holds for any graph
  quotient, and ζ_C enters only through scattering at the cusps. It is position-blind and does **not** reproduce Weil.
- **Where Weil's proof lives.** Weil's proof for ζ_C uses C × C. In shtuka language C × C is the leg space of r = 2:
  GL₁-shtukas with two legs form a Pic_C(F_q)-torsor over C × C via the Lang isogeny, and the Frobenius graph is partial
  Frobenius. Yun-Zhang obtain L^{(r)}(π, ½) as intersection numbers on Sht^r, using r legs.
- **Over Q.** Shimura varieties are the r = 1 case: one leg, Frobenius only at individual p. There is no r = 2 leg space
  (Spec Z × Spec Z). So the tower over Q is structurally the one-leg object, and Weil's sign lives on the missing
  two-leg base.

## 4. Best candidate and exactly what it lacks

**C** is the only candidate meeting all three properties with its own pairing (G1). It does so in the leafwise sense,
and for non-compact quotients partly CONJECTURED. It lacks three things, and each is a PROVED separation inside GL₂:
1. **ζ in the self-adjoint spectrum.** ζ's zeros are resonances (s = ρ/2, Re ¼), not leafwise-H¹ eigenvalues. Moving
   them onto the unitary axis is d < 1, which Theorem Q excludes. By §0 point 3, no motivic substitute exists.
2. **Prime-length orbits in the non-toric part.** Orbits of length log p^k are exactly the split (cusp, toric) classes
   (a1). Every non-toric orbit has the length of a quadratic unit.
3. **A twist-sensitive sign.** Δ ≥ 0 holds for every lattice, so the sign is blind to the twist class.

**Summary.** The GL₂ tower supplies every ingredient the brief asks for, but in mutually orthogonal pieces:
- the scaling with multiplier e^t lives on the GL₁/det factor (Künneth separation);
- the primes live on the split torus (split dichotomy);
- ζ lives in the Tate slot (weight lemma);
- the geometric sign lives on the cusp H¹ and the self-adjoint spectrum, where it gives Ramanujan and d = 1.

The function-field dictionary says why. The tower is the one-leg moduli, and Weil's sign needs the two-leg base. A
candidate that escaped would have to supply, over Q, the analogue of GL₁-shtukas with two legs: a C × C with partial
Frobenii, i.e. the square of Spec Z that gates 6 and 8 found missing (SPECULATIVE, and not supplied by any automorphic
object examined here).

conjecture1_proved = False.

## Citations

From memory, not re-verified this session:
- Deligne (Weil I/II; Formes modulaires et représentations ℓ-adiques); Eichler-Shimura; Wigner's lemma (Borel-Wallach).
- Hejhal, *The Selberg Trace Formula for PSL(2,R)* vol. 2; Venkov (Selberg zeta of the modular group, zeros at ρ/2).
- Sarnak, Shalika volume 2004 (spectral non-vanishing on Re s = 1).
- Dyatlov-Faure-Guillarmou (Ruelle resonances, first band); Deninger and Juhl (leafwise cohomology, dynamical zeta).
- Connes-Marcolli GL₂ system (partition function ζ(β)ζ(β−1)).
- Gross-Zagier 1986; Waldspurger 1981; Colmez 1993; Kudla, Kudla-Rapoport-Yang, Li-Zhang (Kudla-Rapoport);
  Hirzebruch-Zagier.
- Drinfeld (elliptic modules, shtukas); L. Lafforgue; Harder (Eisenstein series over function fields); Yun-Zhang,
  Ann. of Math. 2017.

Internal: gate4/g4_hecke.md, g4_axis_half.md; gate5/g5_dladder_structures.md (Theorem Q); gate6/g6_transport.md
(Lemma B); [auditor's tree]/q2_funcfield/FUNCFIELD_FILTER_2026-10-12.md; scale1/J/jacobian.md;
ly1/gates/gate0.md.

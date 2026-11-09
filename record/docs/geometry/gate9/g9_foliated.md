# G9 (foliated). Deninger-type laminations against the three-way obstruction

2026-10-13. Agent g9-foliated. AI work, not reviewed. conjecture1_proved = False. Nothing here is progress on RH.
Scripts and outputs are in `gate9/foliated/`: `f0_solenoid.py`, `f1_cm_solenoid.py`, `f2_nil_cohomology.py`,
each with `f*_out.txt`; `arxiv_listing.xml`, `s*.xml` (API listings); PDF texts of math/0505354, 0709.2801, math/0603576, math/0204194.
Labels: PROVED (argument given, or standard with citation), COMPUTED, CITED-READ (read in the PDF here), CITED-ABS (arXiv
abstract checked), FROM MEMORY (unverified), CONJECTURED, SPECULATIVE.

## Verdict table

| candidate | P1 e^t | P2 nef/polar. | P3 non-toric H¹ | G1 own form = Weil | G2 positions | G3 DH | G4 band | G5 twist | verdict |
|---|---|---|---|---|---|---|---|---|---|
| **C0** adelic solenoid A_Q/Q; R-translation; one-prime suspension | no (translation); yes (suspension) | yes (leaf volume) | **no**: H̄¹ = top degree, eigenvalue in the pole slot | no: Lefschetz = G_m count | n.a. (G_m) | n.a. | no ∞ term | n.a. | **FAILS P3** |
| **C1-loc** Deninger's CM elliptic solenoid, one split p | yes | yes (leafwise conformal) | yes (π, π̄; \|π\|² = p) | yes, for ζ(E/F_p) (Thm 7.8) | **pass** (conformal ⇔ \|π\| = √p) | n.a. | no ∞ | **fail** (SO(2)-blind) | local/function-field model only |
| **C1-glob** (A_K/K × R*₊)/K^×, K imaginary quadratic | yes | yes (conformal metric via the R*₊ weight) | **no**: H̄¹ = 0 | **no**: no closed orbits (ker(κ−1) = 0) | n.a. | n.a. | n.a. | fail | **FAILS P3 and G1** |
| **C2** Anosov nilmanifold suspension (non-abelian) | yes (entropy class) | no in general (not conformal) | **no**: H¹ = abelianisation; weights monomial | no: one period | n.a. | n.a. | n.a. | n.a. | **FAILS P3** (and P2) |
| **C3** GL₂ horocycle lamination, geodesic flow, Hecke on transversal | yes | yes (unitarity) | yes (Maass spectrum) | own form yes; **Weil no** (Selberg; ζ only at d = 1) | fail | pass, vacuous | fail (Plancherel ≥ 0) | fail | **MEETS ALL THREE (for Selberg's zeta), FAILS G2, G4, G5**; = g9-automorphic's C |
| **C4** Connes-Meyer adele class space read as a lamination | pole class only | **no** (positivity ⇔ RH) | yes (spectrum = zeros) | **yes** (derived) | trace form yes, sign no | pass | band present, no mechanism | untestable (no form) | **FAILS P2** |

Best by the letter: C3, which meets all three for the wrong zeta. Best for ζ: C4. It lacks P2, and specifically it lacks
leaves: Deninger's sign mechanism needs 2-dimensional conformal leaves, and C4's leaves are 0-dimensional (§6).

**The tension (G5 versus G2), stated in foliated language.** In Deninger's dictionary the linearised return map at a
closed orbit γ_p is T φ^{log p}|_{TF} = p^{1/2}·O_p with O_p ∈ SO(2) (math/0505354, Remark 7.6(5), CITED-READ). Every
sign mechanism available on a lamination comes from conformality (Thm 4.1) or from unitarity. Both constrain only the
modulus p^{1/2}. They are invariant under O_p ↦ e^{iθ_p}O_p, which is exactly the prime-phase twist of G5. The positions
(the O_p, i.e. Satake phases) are where Hecke data lives, and no foliated mechanism puts a sign on them. No candidate
below resolves this. C1-loc and C3 sit on the sign side; C4 sits on the positions side.

## 1. C0: the adelic solenoid A_Q/Q

**(a) Construction.** S = A_Q/Q is compact, connected and abelian, with dual group Q. The leaves are the cosets x + R, all
dense. Q^×₊ acts by automorphisms x ↦ qx. The R-translation flow runs along the leaves. The suspension of a single
prime is X_p = (S_p × R*₊)/p^Z, with S_p = A_{{∞,p}}/Z[1/p] = R ×_Z Z_p and flow (x, λ) ↦ (x, e^tλ). This is Deninger's
§7.7 with M = R/Z and f = ×p (CITED-READ, Thm 7.8, χ_Co = χ(M)·l = 0).

**(b) Cohomology (PROVED).** In Fourier modes χ_a (a ∈ Q), d_F χ_a = 2πia χ_a dx. So every a ≠ 0 mode is exact, and
since 0 is a limit point of Q the range is not closed. Then H̄⁰ = C, H̄¹ = C·[dx], and the non-reduced H¹ is
non-Hausdorff and carries no spectral data. Pullback by ×q fixes H̄⁰ and multiplies [dx] by q. On X_p the generator Θ
has spectrum {2πik/log p} on H̄⁰ and {1 + 2πik/log p} on H̄¹.
- **P1.** The translation flow fails: it is leafwise homotopic to the identity, so its multiplier is 1. The suspension
  meets P1, since φ^t*[λ dx] = e^t[λ dx].
- **P2.** Met. The positive cone of leafwise volume forms is preserved because e^t > 0.
- **P3. FAILS.** H̄¹ is the top degree of 1-dimensional leaves, so its eigenvalue sits in the pole slot s = 1, not on
  Re s = ½. The Lefschetz number is tr H̄⁰ − tr H̄¹ = 1 − p^k = −#G_m(F_{p^k}), so the H¹ is exactly of G_m type. The
  obstruction is the leaf dimension, not commutativity: C1 below is also abelian and has a genuine middle-degree H¹.

**(c) Globalising kills the orbits (COMPUTED, f0).** On A_S/Z_S the count is #Fix(×p^k) = ∏_{v∈S}|p^k − 1|_v (Lind-Ward,
FROM MEMORY; the formula is elementary). With S = {∞, p} it equals p^k − 1. Adding primes to S removes them: for p = 2,
k = 1..6 the count is all ones once S ⊇ primes ≤ 31. On the full A_Q/Q, ker(m) = 0 for every m ∈ Q^×, so there are no
periodic points. The prime closed orbits of Deninger's dictionary cannot live on the additive adelic solenoid.

**(d)** The function-field version is the suspension of G_m: there is no H¹ and Weil's proof is empty. **(e) FAILS P3.**

## 2. C1: Deninger's CM elliptic solenoid, locally and globally

**(a) Local construction (CITED-READ, math/0505354 §7.7, Example).** Let E/F_p be ordinary, lifted to C/Γ with CM by O_K,
and let Frobenius correspond to π with ππ̄ = p. Then X = (C ×_Γ T_πΓ) ×_{p^Z} R*₊ with T_πΓ ≅ Z_p. The leaves are copies
of C, and the metric g = e^t Re(ξη̄) is conformal with α = 1.
- H̄⁰ = C (Θ = 0), H̄² = C (Θ = 1), and H̄¹ = span(dz, dz̄) ⊗ (circle modes).
- On H̄¹ the spectrum is {log π/log p + 2πik/log p}, which is the zeros of ζ(E/F_p).
- Deninger's Thm 4.1 gives Θ = ½ + skew on H̄¹, with form (h, h′) = tr(h ∪ *_F h′).

**(b) Checks (COMPUTED, f1).** For y² = x³ − x and p = 5, 13, 17, brute-force #E(F_{p^k}) equals the leafwise Lefschetz
number 1 − (π^k + π̄^k) + p^k at every k tested (k ≤ 4, 3, 3). Multiplication by π is a similitude with MᵀM = pI. So
P1-P3 all hold, and positivity is the statement that z ↦ πz is conformal with factor |π|² = deg F = p. This is the genus-1
Rosati form (End⁰ = K, Rosati = complex conjugation), seen as the leafwise Hodge-Riemann form i dz∧dz̄. G2 passes, since
conformality is equivalent to |π| = √p. G5 fails: rotating π ↦ e^{iθ}π keeps MᵀM = pI. The twist is excluded only by
integrality of the Lefschetz numbers (θ = 0.7 gives 4.95, 34.90, … at p = 5, COMPUTED). This repeats SCALE-1's finding
that the Euler product sits in effectivity S4, not in positivity. Limits stated by Deninger himself: liftings with
Frobenius "almost never" exist, and Leichtnam (math/0603576, CITED-ABS) proves Re = ½ for laminations with p-adic
transversals, assuming transversally locally constant harmonic forms. Existence is known only for elliptic curves.

**(c) Global construction (own).** X_K = (A_K/K × R*₊)/K^×, with κ·(x, λ) = (κx, |κ|²_∞λ). The flow scales λ, and the
leaves are the C-cosets. Each piece fails as follows:
- **Quotient.** The action is not proper: {q : q[1,2] ∩ [1,2] ≠ ∅} is infinite. The quotient is therefore of Connes
  type, and I work K^×-equivariantly on A_K/K × R*₊.
- **Conformal metric.** g = λ^{−1}|dz|² is K^×-invariant and φ^t-conformal. So the R*₊ coordinate supplies the weight
  function, and P1 and P2 hold equivariantly (PROVED). Without the suspension coordinate there is no continuous positive
  function h on compact A_K/K with h(κx) = |κ|^{−2}h(x) (iterate κ with |κ| > 1). That is Deninger's remark ("I do not
  think that such a metric will exist", p. 19) in concrete form.
- **H̄¹ = 0 (PROVED).** The Fourier argument of C0 gives H̄¹(A_K/K) = C dz ⊕ C dz̄. On the suspension an equivariant
  class h(λ)dz needs h(|κ|²λ) = κ h(λ). With κ = −1 this forces h = 0, and the same holds for dz̄. Restoring a class
  means choosing a Hecke character of ∞-type (1, 0). The class then has a single eigenvalue, because the norm group is
  dense and there are no circle modes.
- **No closed orbits (PROVED).** ker(κ − 1) on A_K/K is 0, as in C0(c).
- **Verdict. FAILS P3 and G1.** Conformality survives globalisation; the periodic orbits and the middle-degree spectrum
  do not.

## 3. C2: non-abelian Anosov suspensions

**(a)** Take N/Γ a nilmanifold with a hyperbolic automorphism A and suspend it to X = N/Γ ×_{Z} R. Deitmar and Deninger
(math/0204192, CITED-ABS) identify the reduced leafwise cohomology of the unstable foliation with H*(n^u) (Nomizu).

**(b) Cohomology.** H¹(n) = (n/[n,n])* (PROVED, standard), so non-abelian structure never enters H¹. For the free 2-step
nilpotent n on three generators (dim 6) the Betti numbers are 1, 3, 8, 12, 8, 3, 1 (COMPUTED, f2). Every weight is a
monomial μ^w in the eigenvalues of A on the abelianisation.
- **Count lemma (PROVED).** A suspension of one map with period ℓ and finite-dimensional base cohomology has spectrum
  equal to a finite union of arithmetic progressions s₀ + 2πiZ/ℓ. Its counting function is then linear in T, while ζ
  has N(T) ~ (T/2π) log(T/2π). So no single-map suspension with finite H̄* can carry ζ.
- The closed-orbit lengths of such a suspension lie in ℓZ, whereas the log p are Q-independent.
- **P2.** Anosov maps are not conformal unless the unstable spectrum is a single modulus.

**(c-e)** The guards do not apply. **FAILS P3 (and P2).**

## 4. C3: the GL₂ horocycle lamination

**(a)** X = GL₂(Q)\GL₂(A)/K_f Z(R), with F the stable horocycle foliation (1-dimensional leaves), φ^t the geodesic flow
a_t, and Hecke correspondences on the transversal GL₂(A_f)/K_f. This is g9-automorphic's candidate C. I add only the
leafwise reading.

**(b) Leafwise reading.** The reduced H̄¹_F is dual to the horocycle-invariant distributions. In each principal or
complementary series component with Laplace eigenvalue λ = s(1 − s), the space is 2-dimensional. The geodesic flow acts
on it with exponents s and 1 − s (Flaminio-Forni, Duke 2003, FROM MEMORY; the line-model derivation is elementary:
Lebesgue measure and the value at ∞ scale by (1 ± ν)/2 with ν = 2s − 1).
- **P1.** The Haar class has multiplier e^t, since horocycle length scales by e^t.
- **P2.** Unitarity of L²(Γ\G) gives Re s = ½ OR s ∈ (0, 1) real, the complementary series. For PSL₂(Z) there are none.
  For congruence level N this is Selberg's eigenvalue conjecture, which is open.
- **P3.** The Maass spectrum is non-toric.
- **Where ζ sits.** ζ enters only through the Eisenstein constant term ξ(2s − 1)/ξ(2s), at d = 1 (Theorem Q). Log p
  lengths arise only on split tori, the toric part. g9-automorphic proves the Künneth/Chebotarev separation and
  computes the rest.

**(c) Guards.** G1 passes as "own form" (the Selberg trace formula is Lefschetz for this flow), but it is not Weil's.
G4 fails: the archimedean term is the Plancherel density (area/4π) r tanh πr ≥ 0, with no band to cancel, so the
positivity is archimedean-only. G2 fails: over F_q(T) the flow becomes T_∞ on the Bruhat-Tits quotient, and unitarity
gives only |λ| ≤ q + 1. Ramanujan at ∞ comes from Drinfeld modular curves, i.e. Weil. G5 fails: the positivity is
archimedean, so it is blind to finite-place phases.

**(e) MEETS ALL THREE, FAILS G2, G4, G5.** It does not see ζ in H¹.

## 5. C4: the Connes-Meyer adele class space, read through Deninger's dictionary

**(a)** X = A_Q/Q^× with R*₊ ⊂ C_Q acting. The H¹ is Meyer's space: the cokernel side of E: S(A)₀ → S(C_Q) (Connes
math/9811068; Meyer math/0412277, CITED-ABS: "an operator on a nuclear Fréchet space whose spectrum is the set of
non-trivial zeros", with the explicit formula as a character formula). The match with Deninger's conjectured formula
(32)/(35) is term by term:
- closed orbits of length log p are the strata x_p = 0;
- the fixed point at ∞ (x_∞ = 0) carries W_x = |1 − e^{κt}|^{−1}, which is Connes's weight. Gates 3 and 8 found the
  same weight e^{u/2}/sinh u.

**(b) Properties.**
- **P3.** Met: the spectrum is the zeros.
- **P1.** Only the pole class (Θ = 1) has multiplier e^t, and it is not polarising.
- **P2. FAILS.** Connes, Consani and Marcolli (math/0703392, CITED-ABS) cast the explicit formula as a Lefschetz
  formula and state "RH becomes equivalent to the positivity of the relevant trace pairing". SCALE-1's SP collapse says
  the same: any invariant Hermitian similitude form is equivalent to RH.

**(c) Guards.** G1 passes: the spectrum and trace formula are derived from Fourier analysis on A_Q, not inserted
(Connes's Theorem 4 for finite S was checked numerically by gate 3; the global statement is Meyer's). G3 passes: DH is
not an isotypic component, since the χ and χ̄ pieces are separate. G4: the band is present (W_∞) and the construction
offers no mechanism for the primes to cancel it. G2: over F_q the same space exists (CCM). Its trace form is Weil's,
hence position-sensitive, but its sign is imported from C × C, so the space itself is not a sign source. G5 cannot be
tested, because there is no form.

**(d) Why the foliated sign mechanism does not apply (PROVED, definitional).** Deninger's Thm 4.1 needs H̄¹ in the middle
degree of 2-dimensional leaves, with a Hodge star commuting with φ^t (CITED-READ: "Θ = α/2 + S, S skew"). In X the flow
lines are the R*₊-orbits. The directions transverse to them are Ẑ^× and the strata, which are totally disconnected. The
leaves of F are therefore points, the leafwise de Rham complex is Ω⁰ alone, and the reduced leafwise H¹ is 0. Meyer's
H¹ is a cokernel, not leafwise cohomology, so it has no *-operator.

**(e) FAILS P2.**

## 6. The best candidate and exactly what it lacks

C1 and C4 split Deninger's dictionary between them:

| ingredient | C1-glob (additive, A_K/K) | C4 (multiplicative, A_Q/Q^×) |
|---|---|---|
| 2-dim conformal leaves, Hodge star, flow-compatible metric (P1, P2) | yes | no (0-dim leaves) |
| closed orbits of length log p, fixed point at ∞ with Connes's weight (G1) | no (ker(κ−1) = 0) | yes |
| infinite middle-degree spectrum (P3) | no (H̄¹ = 0) | yes (Meyer) |

What C4 lacks is a lamination of A_Q/Q^× whose leaves are real surfaces. They must be transverse to the R*₊-orbits,
carry a conformal structure for which φ^t has factor e^t, and admit an invariant transverse measure. Its reduced H̄¹ must
contain Meyer's spectrum. In C1 the C-leaves are additive cosets and the orbits are multiplicative strata, so the two
structures are additive and multiplicative respectively. Making them coexist on one space is the ring structure of the
adeles, i.e. the "square" of gates 6 and 8 (SPECULATIVE identification).

Even if such an X existed, two constraints remain:
- **G5.** Thm 4.1's positivity is invariant under unitary leafwise-flat twists. The *-operator and the transverse
  measure are unchanged by a unitary holonomy (PROVED). So ζ-specificity would have to sit entirely in the existence of
  X with its fixed point. Deninger notes that conjecture 5.1 "has not yet been verified in the presence of fixed points".
- **G4.** The flow has a fixed point at ∞, and in Deninger's formula the fixed-point term is the archimedean term. Its
  band (|t| < 6.29) is negative, so the conformality argument would have to absorb a negative archimedean density
  globally. SCALE-1 B showed no positive archimedean factor exists. Deninger himself expects to need the Kähler
  identities rather than a conformal metric ("I do not think that such a metric will exist for dynamical systems
  relevant to number fields", CITED-READ).

## 7. Function-field version (step 4)

Deninger's analogue over F_q is the suspension of Frobenius. For CM-liftable ordinary elliptic curves it is C1-loc, which
is proved and computed here. Weil's proof works there, and its positivity is the leafwise Hodge-Riemann form of a
conformal π. That is the genus-1 Rosati form, the same mechanism as g6_ff_dictionary's "ample f₁ + f₂ via RR" and
SCALE-1's "Θ ample on J" (δ*Θ links them). For general curves no lamination is known (Leichtnam).

Over Q, what survives is local. Conformality at each split prime gives |π| = √p, i.e. Ramanujan for CM Hecke characters,
which is already a theorem. It does not survive globalisation (§2c) and does not reach ζ, which sits in H⁰/H² in C0, C1
and C3 alike. That is the gate-4 fact in foliated form: in every homogeneous lamination checked, the trivial
representation contributes only to the edge degrees.

## Citations (arXiv listings checked 2026-10-13)

- Deninger: math/0505354, 0709.2801, math/0204110, math/0204194, math/0204111 (with Singhof), math/0204192 (with
  Deitmar), 1001.1621, 1807.06400, 2204.02714, 2301.11643.
- Leichtnam: math/0603576 (sole author; the brief's "Kim and Leichtnam" does not match the listing, and no Kim-Leichtnam
  paper was found); 1307.3851 (flat-bundle Lefschetz).
- Álvarez López, Kordyukov and Leichtnam: 2402.06671.
- Connes: math/9811068. Meyer: math/0311468, math/0412277. Connes, Consani and Marcolli: math/0703392. Morishita:
  2508.15971.
- Flaminio-Forni (Duke 2003): FROM MEMORY, not on arXiv under that title.

## Reproduce

Run `[local engine dir]/venv/bin/python f0_solenoid.py` (and likewise `f1_cm_solenoid.py` and `f2_nil_cohomology.py`) in
`gate9/foliated/`, with BLAS pinned (OPENBLAS_NUM_THREADS=1). Each runs in seconds.

## Addendum (2026-10-13): does a leafwise e^t multiplier force an end along the flow? (reply to e9's Lemma S step 1)

This addendum responds to `[auditor's tree]/lemma_s/LEMMA_S_STEP1_2026-10-13.md`, read only. Its claim is that on compact
C_p × C_p the monodromy rescales a graph's jump by 1/p, so J = J/p and J = 0. The answer for laminations is: **not on its
own, but yes over Q with all primes and a connected flow.**

1. **Manifolds: compactness kills e^t (CITED-READ).** Deninger's Cor 5.5, Remark 2 covers compact manifolds with a
   codimension-1 foliation and a transverse conformal flow. There the conditions force α = 0, so the flow is isometric.
   The closed-orbit coefficients satisfy |det Tφ|TF| = 1, so the trace formula is even in t. With Re ρ = α/2 this forces
   α = 0. This is the manifold form of e9's J = J/p ⇒ J = 0.

2. **Solenoids absorb e^t without an end (CITED-READ, checked).** Deninger's CM example (C1-loc) is compact and has
   α = 1. The leaf expands by |π|² = p around the closed orbit. The p-adic transversal T_πΓ ≅ Z_p contracts its Haar
   measure by 1/p. The transverse measure is µ = e^t dt ⊗ Haar, and the monodromy around the loop is
   e^{log p}·(1/p) = 1 (the product formula). The solenoid M̄ = lim(M ← M ← …) along f is exactly e9's second option, the
   Frobenius-twisted gluing. So e9's dichotomy (unwind with an end, or twist) holds here too, with "twist" equal to
   "solenoid". A real contracting transversal also absorbs e^t: in C3, Haar = (horocycle e^t) × (opposite horocycle
   e^{−t}) on compact Γ\G, an Anosov compensation in codimension 2.

3. **A connected flow cannot be absorbed transversally (PROVED, elementary).** Let R act continuously by automorphisms on
   a locally compact totally disconnected group G (such as A_f, Ẑ or Z_p). Fix a compact open U. The tube lemma gives
   δ > 0 with φ_t(U) ⊂ U for |t| < δ, and the same for −t. So φ_t(U) = U and the modulus of φ_t is 1 for small t, hence
   for all t. A p-adic transversal can therefore absorb e^t only at discrete gluing times. That makes the flow a
   suspension with lengths in a discrete group. For all primes the gluing group is Q₊^× (or N(K^×)), which is dense in
   R*₊, and the action is not proper (C1-glob). Deninger's Remark 3 to Cor 5.5 (CITED-READ) says the same from the
   other side: an infinitely generated length group needs fixed points. **Conclusion:** over Q a leafwise e^t class with
   orbits of length log p for every p forces one of two things. Either the quotient is non-proper (Connes type), or the
   space is non-compact along the flow with a fixed locus at the archimedean place. C4 is the second case: A_Q/Q^× has
   the stratum x_∞ = 0 at one end of every R*₊ orbit (|λ| → 0) and escapes to infinity at the other.

4. **The archimedean term is an end term; there is no polarisation to locate (CITED, gate 3).** In C4 Connes's cutoff
   trace (Thm 4, finite S; checked by gate 3 to 2e−7) is Tr(P̂_Λ P_Λ U(h)) = 2 log Λ f(0) − W_∞(f). W_∞ splits into two
   parts:
   - the fixed-point weight (Deninger's W_x = |1 − e^{κt}|^{−1}, Connes's e^{u/2}/sinh u), whose Dirichlet energy E_∞ is
     ≥ 0. This is the cone-point / Δ_B contribution;
   - the finite part ψ(¼) − log π = −5.372 of the divergent end regularisation 2 log Λ. This carries all the archimedean
     negativity, hence the band |t| < 6.29 (G4).

   So the trace pairing is a bulk prime sum, plus a positive cone-point term, plus a negative end constant. A
   polarisation, if one existed, would be a bulk form with weight e^{−u} along a non-compact flow direction (SCALE-1's
   suspension form with ℓ → ∞). Its regularisation at the end would contribute this same negative constant
   (SPECULATIVE). In C1-loc, which is compact with no end, the polarisation is bulk tr(h ∪ *h̄) and positive. The negative
   band is the price of trading the p-adic absorption for an archimedean end. That is G4 in geometric form, and it
   matches e9's finding that the graph pairing is decided at the cone-point end. Nothing here changes a verdict.

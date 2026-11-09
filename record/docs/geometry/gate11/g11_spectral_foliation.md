# G11 (B). The spectral route: Deninger foliations with 2-dimensional leaves over A_Q/Q^×

2026-10-13. Session-23 gate-11 agent (B). AI work, not reviewed. conjecture1_proved = False. Nothing here is progress on RH.

**VERDICT: NO-GO for the form-level (conformal-metric) version of Deninger's positivity mechanism in any theory that covers
number fields other than Q. Each of the three constructions over A_Q/Q^× fails earlier, at a named hypothesis. One narrow
non-functorial route for Q alone survives. Its archimedean place cannot be a fixed point in a compact space, so the archimedean
place has to be an END, and that is where the band (G4) and the regularisation constant live.**

**Single most important new fact (PROVED, modulo Candel's uniformisation theorem and Deninger's own dictionary).** Take a compact
lamination by Riemann surfaces with a flow that is leafwise conformal with factor e^{αt}, α ≠ 0. A fixed point of the flow forces
the leaf through it to be biholomorphic to C, with the flow acting as z ↦ e^{(α/2 + iω)t} z (Schwarz-Pick). Then Candel's theorem
forces χ_Co(F, ν) ≥ 0 for some invariant transverse measure ν. Under Deninger's dictionary the transverse measure is unique,
infinite places are fixed points, α = 1, and χ_Co(F, μ) = −log|d_K|. Together these force |d_K| = 1, so K = Q by Minkowski. For
every other number field the dictionary is inconsistent. Any finite covering that realises some K ≠ Q over a Q-system inherits
the contradiction, because the leaf through the archimedean fixed point is invariant and never meets a ramified closed orbit.

Labels: PROVED (argument given here, or standard with citation), COMPUTED (script in `gate11/spectral/`), CITED-READ (read in the
PDF text, this session or gate 9), CITED-ABS (arXiv abstract checked), FROM MEMORY (not verified), CONJECTURED, SPECULATIVE.

---

## 1. Deninger's conditional theorem, stated precisely

**1.1 The mechanism (CITED-READ, math/0505354 §3 pp. 8-9; restated as an axiom list in 2204.02714 §2, 2.1-2.7).** Suppose a
cohomology H^0, H^1, H^2 carries an operator θ satisfying four conditions:
- (2.1) θ is a derivation for the cup product, which holds automatically when θ is induced by a flow;
- (2.2) H^0 = C with θ = 0;
- (2.4) tr: H^2 ≅ C(−1), i.e. θ = 1 on H^2;
- (2.7) there is a star ∗ on H^1 with ∗θ = θ∗ such that ⟨h, h'⟩ = tr(h ∪ ∗h') is positive definite.

Then ⟨h, h'⟩ = ⟨θh, h'⟩ + ⟨h, θh'⟩, so θ − ½ is skew. If moreover (2.3) the θ-eigenvalues on H^1 are the nontrivial zeros, with
multiplicity, then RH follows. On forms, the star condition (11) reads φ^t* ∘ ∗ = e^{t(d−i)} ∗ ∘ φ^t*: the flow changes the metric
by the conformal factor e^t. Deninger notes that (11) on forms "is a much stronger condition than for cohomology classes".

**1.2 The foliated theorem (CITED-READ, math/0505354 Thm 4.1 p. 19; 0709.2801 Thm 5).**

*Hypotheses:*
- X is a compact 3-manifold;
- F is a Riemannian foliation by surfaces (codimension one) with a dense leaf;
- φ^t is an F-compatible flow, conformal on TF: g(Tφ^t v, Tφ^t w) = e^{αt} g(v, w).

*Conclusions:*
- Θ = 0 on H̄^0, Θ = α on H̄^2, and Θ = α/2 + S on H̄^1 with S skew for tr(h ∪ ∗_F h');
- (Cor 5.5) if the flow is moreover everywhere transverse to F and non-degenerate, Θ has pure point spectrum on Ĥ^1 with
  Re ρ = α/2, and the Álvarez López-Kordyukov trace formula holds.

*Deninger's own limits on this theorem:*
- Remark 2: the hypotheses of Cor 5.5 force α = 0.
- Remark 3: the length group of the closed orbits is finitely generated; an infinitely generated one needs fixed points.
- Conjecture 5.1 (the trace formula) "is not known (except for dim X = 1) if φ has fixed points".
- p. 19: "I do not think that such a metric will exist for dynamical systems relevant to number fields. In order to verify
  equation (11) for them one will need the Kähler identities on cohomology."

**1.3 The dictionary that a system for ζ must meet (CITED-READ, math/0505354 §6, WH 7.5, Remark 7.6(4)(5)(7)).**
- *Space and flow.* X is a compact smooth solenoid with a codimension-one foliation by surfaces and a conformal flow with α = 1.
- *Finite places.* Each finite place p is a closed orbit γ_p of length log p with ε_γ(k) = +1. On TF the return map is
  Tφ^{k log p} = p^{k/2}·O_k with O_k ∈ SO(2).
- *Infinite places.* Each infinite place is a fixed point x with κ_x = −2 (real place) or −1 (complex place), and
  Tφ^t|TF = e^{t/2} O_t there.
- *Cohomology and Euler characteristic.* H̄^2 is one-dimensional, and the δ_0 coefficient is χ_Co(F, μ) = −log|d_K|.
- *Deninger's consequence (7.6(7)).* If d_K ≠ ±1, then χ_Co(F, ν) < 0 for every transverse measure ν, so by Candel every leaf
  has curvature −1. If d_K = ±1, some leaf is a plane, a cylinder or a torus.

**1.4 Which hypothesis fails for every known candidate.**

| candidate | leaves | α | fixed points / ∞ | what fails | source status |
|---|---|---|---|---|---|
| compact 3-manifolds (Cor 5.5) | surfaces | forced 0 | none | α = 1 impossible; length group finitely generated | CITED-READ |
| Deninger's CM elliptic solenoids (§7.7, Thm 7.8) | C | 1 | none | one prime only, gives ζ(E/F_p); Frobenius lifts "almost never" exist | CITED-READ, COMPUTED (gate 9 f1) |
| Filali-Lemma, 1608.08555 | C^g | 1 | none | same as above for ordinary abelian varieties over F_q | CITED-ABS |
| Leichtnam, math/0603576 | laminations with p-adic transversal | 1 | none | fixed-point free; assumes transversally locally constant harmonic forms | CITED-ABS (gate 9 read) |
| Kim-Morishita-Noda-Terashima, 1906.02424 (Münster J. Math. 14 (2021)); Kim 1912.02159; Álvarez López-Kim-Morishita 2410.20758 | Riemann surfaces on closed 3-manifolds | 0 (Riemannian/isometric) | infinite primes = compact preserved leaves L∞ | α = 1 impossible on a compact preserved leaf (§2.1(b)) | KMNT Def 1.5, Thm 2.2.2 CITED-READ; others CITED-ABS |
| Álvarez López-Kordyukov-Leichtnam, 2402.06671 | codimension 1 on closed manifolds | general | finitely many compact preserved leaves | same as above; plus renormalised (b-trace) cohomologies | CITED-ABS |
| Connes-Meyer A_Q/Q^× | 0-dimensional | n.a. | x_∞ = 0 stratum, an end | no leafwise star; H^1 is a cokernel, not leafwise cohomology | gate 9 C4 |
| Deninger, 1807.06400 (W_rat(X)(C)) | none (infinite-dimensional R-system) | n.a. | n.a. | outside the Theorem 4.1 setting | CITED-ABS |
| Morishita, 2508.15971 | FDS for abelian fields related to CC adelic spaces | n.a. | n.a. | a relation, not a positivity mechanism | CITED-ABS |
| any functorial real leafwise theory | any | any | any | Deninger 2204.02714 Thm 2.13: no real-coefficient theory with property 2.12 (quaternion fields with W(π) = −1); "the analogy is too simple; there has to be a twisted version" | CITED-READ (full text) |

## 2. New structural results: where a Deninger system for Q must put things

### 2.1 Fact A (PROVED): the archimedean leaf is C and the flow on it is a complex spiral

**(a) Statement.** Let x be a fixed point of a flow that is conformal on TF with factor e^{αt}, α ≠ 0, on a lamination by
surfaces with smooth leaves. Then the leaf F_x is biholomorphic to C, and φ^t|F_x(z) = e^{(α/2 + iω)t} z for some real ω.

**Proof.**
1. The leaf F_x is φ-invariant, because φ^t fixes x and maps leaves to leaves.
2. φ^t is conformal on TF and preserves orientation: det(Tφ^t|TF) = e^{αt} > 0 by continuity, as Deninger also notes in 7.6(4).
   So φ^t|F_x is a one-parameter group of automorphisms of the Riemann surface F_x fixing x. Its multiplier λ_t at x has
   |λ_t|² = e^{αt}. At a fixed point the multiplier is intrinsic, independent of the metric.
3. Run through the possible surfaces:
   - F_x hyperbolic: Schwarz-Pick gives |λ_t| ≤ 1, and applying it to φ^{−t} gives |λ_t| ≥ 1, so |λ_t| = 1. Contradiction.
   - F_x a torus: automorphisms fixing a point satisfy aΛ = Λ, so |a| = 1. Contradiction.
   - F_x = C^×: a one-parameter group z ↦ az fixes no point of C^× unless a = 1. Contradiction.
   - F_x compact (P^1, or any compact leaf): see (b).
   - F_x = C: the automorphisms fixing 0 are z ↦ az with a(t) = e^{ct} and Re c = α/2.

**(b) Compact preserved leaves (PROVED).** A compact φ-invariant leaf L with factor e^{αt} has area_g(φ^t L) = e^{αt}·area_g(L).
Since φ^t L = L, this forces α = 0. So the KMNT/ÁLKL model of infinite places as compact preserved leaves is incompatible with α = 1
on forms.

**(c) Consistency check.** For K = Q, Deninger's 7.6(7) predicts a parabolic leaf (plane, cylinder or torus). Fact A produces one:
the plane through x_∞.

### 2.2 Theorem N (PROVED modulo Candel; the arithmetic part rests on Deninger's dictionary)

**Statement.** Let (X, F, φ) be a compact Riemann-surface lamination with:
- a flow that is leafwise conformal with α ≠ 0 and has at least one fixed point;
- a unique invariant transverse measure μ up to scale;
- compact leaves of μ-measure zero.

Then χ_Co(F, μ) = 0.

**Proof.**
1. By Fact A some leaf is C, so not every leaf is hyperbolic.
2. Candel (Ann. Sci. ENS 26 (1993) 489-516, DOI 10.24033/asens.1678, Crossref-verified; this is the direction Deninger uses in
   7.6(7)) says: if χ(F, ν) < 0 for every invariant ν, then every leaf is hyperbolic in the given conformal class. Its
   contrapositive gives some ν with χ(F, ν) ≥ 0.
3. By uniqueness ν ∝ μ, so χ(F, μ) ≥ 0. Connes's Fact 6.1 (CITED-READ, as quoted by Deninger) gives χ ≤ 0.

**Arithmetic consequence.** Deninger's dictionary supplies each hypothesis:
- infinite places give fixed points, and every K has r₁ + r₂ ≥ 1 of them;
- α = 1;
- H̄^2 is one-dimensional, which by Deninger's own 7.6(7) argument makes the transverse measure unique;
- χ_Co(F, μ) = −log|d_K|.

The dictionary then forces |d_K| = 1, so K = Q by Minkowski. **For every number field K ≠ Q the conformal-on-forms dictionary
with fixed points is inconsistent.** As far as the sources read here show (math/0505354, 0709.2801, 2204.02714, KMNT), this
clash is not noted in the literature. Deninger derives "all leaves hyperbolic" in 7.6(7) and "Tφ^t|TF = e^{t/2}O_t at fixed
points" in 7.6(4)-(5) without remarking that the two are incompatible. A wider literature search was not done.

**Corollary for Q (PROVED, same caveats).** Suppose a Q-system admits a finite, flow-equivariant, leafwise-holomorphic covering
X_K → X_Q that realises some K ≠ Q, possibly branched along closed orbits. Deninger's programme needs this functoriality, for
example in 2204.02714 (2.10). Then:
- The pulled-back metric is conformal with α = 1, and the fibre over x_∞ consists of fixed points.
- The invariant leaf F_{x_∞} meets no closed transverse orbit. If y ∈ F_{x_∞} ∩ γ, then the whole of γ = φ^R(y) lies in
  F_{x_∞}, contradicting transversality.
- So the leaves over F_{x_∞} are unbranched covers of C, except possibly at the fixed point itself (a real place becoming
  complex), and are therefore C again. Theorem N applied to X_K then gives a contradiction.

Ramification along the knots γ_p can make generic leaves hyperbolic. That is consistent with Riemann-Hurwitz and with the
conductor-discriminant formula (SPECULATIVE identification). It can never reach the archimedean leaf.

**The way out (PROVED as a dichotomy, using gate 9's addendum).** Drop one of: compactness, pointwise fixed points for infinite
places, or conformality on forms. Gate 9 already showed that over Q a connected flow with orbits of every length log p forces
either a non-proper quotient or non-compactness with an archimedean end. Theorem N removes the compact-with-fixed-point option for
every K ≠ Q. **So in any form-level version the archimedean place must be an end, as in A_Q/Q^×.** On such a space the
Álvarez López-Kordyukov Hodge theorem and Theorem 4.1 are not available (both need compactness), and the regularisation constant
at the end (ψ(¼) − log π = −5.372, gate 9 addendum) enters. The other exit is Deninger's own: the star commutes with θ only on
cohomology (Kähler identities), not on forms.

### 2.3 Fact B (PROVED; COMPUTED check): the transversal of a Deninger system for Q is the additive adeles

**Transverse measure at the archimedean place.** The holonomy-invariant transverse measure ν satisfies (φ^t)_*ν = e^{αt}ν, since
Θ = α on H̄^2 = R·[vol_F] and tr is ν-integration. At a real fixed point the normal coordinate y has φ^t(y) = e^{−2t}y. Writing
ν = |y|^a dy gives e^{2t(1+a)} = e^t, so a = −½ and ν = |y|^{−1/2}dy = 2dx with y = x². This is Lebesgue measure on an additive
coordinate x on which the flow acts by x ↦ e^{−t}x. At a complex place (κ = −1), a = 0 and ν is the push-forward of d²z under
y = |z|². (COMPUTED, `s1_out.txt` C1(c).)

**The finite places.** The return map multiplies the Z_p-transversal by p and Haar measure by 1/p (gate 9 addendum (2)).

**Conclusion.** At every place the transversal is the additive group K_v with its Haar measure, and the flow acts through the idele
norm. The leaf scaling and the transverse scaling multiply to 1, which is the product formula. **Hence A_Q/Q^× (Connes-Meyer) is
the leaf space, i.e. the transversal, of a Deninger system for Q, not the system itself. The scaling flow is transverse to the
leaves, and the two leaf dimensions are entirely absent from A_Q/Q^×.**

**Sign folding (COMPUTED, 1.4e-14).** 1/|1−e^{−t}| + 1/|1+e^{−t}| = 2/(1−e^{−2t}), which is Deninger's κ = −2 term. The odd
combination gives 2e^{−t}/(1−e^{−2t}), the Γ_R(s+1) term. On a regular fixed point with a contractible neighbourhood every flat
line bundle is trivial near x, so the twisted fixed-point term would be W_x again. **Odd Dirichlet characters therefore force a
Z/2-orbifold point at x_∞** (x ↦ −x, the torsion ±1 of Q^×), with two sectors as in Connes's u ∈ R^× (PROVED, elementary).

### 2.4 Phase invisibility (PROVED; COMPUTED): the Lefschetz side never sees the return-map rotations

**At closed orbits.** For the return map p^{k/2}O on TF,
ε_γ(k) = sgn det(1 − p^{k/2}O^k) = sgn(1 − 2p^{k/2}cos kθ + p^k) = +1 for every θ.

**At the fixed point.** W_x = det(1 − Tφ^t|TF)/|det(1 − Tφ^{|t|}|TX)| does not depend on the spiral speed ω. The script checks
this to 8.1e-16 for ω ∈ {0, 0.7, 3.1}.

**Θ itself.** Changing the flow by a leafwise rotation flow leaves Θ unchanged, since a leafwise homotopy acts trivially on H̄_F.

**Correction to gate 9 (foliated memo, "tension" paragraph).** The G5 twist Λ(p^k) ↦ e^{ikθ_p}Λ(p^k) is **not** O_p ↦ e^{iθ_p}O_p.
The rotations O_p carry no information in Deninger's trace formula for ζ. The twist is a flat U(1) line bundle with holonomy e^{iθ_p}
along γ_p (as in Leichtnam 1307.3851, CITED-ABS). This agrees with §16 and TWOLEG: phases belong to the derivation (T2), not to the
sign.

### 2.5 Flat-twist realisability (PROVED conditionally, COMPUTED)

**Theorem 4.1 with a flat unitary coefficient bundle L_θ.** The star and the Hermitian metric commute with a unitary flat twist.
With nontrivial holonomy, H̄^0 = H̄^2 = 0. The derivation argument still runs through H̄^2 of the untwisted space via h ∪ h̄'. So the
form that would be positive is **arch − P_θ, with no pole terms.**

**Computed values** (Gaussian basis as in gate 10, M = 12, prime powers ≤ 22, `s1_out.txt` C2):

| case | λ_min |
|---|---|
| θ = 0 with poles | +2.3e-11 |
| θ = 0 without poles | −2.41 |
| random flat twists, Γ_R fixed, no poles (400 samples) | negative in 400/400 (min −2.36, median −1.52, max −0.93) |
| χ₄ (odd), own Γ_R(s+1) and log 4 | +2.9e-7 |
| (·/5), own Γ_R(s) and log 5 | +2.7e-7 |
| quartic character mod 5 (odd, complex), own data | +4.2e-7 |
| same three characters with ζ's Γ_R and no poles | −1.16, −0.78, −1.25 |

**Consequence (PROVED, given Theorem 4.1's hypotheses for X and the twisted trace formula).** A Deninger system for ζ cannot
carry flat line bundles with generic holonomies around the γ_p and trivial holonomy near x_∞. G5 becomes a TOPOLOGICAL condition on
X: the holonomy characters of H_1(X) evaluated on the classes [γ_p] must be Hecke characters. That is class field theory, the KMNT
and Morishita "geometric view of class field theory". Odd characters need the orbifold point of §2.3. The conductor log q must come
from ramification along the knots γ_p, p | q, because a flat unitary twist does not change χ_Co (CONJECTURED: a tamely ramified
knot contributes −l(γ_p)·δ_0, the foliated Riemann-Hurwitz).

**G3 (PROVED).** The prime side of any Deninger trace formula is supported on closed-orbit lengths {k log p} with coefficients
l(γ)·(holonomy)^k. Davenport-Heilbronn's −F'/F has composite support (e9's composite-ratio blocks), so DH is excluded
automatically.

## 3. The three constructions over A_Q/Q^×

By Fact B the correct shape is X = (A_Q × leaf)/Q^×: A_Q/Q^× is the transversal and the leaf is new. All three constructions are
tested in that light.

### (i) Product of the scaling flow with an archimedean factor (circle, compact surface, upper half-plane / K-types)

- **(i-0) Circle factor.** A_Q/Q^× × S¹ has real dimension 2. Its leaves are 1-dimensional (the circle), so there is no middle
  degree. FAILS (PROVED, dimension count).

- **(i-a) A compact Riemann surface Y of genus g**, with X = T × Y, T = C_Q or A_Q/Q^×, leaves {x} × Y. To make the flow conformal
  with α = 1 the leaf metric must be weighted by the idele norm, g_x = |x|·g_Y, as in gate-9 C1-glob.
  - Künneth (math/0505354 (17), CITED-READ for compact foliations; assumed for this lamination) gives
    H̄^1 = Fun(T) ⊗̂ H^1(Y) and H̄^2 = Fun(T) ⊗̂ H^2(Y). PROVED.
  - The leaves are compact and not dense, so H̄^0 and H̄^2 are infinite-dimensional, violating 2.2 and 2.4. The derivation
    argument of Theorem 4.1 is therefore unavailable.
  - The spectrum of the scaling on Fun(T) is the whole line (unitary L²) or all of C (smooth), not the zeros. The zeros appear only
    if Connes's cokernel V = coker(E) is inserted by hand in place of Fun(T). That is not leafwise cohomology, so it fails G1.
  - Even then H̄^1 = V ⊗ H^1(Y): every zero has multiplicity 2g, so this realises ζ^{2g}. The star acts only on the H^1(Y)
    factor, and positivity on V is the CCM trace-pairing positivity, which is equivalent to RH (math/0703392).
  - **Restatement** (the gate-10 lesson). FAILS 2.2-2.4 and G1.

- **(i-b) The upper half-plane H**, the K-type / metaplectic direction. The middle-degree L²-cohomology of H is the Bergman
  space A²(H) ⊕ its conjugate, infinite-dimensional and conformally invariant.
  - Any flow acting on H by dilation is unitary there with absolutely continuous spectrum iR (Mellin on R₊). So H̄^1 has spectrum
    (spec T) + iR: the zeros are smeared into vertical lines. FAILS P3 (PROVED).
  - The leaves are hyperbolic, so by Fact A they carry no fixed point. The archimedean place disappears and G4 cannot even be
    posed. Quotienting by Γ returns either to (i-a) or to gate-9 C3: Maass spectrum, with ζ only in the Eisenstein constant term
    at d = 1.
  - The K-type rotation (SO(2), the metaplectic K-types of `axiom_metaplectic`) is exactly the spiral speed ω at x_∞ of Fact A.
    It is invisible to Θ (leafwise homotopy) and to W_x (COMPUTED, 8e-16).

### (ii) C_Q × C_Q, or a Weil-group-type two-leg leaf

- **(ii-a) Leaves as orbits of an abelian group** containing or commuting with the flow: (R*₊)² ⊂ C_Q × C_Q, or the unit tori of
  C_K^0 for K of degree ≥ 3, which are tori of dimension [K:Q] − 1 with the scaling central.
  - The flow acts on leaves by translations: isometries, multiplier 1, so α = 0 (PROVED). This is the toric failure of gate-9
    C0/A4.
  - Planar leaves (R*₊)² × {pt} also have H̄^1 = 0.
  - Dimension count: C_Q has real dimension 1 and C_Q × C_Q has 2, but Deninger needs 3 = 2·dim Spec Z + 1. A_K/K^× has real
    dimension [K:Q], so the adelic dimension matches only for cubic K (PROVED, elementary).

- **(ii-b) The non-abelian repair.** For α ≠ 0 the leaf group must be normalised but not centralised by the flow with
  |det| = e^t. The leaf is then an additive C on which the flow acts by similarities z ↦ e^{(1/2+iω)t}z: the affine group
  C ⋊ C^×. That is the ring structure (gate 9 §6), and by Fact A it is forced at x_∞.

- **(ii-c) The elliptic two-leg leaf.** Leaves are C with a translation lattice Λ, the C1-type structure, which is the case where
  the star sees H̄^1 (§3(iii) T3).
  - The flow multiplies Λ by e^{(1/2+iω)t}, so a closed orbit of length log p is a lattice with a CM endomorphism of norm p.
    These are counted by Σ_{t² < 4p} H(4p − t²) (Deuring, FROM MEMORY).
  - **COMPUTED (`s2_out.txt` H1): the count is exactly 2p for every p < 60** (Kronecker-Hurwitz). ζ needs 1.
  - The construction realises the moduli of elliptic curves / Eichler-Selberg (GL₂ weight 2), Deninger's "Weil numbers of
    weight 1 … some elliptic curve over o_K/p" (7.6(5)), not ζ. Keeping one lattice per prime gives a CM L-function of degree 2.
    FAILS: wrong zeta, the same verdict as gate-9 automorphic.

### (iii) The complexified flow λ ↦ λ^s using the Γ_R fibre

**This is forced, not optional.** At x_∞ the flow is z ↦ e^{(1/2+iω)t}z (Fact A). The Γ_R poles 0, −2, −4, … come from the
normal direction only; this is Deninger's Prop 3.1, R_∞ = R[e^{−2y}] (CITED-READ). The leaf directions cancel in
det(1 − Tφ|TF)/|det(1 − Tφ|TX)|, and ω drops out (COMPUTED). What H̄^1 is depends on the global leaf structure:

- **T1: contractible leaves without a global affine structure** (the fibres of X = (A_Q × C)/Q^× with Q^× acting by rotations u).
  - Closed orbits lie in the zero section, which is A_Q/Q^× itself (Connes's strata). Their return maps are √p·u(p)^{−1}e^{iω log p},
    which are Deninger's √p·O_p.
  - The fixed locus is the whole stratum {x_∞ = 0, z = 0}.
  - Leafwise forms resolve the functions along the contractible fibres. So H̄^• is the cohomology of the holonomy groupoid,
    i.e. group cohomology of Q^× in functions on A_Q. Q^× has infinite cohomological dimension, so classes appear in degrees ≥ 3
    although the leaves are 2-dimensional (PROVED for the group; CONJECTURED that the functions do not kill the higher groups).
  - The H^1 classes are not represented by leafwise harmonic 1-forms, so **the star has nothing to act on.** Meyer's spectral
    realisation (Duke 127 (2005) 519-595, CITED-ABS) lives in coinvariants H_0(Q^×, ·). FAILS 2.7.

- **T2: a global flow-equivariant affine form dz with constant multiplier** (φ^t*dz = e^{(1/2+iω)t}dz).
  - Then H̄^1 ⊃ dz ⊗ V ⊕ dz̄ ⊗ V, with V = transversal functions, a real space. Θ = ½ ± iω + Θ_T on the two parts, and Theorem 4.1
    is equivalent to Θ_T being skew on L²(transversal). **The leaf supplies exactly the ½. The ordinates must be the spectrum of a
    unitary transversal flow on the additive-adelic leaf space.** This is Connes's L² framework, where the Hilbert-space spectrum
    sees only critical zeros, so equality with all zeros is equivalent to RH (Connes 1999, FROM MEMORY). Restatement.
  - **A doubling obstruction (PROVED).** With real V and constant ω, the multiset of ordinates is (S + ω) ⊎ (S − ω) with S = −S.
    - ω = 0 makes every zero even-multiplicity. But ρ₁ is simple: |ζ'(½ + 14.1347i)| = 0.7932 (COMPUTED).
    - ω ≠ 0 needs a perfect matching of {±γ_n} into pairs at the fixed distance 2|ω|. **COMPUTED (`s2_out.txt` D1): over all
      281 candidate distances, i.e. every |γ₁ ∓ γ_m| with at least 100 testable ordinates among the first 300 zeros, the best
      partner fraction is 0.0172.** A matching needs 1.0.
    - So **the leaf rotations of an affine-leaf system for ζ cannot lie on a Kronecker line θ_p = ω log p.** The phase cocycle
      ω(x) must vary over the transversal. This is the Lemma-C correction (independent ω_p per prime) appearing as a necessity,
      and it is Deninger's 2204.02714 "twisted leafwise cohomology without real structure" seen from the leaf side.

- **T3: affine leaves with a translation lattice preserved by the return maps.** This is (ii-c): wrong zeta.

T1-T3 are exhaustive only for the leaf structures considered here (CONJECTURED in general).

### Guards for each construction

| construction | Thm 4.1 hyp. that fails | spectrum of Θ on H̄^1 | G1 derived? | G2 | G3 | G4 band | G5 twist | verdict |
|---|---|---|---|---|---|---|---|---|
| (i-0) × S¹ | leaves 1-dim | none | n.a. | n.a. | n.a. | n.a. | n.a. | FAILS (dimension) |
| (i-a) × compact Y | H̄^0, H̄^2 infinite; no dense leaf | Fun(T) ⊗ H^1(Y), continuous; with V inserted ζ^{2g} | no (V by hand) | n.a. | pass only via V | none | star on wrong factor | RESTATEMENT |
| (i-b) × H (K-types) | no fixed point (hyperbolic leaves) | smeared, spec T + iR | no | n.a. | n.a. | cannot be posed | K-type ω invisible | FAILS P3 |
| (ii-a) abelian / C_Q² / unit tori | α = 0 | toric, multiplier 1 | n.a. | n.a. | n.a. | n.a. | n.a. | FAILS α |
| (ii-c) elliptic two-leg | none for its own zeta | Weil numbers, weight 1 | yes (Eichler-Selberg) | pass | n.a. | GL₂'s own | phases fixed by CM integrality | WRONG ZETA (2p orbits per p) |
| (iii)-T1 contractible leaves | 2.7: no star on group-cohomology classes | Meyer, in degree 0 | yes | Meyer's form yes, sign no | pass | end term, no mechanism | via flat bundles (§2.5) | FAILS 2.7 |
| (iii)-T2 affine, constant ω | none formally | ½ ± iω + iS | yes if V = Connes's L² | positions via V | pass | W_∞ δ_0 part undetermined | Kronecker-line ω EXCLUDED | RESTATEMENT + DOUBLING |

## 4. The sharpest obstruction, and what would remain

**Trilemma (PROVED parts as labelled above).** Let a Deninger-type system for ζ have 2-dimensional leaves and Theorem 4.1's
form-level star. Then one of the following holds:
1. **Compact with archimedean fixed points.** By Theorem N it can exist only for K = Q and admits no covering realising any
   K ≠ Q. Its archimedean leaf is C with a spiral, and its transversal is the additive adeles (Fact B).
2. **An archimedean end.** A_Q/Q^× is of this type. Theorem 4.1 and the Hodge theorem then need non-compact replacements, and the
   end-regularisation constant enters.
3. **The star is only cohomological** (Kähler identities). This is Deninger's own expectation, and no construction exists.

Within option 1, the leaf structure must also avoid three traps:
- T1: the star is idle;
- T2 with constant ω: doubling, i.e. the Kronecker-line exclusion;
- T3: the 2p count of GL₂.

The phases must vary transversally, and the twists must be class-field-theoretic (§2.5).

**What exactly remains to be proved for the one surviving shape (Q only, non-functorial, compact, form-level), all OPEN:**
1. A compact lamination X with a codimension-one surface foliation F, χ_Co = 0, and a dense leaf. The leaf space is A_Q/Q^× with
   additive Haar transverse measure (Fact B), and the archimedean leaf is a C (or C/±1) through a Z/2-orbifold fixed point with
   the flow e^{(1/2+iω)t}.
2. Exactly one closed orbit of length log p for each p, with ε = +1. This is automatic once the orbit exists (§2.4).
3. A global affine leaf structure dz whose phase cocycle ω(x) is not cohomologous to a constant. Otherwise either the doubling
   or the matching obstruction applies.
4. H_1(X) → Ẑ^× × R sending γ_p to Frob_p, so that the flat twists are exactly Hecke characters (G5), with odd characters
   through the orbifold point and conductors through ramified knots.
5. Deninger's trace formula with a fixed point, which is open even for manifolds (Conj 5.1). Its fixed-point term must extend
   W_{x_∞} across t = 0 with the right δ_0 coefficient. Since χ_Co(Q) = 0, **the whole archimedean finite part (G4, the band
   |t| < 6.29) must come from that extension.** The local data on R^* do not determine it: W_x on R^* is κ-determined and
   ω-independent (COMPUTED). G4 is therefore OPEN, located precisely at the δ_0-extension of the fixed-point distribution.
6. Then Theorem 4.1 (whose proof does not need transversality or the absence of fixed points, CITED-READ) gives Θ = ½ + S on
   H̄^1. Items 1-5 are each at least as hard as constructing Hilbert-Pólya's operator: by T2, item 3 plus Theorem 4.1 is a unitary
   transversal operator with the ordinates as spectrum.

**Assessment.** The review's correction holds: the weight lemma does not exclude a spectral realisation, and the Theorem-4.1 route
is not ruled out for Q alone. It is, however, sharply cornered:
- The form-level version is inconsistent for every K ≠ Q (Theorem N).
- For Q it forces the leaf space to be the additive adele class space and the archimedean place to be a C-leaf with an invisible
  spiral.
- Its one non-restatement exit (T2 with varying ω) needs a transversal unitary flow whose spectrum is the ordinates, which is the
  Hilbert-Pólya problem itself.

The new content is Theorem N, Fact B, the phase-invisibility correction to gate 9, the flat-twist (G5 equivalent to CFT)
reformulation, and the doubling/Kronecker exclusion. None of it is progress on RH. conjecture1_proved = False.

## 5. Citations (verification status)

**Deninger** (arXiv listings checked):
- math/0505354 and 0709.2801 (CITED-READ, PDF text in `gate9/foliated/`).
- 2204.02714, "There is no 'Weil-'cohomology theory with real coefficients for arithmetic curves" (CITED-READ, full text this
  session; v2 2023).
- 1807.06400, 1001.1621, math/0204110, math/0204111 with Singhof (CITED-ABS).

**Kim and collaborators:**
- Kim-Morishita-Noda-Terashima 1906.02424, journal reference Münster J. Math. 14(2) (2021) (CITED-READ: Def 1.5, Lemma 1.10,
  Thm 2.2.2, Cor 2.2.4). This is the "Kim" of the brief: Junhyeong Kim.
- Kim 1912.02159; Álvarez López-Kim-Morishita 2410.20758 (CITED-ABS).

**Leichtnam:** math/0603576 (sole author), 1307.3851 (CITED-ABS). **Álvarez López-Kordyukov-Leichtnam:** 2402.06671, 1906.06753
(CITED-ABS). **Filali-Lemma:** 1608.08555 (CITED-ABS). **Morishita:** 2508.15971 (CITED-ABS). **Morin:** 1006.0527 (CITED-ABS).

**Meyer:** math/0311468, journal reference Duke Math. J. 127 (2005) 519-595, and math/0412277 (CITED-ABS). **Connes-Consani-
Marcolli:** math/0703392 (CITED-ABS).

**Candel**, "Uniformization of surface laminations", Ann. Sci. ENS 26 (1993) 489-516, DOI 10.24033/asens.1678 (Crossref-verified;
the statement is used as Deninger quotes it in 7.6(7); that the hyperbolic metric lies in the given conformal class is FROM
MEMORY).

**FROM MEMORY:**
- Connes's 1999 theorem that the L²_δ spectral realisation sees only critical zeros (Selecta Math. 5 (1999));
- Deuring's count of F_p-isomorphism classes with trace t as H(4p − t²);
- the Kronecker-Hurwitz relation (here only COMPUTED for p < 60);
- Conrey's "more than 2/5 simple zeros on the line" (not needed: one simple zero suffices, COMPUTED);
- Livšic-type cohomology of cocycles with equal periodic data (used only in a remark).

## 6. Reproduce

In `gate11/spectral/`, BLAS pinned inside the scripts:
- `[local engine dir]/venv/bin/python s1_checks.py` (about 11 s) writes `s1_out.txt`: local fixed-point model, sign folding,
  transverse-measure exponent, flat-twist λ_min.
- `[local engine dir]/venv/bin/python s2_doubling_hurwitz.py` (about 25 s) writes `s2_out.txt`: doubling/matching test on the first
  300 zeros, Hurwitz class-number sums for p < 60.

No Lean, no repository edits, nothing written outside `gate11/`.

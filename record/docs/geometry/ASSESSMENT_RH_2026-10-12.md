# Assessment: the state of the Arda RH effort, and the mathematics it is missing

Version 1, 2026-10-12. Author: Claude (session 23), at the owner's request, for coordination across the parallel sessions
(Riemann, [owner]-e9). `conjecture1_proved = False`. All sections are now complete (2026-10-12); the PENDING markers were filled in as the running experiments
and surveys report.

Supporting documents:
* critical view: `followups/rh_critical_view_2026-10-12.md`
* why the gamma factor and the Euler product fit: `followups/gamma_euler_tuning_2026-10-12.md`
* gate-0 measurements: `gate0/` (weil_ladder, dh_diagnostic, leeyang_approximants, flow_weil, connes_consani_map)
* strip report: `reports/Narrowing the zeta zero free strip.md`

## 1. What is proved (kernel-checked, merged on main)

| result | content | nature |
|---|---|---|
| 0 ≤ Λ ≤ 0.2811857 | de Bruijn-Newman, both bounds. The upper bound is on main since #698 (nodes RH_zeta_zero_free_liu, RH_dbn_real_zeros_of_liu_unconditional, RH_dbn_real_zeros_ge_2811857; human operator read-back, Comparator run 38179118143, nanoda); only the public release/Zenodo version is pending | converter applied to Liu's refinement of OpenAI's half-plane, itself the proved-input limit of that method; weaker than the numerical 0.22 and 0.2; Λ ≥ 0 is Dobner's proof |
| Newman for the extended Selberg class | selberg_newman, selberg_newman_sharp, dbn_newman_of_sharp (#682; operator read-back, judged) | formalisation of Dobner's theorem |
| Weil positivity, 2L ≤ log 2 and 2L ≤ 1 | full test class, one prime inside at 2L ≤ 1 | certificates (KWin, KWin2) |
| Connes-Consani Thm 1, Thm 4.7, Cor 2.3 | archimedean positivity, Sonin route | formalisation of known mathematics, made rigorous where the paper is formal |
| certified prolates, K_I spectrum, χ | numerical inputs of the Sonin route | certificates |

Every item is a finite-window statement, a converter applied to someone else's half-plane, or a formalisation. None of it
touches the part of RH that is hard. This is stated plainly so that planning, not only disclaimers, reflects it.

## 2. What the project has measured about the obstruction

1. **Finite rungs are verification in disguise.** λ_min(L) of the restricted Weil form is the zero sum itself (first 300 zeros
   give 88-98%), decays like exp(−(60..80)L²), and has no step when a prime enters. Davenport-Heilbronn passes every rung up
   to L ≈ 1.86 (CORRECTED by gate 3: DH first fails at L ≈ 1.713, inside the near-kernel; see section 8). A rung at half-width L ≈ RH verified to height ~e^{2L}. Any ladder, certified or conceptual (including
   HODGE-1), is verification infrastructure, not a route.
2. **Positivity is a global consistency.** Deleting one composite coefficient or perturbing Λ(2) by 1% breaks positivity at
   L ≈ 0.45-0.95. No local "Euler-product step" exists to isolate.
3. **Every analytic route has a floor above the line.** OpenAI's 7/8 is a two-sided vertex (Liu's 0.874957 is its exact
   optimum); zero density cannot give a half-plane; Pólya-type approximants are blind to the Euler product; flow averaging
   reduces to Λ ≤ ε.
4. **The truth is barely true.** Λ ≥ 0 (proved) and the exp(−cL²) floor express one fact: ζ sits asymptotically on the
   boundary of the positive cone. A proof must be exact.

5. **Where the prime actually lives in the window** (HODGE-1, `hodge1/gates/gate0.md`, `C/verdicts.md`). Everything
   prime-specific sits in two places: (a) the even pole Schur scalar, which fake primes q = 1.9, 2.1, 2.5 and a 5% change of
   the weight break, with margin ~exp(−57L²) (1.2e-3 down to 4.3e-8), carried by γ₂..γ₅ and the tail because the minimiser
   nearly vanishes at γ₁ = 14.13; (b) on the one-condition class, cross-sector directions where the p = 2 term actively
   supplies positivity after the archimedean part goes indefinite (L > 0.3716; true margin 0.0024 at L = 0.45). Proved:
   ‖P_S θ(2) P_S‖ = 1, so pure Sonin structure gains nothing at two scales. CCM's semilocal Sonin spaces are isomorphic
   but not isometric (no positivity), and no published conceptual Weil positivity exists past 2L = log 2.

## 3. Why the factors fit, and what is missing

Each Euler factor (1 − p^{−s})^{−1} and the gamma factor π^{−s/2}Γ(s/2) is the Mellin transform of the self-dual local
function of its place (1_{Z_p}, resp. e^{−πx²}) for one additive character trivial on Q; the functional equation is adelic
Poisson summation (Tate 1950); the places are glued by the product formula; Hamburger's theorem shows the rigidity. Weil's
explicit formula is the same sum over places, and RH is positivity of that sum.

Over a function field the identical structure is an intersection identity on C × C, and positivity is the Hodge index
theorem. **The precise gap:** a geometry in which Spec Z-bar × Spec Z-bar exists (archimedean place included), the explicit
formula is its Lefschetz trace formula, and the intersection pairing has a Hodge-index sign. Arakelov theory has a Hodge
index for arithmetic surfaces over Spec Z (Faltings, Hriljac), but not for the absolute self-product, which no current
theory constructs.

## 4. Where such a geometry might come from (three surveys and three gate-2 questions: DONE)

Preliminary map, to be replaced by the survey results:

| family | what it offers | what is missing |
|---|---|---|
| F_1 / absolute geometry (Connes-Consani arithmetic and scaling sites, Riemann-Roch for Spec Z, Haran, Durov, Lorscheid, Borger) | a Spec Z over an absolute base; a scaling flow whose trace formula is the explicit formula; Riemann-Roch on Spec Z-bar | the self-product with an intersection pairing and a proved sign |
| Arakelov and positivity (Faltings-Hriljac, Gillet-Soulé, Yuan-Zhang adelic, Bost theta invariants, Kudla/Gross-Zagier) | proved Hodge index with archimedean Green's functions; heights ≥ 0 | a surface whose pairing is Weil's functional |
| perfectoid, condensed, twistor (Fargues-Fontaine, Fargues-Scholze, Scholze's twistor P^1 for real Langlands, Clausen-Scholze analytic stacks, prismatic/THH) | honest absolute products locally at p (Spd Z_p ×_{F_p} Spd Z_p) and a geometric archimedean object | a global object gluing all places, and any positivity |
| Deninger's dynamical systems | foliated spaces whose Lefschetz formula is the explicit formula; a conjectural Laplacian | existence of the space |

Notes: `research_notes/Candidate geometries for Spec Z squared/` (f1_absolute_geometry.md,
arakelov_positivity.md, perfectoid_condensed_twistor.md).

**Arakelov survey (done, 2026-10-12):**
1. Faltings-Hriljac arithmetic Hodge index (extended by Moriwaki, Yuan-Zhang arXiv:1304.3538) is the closest structure: a
   real Hodge index whose archimedean term is a Green function. But the surface is X over Spec Z, never Spec Z × Spec Z;
   its sign is imported from Néron-Tate positivity on the generic fibre, a curve over a field; its archimedean kernel lives
   on X(C), not the Γ'/Γ kernel on R*_+. Zeta values appear only as single self-intersections (Kühn: ω̄² on X(1) via
   ζ'(−1)/ζ(−1)).
2. Gross-Zagier + Néron-Tate positivity (+ Waldspurger / Kohnen-Zagier) is the ONLY case found where Arakelov positivity
   gives an unconditional statement about zeros: L'(E/K,1) ≥ 0, and L'(E,1) ≥ 0 when the sign is −1, i.e. an even number of
   real zeros right of the centre. Consistent with GRH; no zero-free region. Weil positivity would need a FAMILY of cycles
   D_f, linear in f, with self-pairing W(f ∗ f̃); Kudla / arithmetic Siegel-Weil (Li-Zhang arXiv:1908.01701, 2106.15038)
   give families, but their L-side is Eisenstein log-derivatives at special points, not sums over zeros.
3. Connes-Consani Thm 1 (verified in the PDF) is the proved structural archimedean positivity, exactly the project's
   prime-free window; not intersection-theoretic; the semilocal extension with primes is open.
4. Bost's theta invariants (arXiv:1512.08946), van der Geer-Schoof, Connes-Consani Riemann-Roch (arXiv:2205.01391) give Spec
   Z-bar an exact curve-level Riemann-Roch through the same Poisson summation as ξ's functional equation; no product or
   pairing; the only product-level positivity is the Bost-Chen tensor-slope bound (arXiv:1203.0216).
5. Deninger (arXiv:1807.06400 v4, 2024) builds R-dynamical systems for arithmetic schemes; no cohomology with a trace
   formula yet; nothing proved about positivity.

**F_1 / absolute geometry survey (done, 2026-10-12; 2026 citations being re-verified):** no F_1 programme has a self-product
of Spec Z with an intersection pairing carrying a proved, or even precisely conjectured, sign.
1. Connes-Consani come closest: the square of the arithmetic site exists as a topos (N̂^{×2}, Newton-polygon semiring;
   arXiv:1405.4527, 1502.05580); Frobenius correspondences Ψ(λ), λ ∈ R*_+, with a proved composition law; a trace formula
   reproducing every local term of Weil's formula including the archimedean one (Connes math/9811068, Meyer math/0311468).
   Connes names the missing piece himself (arXiv:1509.05576 §4.3.2): an intersection theory and a Riemann-Roch theorem on the
   square of the arithmetic site, with (1/2) D(f)·D(f) = s(f,f) expected, and says a Riemann-Roch INEQUALITY would suffice.
2. Haran's F-rings: the arithmetic surface is proved not to collapse to its diagonal; no divisors, cohomology, trace formula
   or sign. 3. Borger: the product is forced to be the big Witt space W*(Spec Z), infinite-dimensional, no archimedean
   place. 4. Scholze (1606.01796): Z[[q−1]] as completion of the product along the diagonal is called speculative; locally
   Spd Q_p × Spd Q_p is proved to exist; no global object. 5. Durov: Z ⊗_{F_1} Z = Z, the square collapses.
   6. Lorscheid: no paper on the product. 7. Deitmar, Soulé, Toën-Vaquié: Spec Z is not an object there.
3. Newest (2024-2026): Riemann-Roch proved only at curve level (2205.01391, 2306.00456); "On the Jacobian of Spec Z"
   (2602.15941) proves Weil's formula as a Lefschetz trace for idele-class translation on a Jacobian-type monoid, with local
   terms at p and at ∞, and the authors call it "a decisive departure" from the C × C route; 2606.06604 (a real
   Fargues-Fontaine analogue) and 2609.00299 (an absolute twistor line) build the archimedean side, with no square, pairing
   or positivity; Zeta Spectral Triples (2511.22755): proving its observed convergence would prove RH.

**Consequence for H1.** The archimedean row now has two concrete candidates from 2026 (real Fargues-Fontaine analogue,
absolute twistor line) and the trace-formula row has a proved Jacobian-level Lefschetz formula. The missing piece is named
by Connes: intersection theory plus Riemann-Roch (an inequality suffices) on the square of the arithmetic site.

**Perfectoid / condensed / twistor survey (done, 2026-10-12):** absolute products exist only LOCALLY at (p, p) or in a
degenerate form over the sphere spectrum; a sign exists only at ∞; no theory has both on one object.
1. Spd Q_p × Spd Q_p over Spd F_p: PROVED (Scholze-Weinstein Berkeley lectures, local Drinfeld lemma
   π_1 = G_{Q_p} × G_{Q_p}); "completion of Spec Z × Spec Z at (p, p)" is programmatic framing; the (p, ℓ) and (p, ∞)
   pieces do not exist; Lefschetz-Verdier trace (Hansen-Kaletha-Weinstein arXiv:1709.06651) but no intersection sign.
2. HZ ⊗_S HZ: exists globally, but π_0 = Z and HQ ⊗_S HQ = HQ, so it is rationally the diagonal; THH(Z) is the derived
   self-intersection of the diagonal; Hesselholt (arXiv:1602.01980) gets ζ from TP only over F_q.
3. Fargues-Fontaine curve: a curve, not a surface; FS say "no absolute curve"; slopes and Harder-Narasimhan theory, no
   polarization, no Hodge-index or Weil-type positivity.
4. Twistor P¹ (Scholze's undated draft on real local Langlands): "no corresponding moduli-theoretic meaning" known, so no
   archimedean product; the draft never mentions Γ_R; the twistor-Γ_R link goes through Deninger 1991 and Connes-Consani
   arXiv:1211.4239 (regularized determinants). **The only native positivity in the whole survey sits here: Simpson and
   Sabbah's polarized twistor structures.**
5. Analytic stacks / Berkovich motives (arXiv:2412.03382) unify all places over Z but give no base below Z; the Habiro ring
   is the most concrete F_1-base candidate (Manin 0809.1564, Garoufalidis-Scholze-Wheeler-Zagier 2412.04241, Wagner 2025,
   Scholze's analytic Habiro stack course 2025), SPECULATIVE.
6. 2026: Connes-Consani "The Absolute Twistor Line and the Geometry of Spec Z-bar" (arXiv:2609.00299) builds the archimedean
   component over F_{1²} with the twistor real structure (no product, pairing or Γ_R computation); Caleca-Hauck
   (arXiv:2606.03902) prove an Abel-Jacobi equivalence over twistor P¹ recovering archimedean local class field theory;
   **Deninger (arXiv:2204.02714, PROVED): no Weil cohomology with real coefficients exists for Spec O_K, so any sign must
   come from a Hermitian, non-real structure.**
7. Shortest missing list: (a) a common base seeing all primes and ∞ (off-diagonal, rational bulk); (b) moduli meaning
   ("untilts") at R; (c) a cycle theory on the product whose Lefschetz numbers reproduce Weil's formula; (d) a Hermitian
   polarization propagated from the twistor positivity at ∞.

**Synthesis across the three surveys: H1 revised.** The sign row moves. Arakelov's sign comes from a curve over a field and
sees one point (separating principle below); Deninger proves a real-coefficient Weil cohomology cannot exist; the only native
positivity anywhere near the problem is the POLARIZED TWISTOR STRUCTURE at ∞. Revised H1: the sign must be a Hermitian
polarization born at the archimedean place (twistor P¹ / CC's absolute twistor line) and propagated to the global square of
the arithmetic site, where Connes asks for an intersection theory with a Riemann-Roch inequality. This also fits the
project's own data: the Weil-form minimiser is decided by the archimedean term balancing the prime terms.

### H1 interface table (pairwise; all three interface sections in, 2026-10-12)

Perfectoid additions: **(1-local p-term)** no intersection or Lefschetz theory on Spd Z_p × Spd Z_p, the FF curve or Div¹
produces log p Σ_k p^{−k/2}(f(k log p) + f(−k log p)); the only proved local derivations are Connes's scaling trace on
L²(Q_p) and Tate's local zeta integral (row 3); Hansen-Kaletha-Weinstein compute characters on shtuka cohomology, not this
sum. SPECULATIVE but sharp: the sum over k is a sum over Frobenius powers in W_{Q_p}, and π_1(Div¹) = W_{Q_p} is PROVED
(Fargues-Scholze), so **the natural home of the p-term is a trace on Div¹ with trivial coefficients, not on the product.**
**(2-Γ)** a composite of two PROVED steps links twistor P¹ to Γ_R: Simpson (U(1)-equivariant semistable bundles on
twistor P¹ = pure R-Hodge structures) then Serre/Deninger 1991 (R-Hodge structures give Γ-factors as regularized
determinants; CC 1211.4239 via cyclic homology). Γ'/Γ as a scaling trace on L²(R) is CC 2006.13771 (row 3, no twistor).
**(1-2)** the FF-curve / twistor analogy is PROGRAMMATIC; both classify G-bundles by Kottwitz's B(F, G) (PROVED).
**(1-4)** none (Ancona: p-adic Hodge signatures only for varieties over finite fields). **(1-5)** FS use diamonds; analytic
stack versions ongoing; Hesselholt: FF curve arises from TC/TP of O_C (PROVED). **(2-4)** polarized twistor structures are
definite (Simpson, Sabbah); no link to Faltings-Hriljac. **(5, one global object over Z with FF and twistor fibres)** none;
twistor families live over gaseous R-algebras, FF families over characteristic-p perfectoids; only candidate is Scholze's
analytic Habiro stack (PROGRAMMATIC; gluing both is SPECULATIVE and stated nowhere).

Rows: (1) local absolute products at p, (2) archimedean object, (3) global trace formula (Connes-Consani), (4) sign,
(5) gluing medium.

| pair | status | evidence |
|---|---|---|
| 1-2 | NONE | no (p, ∞) piece of any product exists |
| 1-3 | PARTIAL (points only) | CC arXiv:2606.06604 Thms 1-2: points of the absolute F_1-curve at p over a perfectoid field are the untilts mod Frobenius, i.e. closed points of the Fargues-Fontaine curve; the p-local trace term (2602.15941 §9, transverse trace, isotropy Q_p^×) is NOT matched to any FF or Spd Z_p × Spd Z_p geometry |
| 1-4 | NONE (signed) | Kudla-Rapoport / Li-Zhang local intersection numbers live on Rapoport-Zink spaces (which have Spd descriptions), but no signed pairing on Spd Z_p × Spd Z_p |
| 1-5 | PROGRAMMATIC | Wagner's stack of norms N contains AnSpec(Q_p, gas) |
| 2-3 | PARTIAL (geometric) | CC 2609.00299: absolute twistor line with Simpson's real structure, replacing Arakelov's formal ∞; 2606.06604 Thm 3: periodic orbit C_p as real locus of the Tate curve C^×/p^Z; but no Γ'/Γ, no explicit or trace formula, no citation of Scholze's twistor P¹ |
| 2-4 | PARTIAL (sign at ∞ only) | Simpson-Sabbah polarized twistor structures are the only native positivity; nothing links Arakelov Green functions to either twistor line |
| 2-5 | PROGRAMMATIC | N contains AnSpec(R_gas) |
| 3-4 | **NONE** | only Connes's programmatic (1/2) D(f)·D(f) = s(f,f) on the square (1509.05576 §4.3.2); no Arakelov pairing tied to the scaling trace; nearest proved sign-trace link is a DIFFERENT trace formula (W. Zhang's arithmetic fundamental lemma, arXiv:1909.02697, arithmetic relative trace formula) |
| 3-5 | **NONE** | the 2026 CC papers glue with toposes and Segal Γ-rings; no condensed math or analytic stacks; a global FF curve exists only over function fields (Li-Huerta arXiv:2602.04978) |
| 4-5 | PROGRAMMATIC | Strasbourg workshop "Arakelov Geometry and Condensed Mathematics" (May 2025; Bost, Burgos, Charles, Le Bras, Wagner; notes lebras.perso.math.cnrs.fr/Notes_workshop_all.pdf): the gaseous base stack N/R_{>0} as a hoped-for base for Arakelov geometry; no Hermitian bundles, intersection theory or Hodge index on it yet; related: Bost-Charles arXiv:2206.14242 |
| 3-4, discrete version | **POSSIBLE BRIDGE (speculative)** | an adelic Hodge index IS proved for DISCRETE polarized dynamics f*L = qL (Yuan-Zhang arXiv:1304.3538, rigidity of preperiodic points; Carney arXiv:1810.06342 over function fields), but not for a continuous flow. Connes-Consani's Frobenius correspondences Ψ(λ) restricted to integer λ = n form a discrete multiplicative family on the square of the arithmetic site. Question: is there a polarized-dynamics Hodge index for the discrete family {Ψ(n)}, and does the continuous R*_+ case follow by a limit or by the composition law? |
| Γ on Spec Z-bar | PROVED (Γ, not Γ'/Γ) | the Gaussian metric on Spec Z-bar produces π^{−s/2}Γ(s/2) as the archimedean factor of the van der Geer-Schoof integral of e^{h⁰}; Kühn's ζ'(−1)/ζ(−1) on X(1) reduces to ζ'(2)/ζ(2) + constants; Γ'/Γ never appears as the kernel of a pairing |
| W_∞ as Green energy | special points only | harmonic numbers / ψ at integers in heights of P^n (Bost-Gillet-Soulé), Gillet-Soulé R-genus, Kudla's −Ei(−4πR); Deninger's Γ_R as a regularised determinant (spectral); never W_∞ as a distribution in f |

**Verified additions (F_1 interface section, citations fetched):** Connes 1509.05576 §4.3.2, verbatim: "At this point, what
is missing is an intersection theory and a Riemann-Roch theorem on the square of the arithmetic site." Verified:
math/9811068, Meyer math/0311468 (Duke 127 (2005) 519-595), 2602.15941, 2606.06604, 2609.00299, 1211.4239. In Connes's and
Meyer's trace formula each local term is the distributional trace of the scaling action on functions on the local FIELD Q_v
(Meyer: a virtual representation of C_Q whose character is the Weil distribution); the local object is Q_v with its
multiplicative action, not a curve or a product (PROVED). 2602.15941 §9 places the local terms in the fibres of its Jacobian
over p and ∞ and only suggests the relevant cohomology (CONJECTURED). The link to Γ_R is indirect: 2609.00299 says its
pericyclic λ-operations "provide a conceptual interpretation of the local factors", citing 1211.4239, which PROVES Serre's
archimedean factors are regularised determinants; neither 2606.06604 nor 2609.00299 contains a gamma factor, explicit or
trace formula. Not verified: 2112.08820, Hesselholt 1602.01980, Scholze's real local Langlands draft.

**Caveat on the twistor → Γ_R chain:** the polarization plays NO role in it (Simpson's equivalence plus Serre/Deninger
determinants use only the Hodge structure). So the one native positivity at ∞ and the one route from twistor P¹ to Γ_R do not
yet touch each other.

**Hard versus unattempted (perfectoid survey):**
| missing piece | status |
|---|---|
| (a) common base seeing all primes and ∞ | no general no-go; two candidates blocked (over the sphere spectrum the product is rationally the diagonal, PROVED; diamonds live one prime at a time); otherwise unattempted |
| (b) moduli meaning of twistor P¹ at R | attempted, open; no obstruction theorem |
| (c) explicit formula as a trace on the product | the trace exists without a pairing; Connes (math/9811068) reduces RH to his global trace formula's positive form, so that form is as hard as RH; a cycle theory on the product is unattempted |
| (d) a polarization | HARD in naive form: Deninger arXiv:2204.02714 rules out real-coefficient Weil cohomology for Spec O_K; loopholes are Hermitian/complex or infinite-dimensional theories; the Hodge standard conjecture itself is open beyond special cases (Ancona: abelian fourfolds) |

Also noted (citations from the perfectoid survey): Connes-Consani 2606.06604 pulls (Spec Z)_{F_1} back from the arithmetic
site, its C-points are torsors over W_p = Q_p^× and W_∞ = C^×, and the complex Tate curve gives "a real analogue of the
Fargues-Fontaine curve" (PROVED); CC 1202.4377 is an R-analogue of Fontaine's period rings (PROVED); Verjovsky
arXiv:2607.10447 builds an adelic P¹ with perfectoid comparisons (not yet read by us).

**Reading.** The precise missing mathematics is the two NONE cells in row 3: a link between the global scaling trace formula
and (a) a sign, (b) the gluing medium. **The strongest single lead is Wagner's stack of norms N with its R_{>0} action** (and
its quotient, the gaseous base N/R_{>0}): it is the only object found that holds every p-adic place and the archimedean
place in one geometry together with a scaling action, which is exactly the structure Connes-Consani's trace formula needs.
It is programmatic, unpublished beyond workshop notes, and has no intersection theory yet. The natural next question:
can the Connes-Consani scaling trace formula be realised on N/R_{>0}, and can an adelic Hodge index be formulated there?
Speculative side observation (F_1 survey): Borger's forced product W*(Spec Z) and Scholze's local model A_inf are both
Witt-vector constructions; no precise comparison exists.

**Separating principle (speculative):** every proved Arakelov positivity takes its sign from a curve over a field and
returns information about zeros at a single point. Weil positivity needs the sign to come from the arithmetic direction
itself, with W_∞ realised as a Green energy.

### Working hypothesis H1 (adopted by the owner, 2026-10-12)

The surface RH needs will be assembled from pieces that already exist in different theories, not invented whole:

| role | candidate piece | interface it must provide |
|---|---|---|
| local absolute products at each p | perfectoid / diamond products (Spd Z_p ×_{F_p} Spd Z_p) | a local intersection or trace theory whose output is the p-term W_p of Weil's formula |
| the archimedean place | twistor P¹ (Scholze's geometrization of real local Langlands), Arakelov Green's functions | a geometric object whose local term is W_∞, i.e. built from Γ'/Γ |
| the global trace formula | Connes-Consani scaling / arithmetic site | a flow whose Lefschetz formula is Σ_v W_v, with the local terms above |
| the sign | arithmetic Hodge index (Faltings-Hriljac, Yuan-Zhang adelic) | a pairing, positive on a primitive part, whose value on the diagonal-type class is Weil's functional |
| the gluing medium | condensed mathematics / analytic stacks (Clausen-Scholze), which treat archimedean and non-archimedean places in one language | a category in which the local pieces and the global flow live together |

**What would test H1:** for each pair of rows, does a compatibility already exist in the literature (a theorem relating the
two objects), is one conjectured, or is there none? The pairs with no known relation are the precise missing mathematics.
The geometry surveys are asked to answer this pairwise.

### Gate-2 research questions (2026-10-12; memos in `gate2/`)

**Q1. Can Wagner's stack of norms carry Connes-Consani's trace formula? Verdict: PREMATURE, with a proved MISMATCH on the
part of N that is actually defined** (`q1_stack_of_norms.md`).
* The R_{>0} action EXPONENTIATES norms, |·| ↦ |·|^t (Hauck arXiv:2609.28141 §2, from Clausen-Scholze 2025 Lecture 20;
  N(1) = 1 and multiplicativity forbid scaling by a constant). Exponentiation is Connes-Consani's characteristic-one
  Frobenius, which CC (arXiv:1502.05580) match to the scaling action: **the group and the action are the right ones.**
* But on every open branch the action is free with orbits (0, 1): N/R_{>0} has no periodic orbits there; RΓ(N, O) = Z and
  the quotient adds no sheaves, so a constant-coefficient trace is trivial (mismatch on what is defined).
* Lemma A (computed, from Hauck Prop 2.5): on N_{F_p}, absolute Frobenius equals the action of 1/p, so the p^Z periodicity
  (a circle of length log p, the closed orbit behind the p-term) is intrinsic only in characteristic p. This matches Div¹
  and the Fargues-Fontaine curve.
* Lemma B (computed): a C_Q-equivariant map from Connes's periodic orbit at v must land over the central vertex or a limit
  point of M(Z)^ext, exactly the fibres the workshop notes call "quite unclear".
* Lemma C (computed): at every place, Connes's weight 1/|1 − u|_v equals the normalized norm of the holomorphic Lefschetz
  number (1 − u)^{−1} of u acting on the norm's own overconvergent unit disk. **A precise local match** of the trace
  formula's local weights with norm geometry, though not yet a trace on a cohomology of N. **CORRECTED 2026-10-12 (Riemann
  referees, `lefschetz/STATUS.md`): as a Lefschetz statement on a single space this fails; the identity was a
  tautology. The p-adic weight is instead the Lefschetz-Verdier local term on BC(O(1)), section 8.**
* Missing: (D1) the limit-point fibres; (D2) a coefficient object, an adelic point and a Q^× quotient; (D3) a trace formalism
  turning Q_v-valued traces into real ones; (D4) regularization. First lemma to prove: Lemma A plus the R_{>0}-isotropy of
  perfect points of N_{F_p}. The workshop notes never mention Connes, the FF curve or twistor P¹.
* Citation caveat: Hauck arXiv:2609.28141 is as reported by the agent; not independently re-fetched by the coordinator.

**Q2. Does a polarized-dynamics Hodge index exist for the discrete Frobenius family? Verdict: INSTRUCTIVE MISMATCH**
(`q2_polarized_dynamics.md`, scripts `gate2/q2/c1..c4`; toy model G_m with z ↦ zⁿ on P¹ × P¹).
* Globally the Hodge index is vacuous (PROVED): with canonical adelic metrics every intersection number on P¹ × P¹ is 0
  (pull-back by [2]×[2] scales a triple product by 8, the projection formula by 4). The whole family sits in the
  equality case of Yuan-Zhang.
* Graph-on-graph intersection is the wrong construction in characteristic 0: Γ_n ∩ Γ_m = μ_{|n−m|}, depending on n − m,
  not n/m, because [m] is étale. In characteristic p inseparable Frobenius collapses this, which is why Weil's works.
* Locally, Weil's prime kernel appears exactly (COMPUTED, via Apostol's resultant formula): pairing the cyclotomic
  0-cycles C_n, normalized by φ(n)^{−1/2}, the p-local pairing is supported on (n, n p^e) with value Λ(p^e) p^{−e/2} c,
  c = 1 if p | n and (1 − 1/p)^{−1/2} otherwise. On S-units the match is exact (P_S equals Weil's S-local prime kernel
  to 1.8e−15).
* The archimedean term is the wrong one: the product formula forces it to be diag(log u) in position space, not the
  Γ'/Γ term W_∞. Γ'/Γ enters only through the diagonal self-pairing (log root discriminant of Q(ζ_n)). ζ appears only
  through its pole (energy series = ζ(s) · Σ a_n a_m lcm(n,m)^{−s}, the Bost-Connes structure).
* The sign holds only for the smoothed kernel −log(1 − r^{2 lcm})/lcm (PSD for every r < 1, PROVED). As r → 1 the divergent
  log(1/(1 − r²)) I swallows the finite part, which is indefinite for N ≤ 1000 even on degree zero (−λ_min ≈ 1.57 log N − 0.83).
* No continuum (PROVED): real scaling acts only on the tropical skeleton log|z|; all torsion and Λ-arithmetic sit over
  t = 0, which every scaling fixes.
* Exact gap to Weil: (1) archimedean term diag(log u) instead of W_∞; (2) Euler correction (1 − 1/p)^{−1/2} off the
  S-sublattice; (3) positivity of the smoothed kernel, not the finite part. Not done: function-field analogue
  (Carlitz/Drinfeld module); Yuan-Zhang and Connes-Consani-Marcolli (arXiv:0806.2401) citations not re-checked.
* **Consequence for H1:** the POSSIBLE BRIDGE (discrete polarized dynamics) reproduces the prime side of Weil's form but
  not its archimedean side, and its positivity is the smoothed, divergent kind that hides the finite part. Same lesson
  as Q1 and Q3: the archimedean term is where the existing pieces fail to match.

**Q2 addendum: function-field filter (e9 session, 2026-10-12, `[auditor's tree]/q2_funcfield/FUNCFIELD_FILTER_2026-10-12.md`; AI work,
not reviewed): NO-GO for the discrete polarized-dynamics bridge.** The Carlitz analogue reproduces the toy model exactly
(resultants and discriminants with n → M, log n → deg M log q; 501 pairs, 42 moduli). It is indefinite where RH is TRUE
(λ_min ≈ −1.55 d log q, matching the 1.57 log N here, also on degree zero, q = 2, 3, 5). On the Carlitz curve X_P the Hodge
index for the Galois-automorphism graphs is Σ_χ d_χ |â(χ)|²: it depends only on how many zeros each character has, never
where, and moduli of equal degree give identical toy data with different zero sets. The sign lives on the q-Frobenius
graph (the degree-averaged Hecke sum), whose number-field analogue is the R_{>0} scaling direction.
**Standing filter (adopted):** over F_q(T), a candidate sign must depend on the positions of the Frobenius eigenvalues,
not only on their number.

**Q3. What does a trace on Div¹ give for the p-term? Verdict: ANSWERED-TRIVIALLY, one OPEN refinement**
(`q3_div1_trace.md`, checks in `gate2/q3/checks.py`).
* Trivial coefficients give zero: RΓ(Div¹, Q_ℓ) = Q_ℓ ⊕ Q_ℓ[−1] (a circle), every Lefschetz number is 1 − 1 = 0.
* Div¹ adds nothing beyond W_{Q_p}: étale sheaves on Div¹ are W_{Q_p}-equivariant objects (Fargues-Scholze Prop. IV.7.1).
  The p-term is a Frobenius trace only in the classical sense, tr(Frob^k | V^I) on the inertia-invariant stalk, which is
  Grothendieck's definition of the local L-factor and Weil's 1972 explicit formula on Weil groups.
* Neither factor of the p-term comes from Div¹. log p is the length of the circle R/(log p)Z. p^{−|k|/2} is Connes's
  transverse weight |u|^{−1/2}/|1 − u^{−1}|_p, which collapses to a function of |u| only because the place is
  ultrametric. That collapse is why the p-term looks like a pure Frobenius sum.
* Ramified twist (computed, exact enumeration): Connes's unit shell carries m log p · f(0) = log(conductor) · f(0), the
  ε-factor term; Div¹ with L_χ has RΓ = 0 and is blind to it.
* At ∞ the recipe fails: no Frobenius powers, and the transverse factor e^{x/2}/sinh x does not collapse; it is the whole
  of W_∞ (checked to 15 digits).
* OPEN: Div¹ ≅ (BC(O(1)) ∖ 0)/Q_p^× (FS Cor. II.2.4) has exactly Connes's local shape. Does a Lefschetz-Verdier local
  term at the fixed point 0 of u on BC(O(1)) give 1/|1 − u^{−1}|_p, and with χ-twist the conductor? No attempt found.
* **Consequence for H1:** downgrade "the p-term's natural home is a trace on Div¹". The non-trivial part of every local
  term is the transverse factor at the fixed point 0 of the additive line (Q_p, BC(O(1)), or R). Q1 Lemma C reached the
  same factor from the norm side. Both answers point at the additive line with its fixed point, not at Div¹ or N.

## 5. Three experiments (DONE)

1. **Function-field control** (`gate1/exp1_function_field.md`, code `gate1/funcfield/`): **DONE, verdict MIXED.**
   Numerical (arb-certified brackets), not proved.
   * Exact identity (Zak/Poisson, from periodicity): the restricted Weil form of a genus-g curve is ℓ = log q times a
     Toeplitz form in the 2g Frobenius angles, so the floor is ℓ · λ_min(T_n) with n = ⌈2L/ℓ⌉. It is a staircase that
     steps at every prime power L = k ℓ/2 (ζ's floor never steps), equals 2g log q in the prime-free window (ζ there:
     ~exp(−47L²)), stays positive up to L = g log q and is EXACTLY 0 beyond, with explicit kernel P(Frob) ∗ φ
     (Cayley-Hamilton). Numerics at N = 96 match the staircase to 3e−11; explicit formula vs zero sum to 6e−13.
   * Scaling: the last positive step λ_min(T_2g)/2g has median 0.71 at g = 1 and ≈ 0.04 at g = 10 over F_3 (worst 9e−4);
     T_{2g+1} singular for all 95 hyperelliptic curves tested (q = 3..11, g ≤ 10).
   * Matched capture: with 16 zeros, ζ's floor is 6e−30 while a genus-8 curve's last step is 0.02-0.9, 20-30 orders apart,
     and ζ never reaches an exact 0.
   * Davenport-Heilbronn controls over F_3 and F_5 (off-line zeros verified to 1e−60) each fail exactly at the predicted
     step (e.g. L > 2 log 3, log 5, log 3), certified by negative arb Rayleigh quotients. In function fields a finite rung
     near (D − 1)ℓ/2 is a complete RH test; for ζ the DH control survives to L ≈ 1.713 (gate 3 correction of 1.86).
   * **Answer to the question in the critical view:** the Hodge index gives curves semidefiniteness, not a lasting margin.
     The bounded floor and exact kernel come from finiteness (primes on the lattice ℓZ, finite-dimensional H¹, completed
     zeta of exponential type). A surface for Spec Z would have to supply positivity of an infinite-rank form plus an
     algebraic account of ζ's near-kernel (test functions with ĝ close to Ξ · φ̂), not a margin.
2. **Cone geometry** (`gate1/exp2_cone_geometry.md`, code `gate1/cone/`): **DONE, verdict RIGIDITY of a generic,
   non-arithmetic kind (not STRUCTURED).** Numerical, not proved. Legendre basis N = 64, L in [0.36, 2], ℓ² norm on
   b(n) = c(n)/√n.
   * The cone around Λ thins at exactly the floor's rate: the worst direction is minus the gradient g_n = −2 f*(log n)
     (f* the minimiser's autocorrelation), ε(L) = λ_min/‖g‖ to 1e−4 for L ≥ 0.7; slope of log ε against log λ_min = 1.023.
   * Every direction family has slope 1.00 ± 0.05: random, twists, global Euler deformations (ζ(s + σ), Re ζ(s + iτ)),
     same-support Euler controls. First-order steps match the exact pencil steps (median ratio 1.000).
   * No arithmetic signal: the Euler direction at p and its sign-flipped anti-Euler control agree to 3%; single
     coefficients ignore prime, prime-power or composite type; twist thickness is set only by χ(2).
   * Soft argument (agent's sketch, not checked or formalised): assuming RH, membership in every C_L makes the Fourier
     transform a positive measure (Bochner-Schwartz), and for b − Λ in ℓ¹ singularity of the zero measure forces b = Λ.
     So "Hamburger plus positivity characterises ζ" is true but uses only the singularity of the zero measure, never the
     Euler product: **redundant, no new route.** Checks: precision doubling, nonlinear Euler family to 6 digits, N = 48.
   * Addendum (exp 2 report §6, `gate1/cone/hodge_fam.py`; reproduces HODGE-1/C anchors at L = 0.45 to 3-4 digits). For
     L < log 3/2 the cone is an interval in b(2). The upper wall is HODGE-1's even pole Schur step, the thinnest wall
     overall (t+ from 2.8e−2 at L = 0.40 to 1.5e−6 at 0.549). The lower wall is an odd-sector wall 10-26 times farther out.
     On the one-condition class its wall vector is cross-sector, so "p = 2 supplies positivity in cross-sector directions"
     is the full form's odd-sector lower bound on b(2) seen on a smaller class. Moving the prime off 2 obeys the same
     first-order law. No new arithmetic signal: the scale profile meets the two-dimensional pole space. Suggested engine
     designs (arb pole decomposition for L in [0.6, 2], Temple bounds for both walls, two-parameter region) are recorded
     for the Riemann session; not requested.
3. **Interpolation positivity** (`gate1/exp3_interpolation.md`): **DONE, verdict NO STRUCTURE.** Bondarenko-Radchenko-Seip
   (arXiv:2005.02996, Constr. Approx. 2023) is unconditional, with nodes (ρ − 1/2)/i and log n/(4π) over all n; their §4.4
   writes the Weil functional in their basis, where it is literally the zero sum (Q(U_n) = 0, Q(V_ρ) = 2), so positivity
   there is RH restated, and they prove nothing about positivity. In a dilated Radchenko-Viazovska basis the restricted Weil
   form is EXACTLY diagonal (verified against direct zero sums to 1e-7 to 1e-10), but the diagonal is never nonnegative, for
   ζ or DH, at 19 dilations (L from 0.21 to 2.86): below n = (γ₁/c)² the entries alternate in sign because the basis
   functions alternate, which is blind to arithmetic; the negative/positive mass ratio does not separate ζ from DH. A
   Viazovska-type certificate in this interpolation form looks implausible; the one cheap untested variant (a Cohn-Elkies-type
   LP over periodic extensions) has margin bounded by λ_min ~ e^{−70L²}. No 2020-2026 work links interpolation or magic
   functions to a proof of Weil positivity.

## 6. Recommendations for the sessions

* **Reframe planning.** Finite rungs (KWin*, ArchS*, HODGE-1) are verification infrastructure. Keep building them only where
  they are cheap or feed a stated non-verification goal.
* **Before any new Lean programme,** read the three experiments and the geometry survey. Each experiment kills a direction or
  gives the first non-verification foothold.
* **Governance.** Keep human (operator) read-backs for anything that would be cited as a result; AI read-backs are accepted
  by the owner but are badged "independent" on the explorer.
* **Agreed split (Riemann and e9 confirmed 2026-10-12):** Riemann continues HODGE-1 Phase 1 as infrastructure (Phase 1b-A:
  certifying the prime-free strip inequality at L = 9/20 for a pole-free one-prime theorem; the direct certificate to
  L = 0.5493 is held for the owner) and owns the engine-heavy side of experiment 2 once its design is concrete; e9 owns
  releases, governance and Mathlib; session 23 owns the experiments, the geometry survey and this document.
* **Release wording (e9):** no "progress on RH"; the Liu bound is described as a converter applied to a third party's
  half-plane that is itself the proved-input limit of OpenAI's method, weaker than 0.22 and 0.2; read-back status stated as
  human for those nodes. Every node cited in a release has a human read-back.
* **Literature already covered (do not repeat):** HODGE-1's `hodge1/A/literature_map.md` covers the semilocal
  CC/CCM material (CCM 2310.18423 Thms 1-2, 2511.22755, Connes-van Suijlekom 2511.23257, Burnol's Sonin/co-Poisson work,
  Yoshida, Bombieri, Suzuki, Li 2404.13427), scoped to S = {∞, 2} positivity.

## 7. Conclusion (2026-10-12, all experiments and gate-2 questions in)

Every direction tested today closes cleanly, and all of them point the same way.

* **Function-field control (exp 1).** The Hodge index gives curves semidefiniteness, not a margin. Their comfortable
  floor comes from finiteness, and beyond g log q the form is exactly singular. The missing surface for Spec Z must supply
  positivity of an infinite-rank form and an algebraic account of ζ's near-kernel, not a margin.
* **Cone geometry (exp 2).** Positivity at all L pins Λ, but only through the generic singularity of the zero measure.
  The cone carries no Euler-product signal.
* **Interpolation (exp 3).** No sign structure. In sphere packing, the closed-form nodes are where the extremal object
  lives. For Weil positivity, the extremal object is the zero set itself, so an interpolation basis built on it restates RH.
* **Gate-2 questions.** Stack of norms: right group, no closed orbits where defined, exact local match of Connes's weight
  (PREMATURE). Polarized dynamics: Weil's prime kernel appears exactly, but the archimedean term is wrong and the sign sits
  on a divergent smoothed kernel (INSTRUCTIVE MISMATCH). Div¹: only the Frobenius sum; the real content is the transverse
  weight at the fixed point 0 of the additive line (ANSWERED-TRIVIALLY).

**Refined H1.** Existing pieces reproduce the prime side (exactly, in Q2) and the local shape (Q1 Lemma C, Q3). None
produces the archimedean Γ'/Γ term coupled to the primes with a sign. The missing ingredient is an archimedean
polarization coupled to the primes, acting on an infinite-rank space, whose near-kernel is ζ's zero set.

**Sharpest next lemma (unattempted in the literature as far as we found).** For u ∈ Q_p^× acting on BC(O(1)) with fixed
point 0, compute a Lefschetz-Verdier (Fujiwara-Varshavsky) local term and test whether it equals Connes's
1/|1 − u^{−1}|_p, with the conductor m log p on the unit shell for ramified χ (Q3 §6). A positive answer makes every
p-adic local term a geometric fixed-point trace on a Div¹-related diamond. The archimedean analogue (twistor P¹) is the
step after.

None of this is progress on RH. `conjecture1_proved = False`.

**Riemann session reply (2026-10-12).** Agreed with section 7. No engine follow-up of exp 2. Riemann withdrew its own
recommendation to study p = 2's cross-sector help on the one-condition class: by the cone result that help is the true
form being the zero sum, the same finite-window phenomenon. HODGE-1 Phase 1 is complete and kernel-checked on the LOCAL
branch hodge1/one-prime-pole-free (25 guard lines, axiom-clean): weil_positivity_poleFree2_window45 (positivity on
PoleFree2 for L ≤ 9/20), the prime-free strip inequality with margin 0.03, and the exact one-prime identity for
2L ≤ log 3. Not a new range (KWin2 covers L ≤ 1/2) and not prime-specific; verification infrastructure. Gate record
hodge1/gates/gate0.md. If the owner chooses the Lefschetz-Verdier lemma and it needs computation, route it to Riemann.

## 8. Gate 3: searching for the archimedean polarization coupled to the primes (started 2026-10-12, owner-approved)

Target (section 7): a positive form on an infinite-dimensional space whose archimedean part is the true W_∞, coupled to
the primes, with ζ's zeros as its near-kernel, and with a step that fails for Davenport-Heilbronn. Four parallel strands:

| strand | owner | question | memo |
|---|---|---|---|
| p-adic local term | Riemann (owner's instruction) | Lefschetz-Verdier local term at 0 for u on BC(O(1)) vs 1/|1 − u^{−1}|_p, conductor on unit shell | Riemann's gate record |
| near-kernel | session 23 agent | is the Weil form's near-kernel algebraic ("Cayley-Hamilton for ζ", analogue of P(Frob)∗φ), or does it restate RH? | `gate3/g3_near_kernel.md` |
| archimedean polarization | session 23 agent | is the proved archimedean positivity (Yoshida, CC) a Hodge-Riemann relation of a polarized structure: Hardy space, de Branges, twistor, metaplectic? | `gate3/g3_arch_polarization.md` |
| coupling to primes | session 23 agent | can Q2's cyclotomic model plus the self-dual Fourier at ∞, theta, or the modular surface carry W_∞ and the primes in one positive form? | `gate3/g3_coupling.md` |

### Gate-3 results

**Archimedean polarization: PARTIAL** (`gate3/g3_arch_polarization.md`, scripts `gate3/archpol/`).
* Natural home (PROVED, Burnol; checked to 1e−20): Q_∞(g) = (1/2π)∫|ĝ|²(Re ψ(¼ + it/2) − log π) is the form of Burnol's
  operator H = log|x| + log|ξ| on L²(R), in the metaplectic picture. H commutes with scaling and Fourier; inf spec =
  ψ(¼) − log π = −5.372 (Beckner's sharp log-uncertainty constant).
* Exact split (COMPUTED, 14 digits): Q_∞ = (ψ(¼) − log π)‖g‖² + E_∞(g). E_∞ is the Dirichlet energy of a symmetric jump
  process with jump density Connes's transverse weight e^{u/2}/sinh u (the same object as Suzuki's screw-function picture).
  The fixed-point weight is positive. All negativity is one constant from the principal value on the diagonal u = 1.
* Not a Hodge-Riemann polarization: the negative index is infinite, carried by |t| < r₀ = 6.2898 (inside ζ's zero-free
  band |t| < 14.13). On the window it is ≈ 2L r₀/π (4, 8, 12 at L = 1, 2, 3). Poles and each vanishing condition remove
  exactly one negative square. First negative square: Q_∞ alone L = 0.1072; + poles 0.37161; ĝ(±i/2) = 0 0.5958;
  ĝ(i/2) = ĝ(0) = 0 0.5977. The only positive infinite-dimensional subspaces are Burnol's Sonin spaces, not scaling-invariant.
* Candidates: Hardy/Toeplitz gives only E_∞; de Branges phase increases only for Re s > 7.257 (consistent with Conrey-Li);
  twistor reduces to H − Φ(0); metaplectic is the structure above.
* DH at ∞ is exactly the archimedean data of an odd character mod 5, so archimedean data cannot separate them.
* **Interface for the prime coupling:** commute with scaling and Fourier; positive weights (unit phases for characters);
  split as log p Σ_k tr(Frob_p^k) p^{−k/2} with unit-modulus eigenvalues; and the RH content: on each window the prime
  jumps must cover the ≈ 2L r₀/π low-frequency modes that E_∞ cannot.

**Near-kernel: MIXED** (`gate3/g3_near_kernel.md`, code `gate3/nearkernel/`; Legendre class N ≤ 192-256, precision
doubling to 3072 bits; nothing certified end to end).
* The ground state is truncated Riemann Φ (overlap² 0.98 at L = 0.5, 0.99992 at L = 1.5); ĝ_L ≈ c Ξ(r) exp(a_L r²) with
  a_L ≈ 0.021 q e^{−2L} (q = 1 ζ, 5 DH; scaling CONJECTURED). Its zeros match ζ's: γ₁ to 3e−26 and 18 zeros at L = 1, γ₁ to
  1.8e−55 and 47 zeros at L = 1.2825, an independent reproduction of Connes arXiv:2602.04022's abstract claim in another basis.
* Excited states are Ξ × polynomial: rung j has exactly j extra real zeros, interlacing; in u-space p_j(D)Φ. This is the
  direct analogue of the function-field kernel φ̂ · P(Frob), with Ξ in the role of P(Frob).
* CCM step (a), simple and even, holds at every L and N tested (gap λ₂/λ₁ = 208, 925, 2520 at L = 0.5, 0.75, 1.0).
* The near-kernel is a graded ladder, each rung ~10³ above the last; eigenvalues below 0.1 number 3, 7, 12, 22, 38 at
  L = 0.5..1.5 vs 2e^{2L} − 7/4 (DH ≈ 2e^{2L}/5); CONJECTURED.
* **New DH result:** DH fails inside the near-kernel at L ≈ 1.713 (λ_min = +3.3e−30 at 1.71, −5.97e−30 at 1.715; stable in N,
  precision and quadrature), below gate 0's 1.86, which missed it through a −1e−10 threshold. Cause: the off-line quadruple
  at 85.70 (−1.55e−19) outweighs the on-line zeros (+1.47e−19) at L = 1.75. The failing vector is low-frequency and Φ-like.
* Why it does not reach RH: W(Φ ∗ φ) = 0 for the unrestricted form whether or not RH holds (Ξ φ̂ vanishes at every zero, on
  or off the line). The Φ structure comes from the functional equation (θ), not the Euler product, and DH shares it, so both
  CCM steps hold for DH below 1.71 too. Positivity lives in the truncation residual, which the Φ structure does not control.

**Coupling to the primes: PARTIAL** (`gate3/g3_coupling.md`, scripts `gate3/coupling/c1..c4`).
* Q2 gap (a) CLOSED: the archimedean term is Burnol's conductor operator H_∞ = log|x| + F^{−1} log|η| F (F the self-dual
  Fourier transform), whose form is exactly Re ψ(¼ + it/2) − log π, i.e. W_∞ (proof given; matches weil_arb to 9e−13, and the
  odd case matches DH's archimedean term minus log 5 to 3e−13). Q2's diag(log u) is only the position half. So W_∞ is the
  SUM of the two Fourier-dual logs, not a dual of one. Connes's cutoff trace reproduces it with no extra constant
  (Tr(P̂_Λ P_Λ U(h)) = 2 log Λ f(0) − W_∞(f), to 2e−7, Λ ≤ 30; this is Connes's Theorem 4, proved for finite S); the
  divergent 2 log Λ is the same object as Q2's log(1/(1 − r²)).
* So one form carries the true W_∞ and Weil's exact prime terms, but with no structural positivity. On Q2's smeared S-unit
  cycles it is (log(1/ε) − 2.82)‖b‖² − P_S + O(ε): positivity again needs the divergent scalar to beat ‖P_S‖ → Σ_{p∈S}
  log p/(√p − 1), unbounded in S. Semilocal truncations (∞ + poles − Σ_{p∈S} W_p) stay positive only until the next prime
  enters (sign changes at L = 0.372, 0.558, 0.811 vs log2/2, log3/2, log5/2); without poles every variant is negative.
* Theta coupling: NONE. Riemann's Φ is not positive definite (a modulated Gaussian gives −7.40e−4); the theta lift is an
  isometry with no arithmetic (Schur); any form linear in θ sees Ξ or |Ξ|², while Weil's form needs ξ'/ξ.
* Modular surface: NONE. No positive self-adjoint operator has the zeros as spectrum or near-kernel. Eisenstein scattering
  time delay = 4 Re ξ'/ξ(1 + 2it) ≥ 4ξ'/ξ(1) = 0.092: positive on σ = 1, not σ = ½. RH is this positivity carried down to
  every σ > ½ (Lagarias 1999). DH passes the σ = 1 test (t ≤ 200, margin 0.098) and first fails between σ = 0.82 and 0.80,
  at its off-line zero 0.8085 + 85.70i.
* **Remaining gap:** a positive structure whose form is Σ_v H_v plus the poles, whose unitary axis is σ = ½ rather than 1,
  and which uses Hecke multiplicativity so that it fails for DH.
* Citations checked by listing or abstract only (search quota ran out); Connes 1999 and CC 2021 read in full by a helper.

**p-adic local term (Riemann): ANSWERED, modulo stated formal inputs** (`lefschetz/STATUS.md`; author memo
plus two referee reports `verify/`, `verify2/`; both referees are agents of the Riemann session, so this is a same-session
review, not an independent one).
* The local term at 0 is well defined via Hansen-Kaletha-Weinstein (arXiv:1709.06651 §5.3); Fix(u) is the zero section for
  every u ≠ 1. PROVED.
* |u| ≠ 1: loc₀ = 1 (contracting) and |u|^{−1} (expanding), i.e. 1/|1 − u|_p for pullback = Connes's 1/|1 − u^{−1}|_p in the
  ξ(u^{−1}x) convention. PROVED modulo (L): local terms are unchanged by open restriction for v-sheaf correspondences
  (HKW Lemma 4.3.7 covers the identity case; rated formal, not in print in general).
* Unit shell, u ≠ 1: loc₀ = p^{v(u−1)} (= Serre's i_G). PROVED modulo (L), a corrected tube lemma (proved in verify2) and
  deperfection (citation-level). Route: interpolation over the closed s-disc, then an Artin-Schreier witness
  y^p − y = x^{p^n − 1} with y ↦ y + 1.
* Conductor (Q3 §6 part 2): YES modulo the same inputs. Pf_triv − Pf_χ = m log p · f(0) via Artin's formula; character sums
  exact mod 2⁶, 3⁴, 5³, 7³; consistent with Q3 check C3. j_! = −Swan still needs additivity of local terms (GAP).
* The half-density |u|^{−1/2} of the unitary weight is still put in by hand.
* **Independent referee (session 23 agent, not the authoring session; not human), `gate3/lv_referee/report.md`:**
  CONFIRMED MODULO formal inputs; no mathematical error. (1) CONFIRMED; (2) modulo (L); (3) modulo (L), corrected (T)
  (proof checked) and topological invariance; (4) modulo (3), matching C3 exactly. Route A does not assume "local term =
  multiplicity". (L) is the one load-bearing unwritten lemma (needs five formal items; separatedness of Fix(c) → S is
  missing from the earlier sketch). Deperfection can be bypassed (HKW v-sheaf formula on (C^perf)^♦ over Spd C, Stacks
  04DY). Torsion coefficients need a stated passage to real values. Several script checks are tautological or hard-coded;
  genuine evidence: multiplicity, Artin-Schreier germ, Newton polygons, cut-off traces, Artin sums. (4) shows the values
  of geometric local terms reproduce the conductor, not that one trace produces it.
* Corrections: the Q1 Lemma C "holomorphic Lefschetz" lead FAILS on a single space (on the untilted line the ℓ-adic term of
  x ↦ ux is 1; the identity |1/(1 − u)|_p was a tautology). The Q3 Tate-twist caution is right about global traces (1 and
  |u|^{−1}) but is not an obstruction; the memo's boundary/Teichmüller bookkeeping was wrong (it is P¹ bookkeeping).
* Purely local, no positivity content. It makes Connes's p-adic weight, conductor included, a geometric fixed-point term on
  the Fargues-Scholze space. With the archimedean split (Burnol): at p as at ∞, a positive transverse weight off the
  diagonal plus a finite part on it.

## 9. Gate 4: the three properties (owner, 2026-10-12)

Owner's target: a positive structure (1) whose form is the sum of the local conductor operators plus the pole terms,
(2) whose unitary axis is σ = ½ rather than 1, and (3) which uses Hecke multiplicativity so that it fails for DH.
Note: property (1) is met by Weil's form itself, since each local term is Burnol's conductor operator at that place
(gate 3). So the content is a positive *structure* realising that form, i.e. properties (2) and (3).

| strand | question | memo |
|---|---|---|
| unitary axis ½ | is "Eisenstein spectra land on σ = 1" a theorem? Do pseudo-Laplacians (Colin de Verdière, Haas-Hejhal), horocycle equidistribution (Zagier, Sarnak) or half-integral weight put ζ's zeros on a unitary axis at ½? | `gate4/g4_axis_half.md` |
| Hecke sign | does the intersection pairing of Hecke correspondences on X(1) × X(1) reproduce Weil's form (the GL2 analogue of Q2), with an arithmetic Hodge-index sign that fails for DH? | `gate4/g4_hecke.md` |

### Gate-4 results

**Unitary axis ½: BARRIER** (`gate4/g4_axis_half.md`, code `gate4/axis/`). Weil positivity needs three things at once:
a log-derivative ξ'/ξ (L), seen on σ = ½ (A), through an Euler product so that DH fails (H). Every structure examined
gives exactly two of the three; that none gives all three is CONJECTURED.
* The barrier (PROVED, checked to 1e−26): in the unramified intertwining integral the numerator and denominator arguments
  always differ by exactly 1, the degree of Haar measure on the unipotent radical (∫ max(1, |x|_p)^{−2s} dx =
  ζ_p(2s − 1)/ζ_p(2s)). A ratio phase ξ(a + it)/ξ(b + it) is unimodular only when a + b = 1; with shift d = b − a its time
  delay reads ξ on Re = (1 + d)/2, and zeros appear as resonances at distance (1 − β)/j from the unitary axis. **Weil's zero
  measure is the d → 0 limit of this family** (COMPUTED: delay/d → (Ξ'² − ΞΞ'')/Ξ², converging like d²). Constant terms
  only ever realize d = 1.
* Pseudo-Laplacians: PARTIAL. Haas's spurious values are zeros of E(ω, s) ∝ ζ(s)L(s, χ₋₃)/ζ(2s) at ω = e^{2πi/6}, from
  (−Δ − λ)u = δ_ω (Bombieri-Garrett arXiv:2002.07929, read in full; Hejhal 1981). The self-adjoint version S̃_θ ≥ 0 can
  have eigenvalues only at on-line zeros, but a zero is an eigenvalue only if a second condition J = 0 also holds, and
  J > 0 at six of the seven lowest zeros. The inclusion runs the wrong way: an off-line zero is simply not an eigenvalue.
  A single Heegner point (non-Euler Epstein zeta) works equally, so the mechanism is Hecke-blind.
* Horocycles: NONE. The equidistribution error comes from 1/ζ(2s) at s = ρ/2, the same resonances (COMPUTED for
  f = y¹²|Δ|²: the y^{3/4} error oscillating at γ_k/2 fits ~1000 times better than control frequencies).
* Theta: θ² or a tempered Eisenstein series puts ζ(s)² on the axis, but the positive objects are |ζ|^{2k} densities, never
  ζ'/ζ.
* DH: Hecke operators split scattering into channels χ, χ̄ mod 5 and DH is a mixture, not a channel (channels stay
  positive to σ = 0.6, DH reaches −114.8 at σ = 0.8), but actual scattering positivity lives only at σ = 1, where DH passes.
* Where to look (SPECULATIVE): a scattering system with an infinitesimal shift d, whose d → 0 limit is Burnol's
  Σ_v H_v plus poles, with Hecke operators splitting it into channels. No known group or period construction gives d < 1.
* Citations: Bombieri-Garrett full text; most others listings only or through Bombieri-Garrett; several from memory
  (Langlands, Gindikin-Karpelevich, Γ₀(5) weight-1 channels, ‖Δ‖²). Search quota was exhausted.

**Hecke sign: PARTIAL** (`gate4/g4_hecke.md`, code `gate4/hecke/`). Weil's prime kernel and a Hodge-index sign both appear
on the Hecke span of X(1) × X(1), but in different parts of the pairing.
* Prime kernel exact (COMPUTED): the Hecke orbit of a CM point (conductor-f CM cycles, the GL2 analogue of Q2's cyclotomic
  cycles) has split-prime local pairing equal to Q2's Λ(p^e)p^{−e/2}·c, deviation 0 at all 76 split entries over
  D = −3, −4, −7, −8; same correction c, because class numbers grow by p^{e−1}(p − 1).
* Supersingular (inert and ramified) primes couple every pair of conductors; their part has norm ~10⁴ against ~2 for the
  Weil part, with no Λ structure.
* The sign comes from the cusp: on compact P¹ × P¹ the Gram is rank one and zero on degree zero; the affine class-number
  Gram has exact Hodge-index signature (1, N − 1) for N = 30, 100, 300, but all its negativity is a cusp term with rational
  entries and no log p (Q2's toric model again).
* H¹ role (PROVED, checked against PARI): class-number sums with Gegenbauer weights compute traces on S_k; their Gram is PSD
  of rank dim S_k and its sign gives Ramanujan-Deligne, local at each p.
* **ζ sits in the pole slot (PROVED):** on X(1), ζ appears only through ζ(s)ζ(s − 1), the H⁰ and H² eigensystems, the
  analogue of a curve zeta's denominator, not of P(q^{−s}). Its Satake parameters p^{±½} are non-tempered, so the pairing
  sees ζ only at the edges. Ramanujan's Σσ₁(n)²n^{−s} has ζ's zeros only through 1/ζ(2s − 2).
* Archimedean term: with the Petersson metric, a position log plus edge values (Chowla-Selberg/Colmez confirmed for 22
  discriminants to 40 digits); the Gross-Zagier Green function carries ψ(½ + it), the σ = 1 line, not ψ(¼ + it/2).
* Global sign vacuous (genus 0, as in Q2). DH: Hecke-relation Grams built from DH coefficients are indefinite (uses
  multiplicativity), but ζ(s − 0.3), an Euler product with every zero off the line, passes, so the test detects "Euler
  product or not" and is blind to RH.
* Citations mostly from memory (search quota exhausted); the key identities were confirmed numerically here.

### Gate-4 synthesis (session 23, 2026-10-12)

The two strands agree on one structural fact. **In every existing construction ζ enters through the trivial,
non-tempered representation.** On the modular curve it is the H⁰/H² eigensystem with Satake parameters p^{±½}; in the
Eisenstein constant term the two ξ arguments differ by d = 1, the degree of Haar measure on the unipotent radical. These
are the same offset seen two ways (½ on each side). Weil positivity needs ζ's zeros as the spectrum of a *tempered*
object on the unitary axis σ = ½: in curve language, ζ in the H¹ (numerator) slot rather than the H⁰/H² (pole) slot.
The axis strand found that Weil's zero measure is the d → 0 limit of ratio-phase time delays, so the target can be stated
as a deformation from d = 1 to d = 0 that keeps positivity and Hecke channels.

Kernel-checked instance (glean of AxiomMath/DedekindZetaZeroFree, `glean/g_metaplectic_eisenstein.md`): for the cubic cover
of GL2 over fields containing μ12, the global normalizer is proved to be ζ_F^S(1 + 6s)/ζ_F^S(2 + 6s)
(`GlobalZetaNormalizer.exceptionalNormalizer`, LFunctions/Dedekind/ExceptionalEulerNormalizer.lean). The cover rescales the
parameter (2s to 6s) but the ζ arguments still differ by exactly 1: metaplectic covers keep d = 1. The library also proves
unramified intertwining integrals in closed form, M(−s)M(s) as an explicit c-function, and positive intertwiner eigenvalues
∏(j − 1/3)/(j + 1/3) for the complex principal series at one point (complementary-series unitarity at a single parameter).
Its Eisenstein continuation stops at Re s > −1/6, the unitary axis, with no global functional equation.

Next lead (SPECULATIVE, unexamined): the complementary series of SL2(R) interpolates between the trivial representation
(s = 1) and the tempered axis (s = ½). Whether a complementary-series family of Eisenstein-type periods realises the
shift-d family with Hecke channels, and what its positivity does as d → 0, is the concrete next question.

**Complementary-series step 1 (2026-10-12, draft PR #706, branch axiom/metaplectic-island).** New island
`telperion/examples/axiom_metaplectic` (Lean v4.35.0-rc3, depends on AxiomMath/DedekindZetaZeroFree @ 284348a4). Kernel-checked:
for every 0 < ν < 1 the PGL2(ℂ) standard intertwiner on PrincipalSeries(ν/2) acts on the ℓ-th harmonic K-type by
(‖β‖/2ν)·∏_{j≤ℓ}(j − ν)/(j + ν) > 0 (`Arda.AxiomMetaplectic.compSeries_Ktype_eigenvalues`), generalising the library's ν = 1/3.
27 declarations, standard axioms only, no sorry. This is classical representation theory (complementary-series unitarity for
PGL2(ℂ)), now formal; it does not yet touch Hecke channels or the shift-d family. conjecture1_proved = False.

## 10. Gate 5: the d-ladder (owner, 2026-10-12)

For 0 < d ≤ 1 and σ = (1+d)/2, the ratio ξ((1−d)/2 + it)/ξ(σ + it) = conj ξ(σ+it)/ξ(σ+it) is unimodular with time delay
τ_d(t) = 2 Re ξ'/ξ(σ + it). d = 1 is Eisenstein scattering (geometric, positive); d > 2θ − 1 ≈ 0.75 is positive from Liu's
zero-free half-plane (analytic, no geometry); DH fails below d ≈ 0.62; τ_d/d → −(log Ξ)'' (Laguerre) as d → 0; positivity
for all d > 0 is RH (Lagarias). Target (as first framed; corrected in the gate-5 results below): a geometric structure positive at some d in (0.62, 0.75), which would separate DH and
give a new zero-free half-plane (so at least as hard as improving the zero-free region). Every candidate must also pass the
function-field filter (Q2 addendum): its sign must depend on the positions of Frobenius eigenvalues, not only their number.
Second criterion (e9 session, `[auditor's tree]/bs_template/BS_TEMPLATE_2026-10-12.md`; AI work, not reviewed): a Bombieri-Stepanov
transcription over Z (BS proves RH for curves with no square, from Riemann-Roch on the curve, Frobenius vanishing and
amplification, and passes the positions filter) needs a GLOBAL, scale-filtered Riemann-Roch on the scaling site whose genus
g(x) lies in [Ω(log log log x), log²x/(16π)], with conclusion |ψ(x) − x| ≤ (2g(x) + 1)√x. Littlewood excludes bounded g, hence
Spec Z-bar (Connes-Consani 2205.01391, genus-0-like) and each periodic orbit C_p (1603.03191, genus 1); the union of the C_p
for p ≤ x has genus π(x), far too large, so it cannot be a sum over orbits. The upper end is Schoenfeld's RH bound, inside
which BS amplification (q > (g+1)⁴) is not the obstruction. Numerics cannot decide (Büthe: |ψ − x| ≤ 0.94√x to 10¹⁹).
Lean reference: math-inc/RiemannHypothesisCurves (BS for hyperelliptic curves) has no licence; cite only.
Third criterion, NECESSARY CONDITION ONLY (revised 2026-10-12 after gate 5's genus memo; e9 session, `[auditor's tree]/weighted_genus/WEIGHTED_GENUS_2026-10-12.md`; AI work, not reviewed): the genus must be a
WEIGHTED dimension, not a count. At scale x the truncated explicit formula needs zeros up to height ~√x, and counting them
(~√x log x) makes the bound trivial; the working genus is Schoenfeld's G(T) = Σ_{|γ|≤T} 1/|ρ| = (1/2π) log²(T/2π) − 0.0345
(computed from Odlyzko's first 100k zeros, stable to 1e−3). For L(s, χ): G = (1/π) log f · log T (finite places, linear in
log T, function-field-like) + (1/2π) log²T (the Γ_R density); for ζ the whole window is archimedean. Requirement: a candidate's
H¹ at ∞ has weighted dimension (1/2π) log²(T/2π) + O(1), plus conductor terms at finite places. The Connes-Moscovici prolate
operator (arXiv:2112.05500 Thm 6.1, N(E) ~ (E/2π)(log(E/2π) − 1)) passes the growth test but is a count, hence sign-blind.
Revision: the weighted genus computed from the zeros is circular (the bound uses |x^ρ| = √x, which is RH), so it is a TARGET,
not a genus; only the conductor-vs-Γ_R split and the Connes-Moscovici counting theorem are non-circular, and both are
sign-blind counts. In the second criterion, log²x/(16π) is a SUFFICIENT upper end, not a necessary one: the real line is
subexponential versus exponential genus growth in L (any g = e^{o(L)} would already imply RH).

| strand | question | memo |
|---|---|---|
| numerics | proved range as a theorem; ζ margins m(d, T); exact DH failure d*; scorecard of known results on the ladder | `gate5/g5_dladder_numerics.md` |
| genus window | does the window-restricted Weil form act as a scale-filtered Riemann-Roch with genus in the BS window (archimedean negative index ≈ 4L is linear in L = log x, inside [log log L, L²/16π]; the near-kernel count ≈ 2e^{2L} is outside)? calibrated on curves; DH and positions filter | `gate5/g5_genus_window.md` |
| structures | Rankin-Selberg periods with complementary-series shifts, de Branges / Lax-Phillips at σ < 1, higher-rank constant terms: can d move below 1, or is it quantised? | `gate5/g5_dladder_structures.md` |

### Gate-5 results

**d-ladder numerics** (`gate5/g5_dladder_numerics.md`, code `gate5/num/`).
* PROVED: Re ξ'/ξ(s) = Σ_ρ (σ − β)/|s − ρ|², so no zeros with Re s > θ gives τ_d > 0 for all t when σ > θ (also at σ = θ
  except at ordinates of zeros on that line). Liu's θ = 0.8749571 gives d > 0.7499141. Converse: Re ξ'/ξ > 0 on the OPEN
  half-plane Re s > σ₀ iff no zeros there; positivity on a single line does not imply zero-freeness to its right (the
  negative set near a zero is roughly a disc of diameter 1/c touching Re s = β from the left). So the ladder is a theorem
  only in its "for all d' ≥ d" form, and RH ⇔ τ_d > 0 for every d > 0.
* ζ (COMPUTED, illustrative only; RH is verified to 3·10¹²): on T ≤ 10⁴ the minimum over t is always at t = 0,
  m(d) = 2ξ'/ξ((1+d)/2) ≈ 0.0462·d (from 2 + γ − log 4π = 0.0461914 at d = 1 to Σ 1/γ² = 0.0462100 as d → 0). Off t = 0 the
  minima sit in the largest normalised gaps (correlation −0.996), not at Lehmer pairs. τ_d/d − (−(log Ξ)'') ∝ d².
* **Correction to the framing above.** DH's root number is +1 and the construction carries over. The first-binding DH zero on
  t ≤ 500 is 0.869531 + 240.405i, so d* = 0.739061 (the 85.70i zero binds only for T < 240.4, d* = 0.617). In general
  d* = 2β_max − 1. DH has zeros with Re s > 1 (Saias-Weingartner, listing only), so **over all t DH fails at every d ≤ 1**:
  the global ladder already separates DH at every rung, and the "(0.62, 0.75) window" is not a meaningful intermediate
  target. The honest target is simply: geometric positivity at some d < 0.75 for all t, which is a new zero-free half-plane.
* de Branges (PROVED here): E_h(z) = ξ(½ + h − iz) is Hermite-Biehler exactly when there are no zeros with Re s > ½ + h
  (h = d/2). With Liu's θ, Lagarias's differenced functions have only simple zeros, all on the critical line, for
  h > 0.374957, against Lagarias's unconditional h ≥ ½ (arXiv:math/0601653 abstract checked). Whether this immediate
  corollary of a zero-free half-plane is already in the literature is UNCHECKED.
* Scorecard: Eisenstein d = 1; de la Vallée Poussin and Vinogradov-Korobov only t-dependently below 1; OpenAI 7/8 d > ¾;
  Liu d > 0.7499; Cureton-Thorner d > 1 − 1/3000 for ζ (new only in its uniformity over number fields); RH d → 0.

**Genus window: PARTIAL (memo rewritten after the weighted-genus refocus)** (`gate5/g5_genus_window.md`, code `gate5/genus/`, incl.
`wtrace.py`, `wtrace_ff.py`; float64, cross-checked between both sides of the explicit formula).
* Candidate: D(L, T) = tr(W_L ∘ K_w)/2L, with K_w the Fourier multiplier 1/|t| on 1 ≤ |t| ≤ T compressed to [−L, L], a
  Murray-von Neumann-type dimension per unit of scaling length. Zero side and explicit-formula side agree to within 7e−3 at
  nine (L, T) pairs. For ζ, D − G(T) = 0.0149, 0.0151, 0.0148 at T = 1e2, 1e3, 1e4 (L = 3; G(T) cited from e9). The archimedean
  part alone is G(T) − 0.5366 (constant to 4 digits); poles minus primes is a bounded ~0.55: **all the log² growth is
  archimedean, now confirmed on the window form itself.** DH minus ζ archimedean = (1/π) log 5 · log T + 0.0533 (e9's conductor
  term). On curves the same functional has slope 2g(log q)/π in log T to within 1.5%, counting repeated eigenvalues correctly.
* Truncation height: T is a free parameter (D = G(T) + c(L), c ≈ 0.03-0.015). At the window's own resolution T* = 2πe^{2L},
  D ≈ 2L²/π, 16 times the target L²/(8π), which needs T = √x = e^{L/2}; nothing in the form selects that T.
* Identity: D satisfies Weil's explicit formula exactly; on curves that is Grothendieck-Lefschetz, not Riemann-Roch. The van der
  Geer-Schoof defect (genus 0 exactly) is the finite-place conductor slope and cannot produce the archimedean log².
* Position- and sign-blind: moving DH's off-line zeros onto the line changes D by ≤ 1.1e−5; equal-degree curves get equal
  slopes. D is the mass of the scaling flow's spectral measure; the sign is that measure's positive-definiteness
  (Carathéodory-Toeplitz on curves, Weil/Bochner for ζ), which a trace cannot see. A sign-carrying companion would be
  quadratic, e.g. D⁻ = tr(K^{½} W_L⁻ K^{½})/2L, vanishing for all L iff RH and positive for DH from L ≈ 1.71 (SPECULATIVE, not
  computed; on its face a restatement of Weil's criterion).
* Retained negative results: archimedean index ⌊2Lr₀/π + c⌋ (c = 0.5090) is the degree, linear in L; the near-kernel count
  gives N(T*) ≈ x². Structural point from the first version stands: for ζ, degree and genus grow at the same scale, so ζ never
  gets "beyond g log q"; BS would need a degree separate from the scale, Frobenius vanishing and a fixed-genus tower.

**Continuous-d structures: BARRIER** (`gate5/g5_dladder_structures.md`, code `gate5/struct/`).
* Reformulation (PROVED, elementary): every S_d is unimodular, so unimodularity carries no positivity. Positivity is
  innerness of B_d(w) = ξ(w − d)/ξ(w) on Re w > σ: **E_d Hermite-Biehler ⇔ B_d inner ⇔ ξ ≠ 0 on Re s > σ** (consistent with
  Lagarias, Acta Arith. 120 (2005), abstract read: real zeros of ξ(s+h) ± ξ(s−h) for |h| ≥ ½ unconditionally, all h ≠ 0 under
  RH; so the h > 0.375 corollary above is an immediate instance of his equivalence with Liu's θ). A geometric system means
  a Hilbert space with incoming/outgoing subspaces whose existence is proved without reference to zeros; at d = 1 the modular
  surface does this (self-adjoint Δ ⇒ inner scattering ⇒ ξ ≠ 0 on Re s = 1, the spectral proof of PNT).
* **Theorem Q (quantisation):** for degenerate data on any split group, the constant term on the unitary axis reduces to strings
  ξ(cs + a)/ξ(cs + 1 − a) with a ∈ ½Z, a ≤ 0, so d = 1 − 2a ∈ Z≥1. The "+1" is the Haar degree; half-integrality, symmetry and
  a ≤ 0 come from sl₂ weights. PROVED for degenerate data on split groups and GL_n residual data (Moeglin-Waldspurger);
  CONJECTURED in general (would follow from Arthur); covers with non-uniform n_α unchecked. COMPUTED exactly for 56 cases
  (every maximal parabolic of A1-A6, B2, B3, C3, D4, G2, plus Kazhdan-Patterson 3-fold covers): all integer d, every rank-one
  sub-ratio has shift exactly 1.
* Rankin-Selberg: ∫ E(½+a)E(½+b)E(s) = ∏Λ(s ± a ± b)/(Λ(2s)Λ(1+2a)Λ(1+2b)); on the spectral axis the shifts enter only as
  moduli, so the phase stays at d = 1 (time delay matches 2 Re Λ'/Λ(1+2it) to 1e−13).
* Continuous d exists only without positivity: Φ_κ = φ(½+κ+it)φ(½−κ+it) is unimodular and reads ξ'/ξ on the line 1 − 2κ, so
  d = 1 − 4κ ∈ (−1, 1), but it is built on non-unitary representations; its only invariant form has split signature (Krein
  space). ζ positive at d = 0.6, 0.2 (Lagarias on that line), negative at d = −0.2; DH negative at d = 0.6 and 0.2.
* Complementary series: unitary only on a real segment, meeting any vertical spectral line in one point; PR #706's PGL2(ℂ)
  positivity is on that segment only. de Branges / abstract Lax-Phillips at d < 1 exist iff ξ is zero-free right of
  (1+d)/2: they encode θ, they do not produce it.
* Why d is pinned: invariant operators are polynomials in Δ (reparametrisation only); weights, nebentypus, Hecke channels
  change gamma factors only; covers rescale but keep shift 1; dimension gives dim N; a weighted unipotent measure
  |x|^{d−1}dx gives shift d but is not N(Q)-invariant.
* DH falls out of every geometric mechanism at construction time (no unramified computation), never through a sign at d < 1.
* SPECULATIVE escape: a "unipotent radical" of non-integral Haar degree, or an Arthur-type SL₂ with non-integral weights,
  keeping a definite form and N(Q)-periodicity; concretely, a Hecke-stable, finite-codimension positive subspace of the Krein
  space of Φ_κ (Pontryagin-space Lax-Phillips exist in general; applicability unchecked).
* Gap closed by the e9 session (`[auditor's tree]/krein_filter/KREIN_POSITIONS_FILTER_2026-10-12.md`; AI work, not reviewed; positions
  filter only): (1) the Krein swap form is defined from the representations alone, signature (n(n+1)/2, n(n−1)/2) for every
  curve and fake: eigenvalue-blind, fails the filter. (2) The delay sees positions, but its sign on ONE line is weaker than
  zero-freeness: fakes with zeros right of the line keep positive delay until the zero is within ~0.05-0.1 of it (q = 3,
  κ = 0.2: min delay +23.3, +18.1, +6.1, −18.5, −168 at zero real part 0.75, 0.68, 0.64, 0.62, 0.605). So "positive iff
  zero-free right of 1 − 2κ" in §1.3 / Verdict 2 must read "if". (3) Negative squares of the B_d Schur kernel = number of
  zeros right of σ (Krein-Langer; exact in all 30 cases). Over F_q(T) ξ is periodic in t, so the index is 0 or ∞: finite
  codimension forces codimension 0 (RH on that line); the Pontryagin relaxation buys nothing. For ζ a finite index would mean
  finitely many zeros right of σ, open for every σ < 1. Hecke stability not computed. **The speculative Pontryagin escape is
  closed.**
* e9 addendum (same memo, `k3_dh_delay.py`; AI work, not reviewed): (a) over Q, "if, not iff" confirmed. For DH's zero
  0.8085 + 85.70i the minimum delay near the zero is −111.4, −20.1, −3.51, −0.62 at line distances 0.009, 0.039, 0.109, 0.159,
  then +0.96, +1.70 at 0.209, 0.259 (lines 0.60, 0.55): positive delay with an off-line zero to the right, flip at about
  0.19. CONJECTURED: the flip sits at ~1/log(qt), the classical zero-free width, so the single-line delay certifies nothing
  beyond the classical region shape. (b) Hecke stability imposes no constraint: Hecke operators act as spectral multipliers,
  the Krein-Langer negative subspace (kernels at zeros right of σ) is invariant under their adjoints, so any finite-codimension
  positive subspace is automatically Hecke-stable and carries only the count (proved for bounded symbols; formal for the
  actual unbounded Hecke symbols, domains unchecked). **The gate-5 Krein family is closed on all four items.**
* Structures memo updated (§4b; `gate5/struct/s3_funcfield_filter.py`): its own function-field test on a genus-2 curve over F₅
  against a same-degree fake with one eigenvalue quadruple moved off the circle. Constant terms (+1.89 vs +1.63) and
  Rankin-Selberg (|ξ_C|² only) are position-blind; the Krein family (+3.59 vs −13.08) and the de Branges Gram (+0.095 vs −0.121)
  see positions only because they are the bound itself; only Weil's Frobenius-graph Toeplitz form is the source (PSD for the
  curve, −8.8e5 for the fake). CONJECTURED, unchecked: the de Branges forms tend to Weil's Toeplitz form as d → 0, so the
  family has the right shape and lacks exactly a positivity source on the Frobenius/scaling graph. DH language corrected
  (d* = 0.739 on t ≤ 500; fails every d ≤ 1 over all t); "iff" for the Krein delay corrected to "if". Verdict BARRIER stands.

### Gate-5 synthesis (session 23, 2026-10-12)

The d-ladder makes the gate-4 barrier quantitative and the genus strand locates it.
1. **Geometry is quantised.** Every automorphic constant term gives integer shifts d ≥ 1 (Theorem Q; kernel-checked case for the
   cubic cover). Continuous shifts appear only in indefinite (Krein) forms. Positive structures at d < 1 (de Branges,
   Lax-Phillips) exist exactly when the zero-free half-plane already holds, so they cannot supply it.
2. **The analytic methods stop at d ≈ 0.75** (Liu/OpenAI), with no geometry. A geometric system at any d < 0.75, for all t,
   would be a new zero-free half-plane.
3. **The genus is archimedean and moves with the scale.** On the window form, all log² growth of the weighted genus is
   archimedean; for ζ degree and genus grow together, so the curve regime "beyond g log q" never arrives; trace-type
   dimensions are sign-blind, the sign being positive-definiteness of the scaling flow's spectral measure.
4. **DH is not the discriminating test on the ladder:** it has zeros right of Re s = 1, so it fails every rung, and every
   geometric mechanism excludes it at construction time.

What new mathematics must provide, stated as sharply as gates 1-5 allow: a definite Hermitian structure on an infinite-rank
space carrying the scaling flow, whose time delay is τ_d for non-integral d (equivalently a unipotent-type object of
non-integral Haar degree), Hecke-stable, whose existence is proved without reference to zeros; it must pass the positions
filter, and its degree must be separable from the scale. Nothing in reductive groups, their covers, Eisenstein series,
Rankin-Selberg periods, complementary series, de Branges spaces or Lax-Phillips systems has these properties.

## 11. Gate 6: transporting Weil's proof (at the owner's request to go deeper, 2026-10-12)

Every gate converged on one fact: over F_q the sign comes from the Frobenius-graph form (Hodge index on C×C), and the
de Branges family conjecturally degenerates into it as d → 0; the number-field counterpart lacks only a positivity source.
Gate 6 makes that exact and asks for the first step of Weil's proof that fails over Q, and whether it is smaller than RH.

| strand | question | memo |
|---|---|---|
| function-field dictionary | NS span of {f₁, f₂, Δ, Γ_{F^n}}: rank, signature, fibres = pole terms?; Castelnuovo-Severi = Toeplitz positivity on the primitive part; de Branges Gram → Weil form as σ → ½ (exact scaling); finite NS rank ⟺ exact kernel beyond g log q | `gate6/g6_ff_dictionary.md` |
| zeta bridge | σ → ½ limit of the de Branges kernel of ξ(σ − iz) vs the Weil form (engine); DH; any monotone flow in h that preserves positivity (relation to de Bruijn-Newman) | `gate6/g6_zeta_bridge.md` |
| transport | Weil's proof in ~10 steps, each AVAILABLE / CONDITIONAL / MISSING over Q; the first failing step; is it Weil's criterion or a smaller independent statement? | `gate6/g6_transport.md` |

### Gate-6 results

**Function-field dictionary** (`gate6/g6_ff_dictionary.md`, code `gate6/ffdict/`; 20 point-counted curves, genus 1-4,
q = 2, 3, 5, 7, supersingular and ordinary, plus fakes and DH1-3).
* **The restricted Weil form IS minus the primitive Frobenius-graph intersection form** (PROVED, checked exactly):
  Γ_m·Γ_n = q^{min(m,n)} N_{|m−n|}; on the primitive part, scaled by q^{−|n|/2}, the Gram matrix is exactly −T[m,n], so
  W_L = −ℓ × primitive Gram, fibre by fibre. Rank 2 + r (r distinct Frobenius eigenvalues), signature (1, rank − 1); each fake
  gains one positive direction per off-line zero pair.
* Fibre classes are the pole terms fibre by fibre (summing over lifts of the poles); D² is primes minus the genus term;
  Δ² = 2 − 2g is the genus term; Lefschetz is the explicit formula (direct zero sum matches to ≤ 1e−8).
* Castelnuovo-Severi is Weil positivity: for D = Σ aₙΓₙ, D² − 2d₁d₂ = −bᵀTb with bₙ = aₙq^{|n|/2} (6000 random divisors, 0
  violations; fakes fail with explicit divisors).
* **The sign comes from one ingredient: ampleness of f₁ + f₂, carried through Riemann-Roch on the surface.** The product
  fibration only decides which part is "pole" and which "zero"; finiteness of NS gives the exact kernel, not the sign. An
  on-circle fake with N₁ < 0 passes Hodge index and fails only effectivity. (This matches the transport memo's missing half.)
* de Branges conjecture holds only in a weakened form. PROVED (to 1e−15): the phase Gram (time delay τ_d) equals W_L
  multiplied entrywise by the Abel kernel q^{−d|m−n|/2}, with no rescaling, while no zero lies right of σ; by Schur's product
  theorem Hodge index implies ladder positivity, not the reverse. The d → 0 limit keeps only on-line zeros (equals Weil's form
  exactly under RH; for fakes it is PSD with the negative eigenvalue shrinking like d), so the limit carries no sign. The
  |E|⁻² de Branges Gram fails the positions filter.
* Finite rank ⟺ exact kernel ⟺ window threshold (PROVED): the Cayley-Hamilton divisor Σ QₙΓₙ is numerically
  q^g h f₁ + h f₂ (h = #J(F_q)). Correction to exp 1: the threshold is L > rℓ/2, equal to g log q only when r = 2g. Finite rank
  is position-blind (fakes have it too).

**Transport of Weil's proof** (`gate6/g6_transport.md`, `gate6/transport/cs_span_check.py`).
* Steps 0-4 carry over on V = span of the scaling graphs D(f) and the two fibres, with the pairing defined from the explicit
  formula (Connes: ½D(f)·D(f) = s(f, f)): fibres = pole terms (signature (1,1)); graph·diagonal = trace formula with geometric
  local terms; graph·graph from the composition law. Exception: Δ² = 2 − dim H¹ = −∞, available only regularised.
* Step 1b (intersection theory on a square of Spec Z) MISSING (Connes 1509.05576 §4.3.2, verbatim), used only inside step 6.
  Step 5 (finite NS rank) FAILS (V/≡ has infinite rank) but is not load-bearing; it is the genus-scale obstruction restated.
* **First load-bearing failure: step 6, the Hodge index / Castelnuovo-Severi.** Lemma A (PROVED, elementary): on V the Hodge
  index on the primitive part, Castelnuovo-Severi, Connes's criterion (17) and RH are equivalent (curve check: the CS form
  on Γ₀..Γ₁₂ for the genus-2 curve over F₅ equals Weil's Toeplitz form to 1e−12; PSD for the curve, λ_min = −1.5e3 for a
  fake). Lemma B (PROVED, elementary): any abstract Riemann-Roch inequality on V is equivalent to RH (under RH a trivial
  dimension function satisfies it), so H⁰ must come from a constructed square.
* It decomposes non-circularly through Connes's §2.3 facts. Available half: fibres, plus "effective ⇒ positive degree" on the
  graph cone (positive local weights at every place); this is where the Euler product sits, and DH fails it at
  construction time. Missing half: "sections ⇒ effective" and Riemann-Roch on the square.
* **Conjecture RR-□ (CONJECTURED as a sufficient target; SPECULATIVE as to existence):** a ringed topos X built without
  reference to the zeros, with (a) divisors Div(X) ⊃ V, principal divisors, degree maps restricting to the pole terms, and
  section spaces H⁰(O(D)) with type II dimensions depending only on D mod Prin; (b) Dim H⁰(D) > 0 ⇒ D ≡ effective E with
  E·(f₁ + f₂) > 0 or E principal; (c) Prin(X) ∩ V in the numerical kernel of s; (d) a Riemann-Roch INDEX IDENTITY
  χ(nD) = ½n²D·D − ½n D·K_L + χ_L per window with Serre duality. Then RH (PROVED implication). (d) is an identity of the same
  logical type as the explicit formula; the whole sign comes from Dim H¹ ≥ 0. Not known to be weaker than RH. This is a
  sharpened, modular form of Connes's programme (1509.05576), not a new programme.
* **The genus obstruction does not block (d)**: Grothendieck's argument sends n → ∞ at a fixed window, so n is a degree
  independent of the scale; any finite window genus enters only at O(n), O(1). The two-class route (steps 7-8) and the
  Bombieri-Stepanov route are blocked; the surface route is not.
* Evidence for (b)-(c): positive local multiplicities at every place; the unconditional numerical kernel W(Φ ∗ φ) = 0 as a
  candidate Prin(X) ∩ V (analogue of P(F) = 0). New cheap filter (PROVED, elementary): Bost's theta invariant
  h⁰_θ = log Σ e^{−π‖v‖²} never vanishes, so theta-type dimensions cannot serve as H⁰ in (a)-(b); integer/type II curve-level
  H⁰ on Spec Z-bar does vanish in negative degree, as needed. Against (d): no square of Spec Z carries principal divisors or
  section spaces (CC square of the arithmetic site, Haran, Durov, Borger); Theorem Q; Deninger 2204.02714 (no real-coefficient
  Weil cohomology, so the Hⁱ must be Hermitian/infinite-dimensional); Krein-Langer; every computed dimension is a trace.

**Zeta bridge** (`gate6/g6_zeta_bridge.md`, code `gate6/zbridge/`).
* Main identity (PROVED, elementary): the de Branges phase form M_h(g) = (1/2π)∫|ĝ|²τ_h equals Weil's form on the damped test
  function f·e^{−h|u|}, minus an explicit term from zeros with β > ½ + h (empty unconditionally for h > 0.375, for every h > 0
  under RH); poles are damped the same way. Zero-free, prime-free quadrature check agrees to 7e−6 to 5e−5 at T = 400.
* Normalisation: M_h → Σ_{β=½}|ĝ(γ)|² with no rescaling; K_h/h → K₀ = (1/π)·Bezoutian(Ξ, Ξ') with error O(h²) (40 digits),
  diagonal Ξ²·(−(log Ξ)''). The edge of the normalised family is the ON-LINE zero measure (≥ 0 for ζ and DH alike); Weil's
  indefinite structure survives only in the Bezoutian limit, where ⟨f,f⟩₀ = W(g_f ∗ g̃_f) and K₀ ≥ 0 ⇔ RH.
* ζ numerics: ‖M_h − W‖ ≈ c_L h (c_L = 0.38, 2.19, 4.9 at L = 0.5, 1, 1.5); bottom eigenvalue ≈ τ_h(0) ≈ 0.0924h, strictly
  increasing in h, but the form is not monotone (dM/dh has 23-29 negative eigenvalues of 64); W's near-kernel is invisible
  at every h ≥ 0.001.
* DH: damped Weil and DH de Branges forms are positive for every h in [0.001, 1] at L ≤ 1.75 (bottom ≈ 0.4h); Weil's failure
  at L = 1.75 exists only at h = 0 (1e−20 scale, through off-line zeros). The de Branges forms fail at size O(h) through dips
  near off-line zeros that need L ≳ 10 to resolve (not attempted).
* No downward flow: the h-family is a rigid translation of the zero set (nothing moves, zeros do not attract); its only
  monotonicity runs upward in h, which is the zero-free half-plane. The one flow that pushes positivity downward is de Bruijn's
  heat flow, h*(t)² ≤ h*(0)² − t/2, giving Λ ≤ (2θ − 1)²/2 = 0.2812 (already on main); Rodgers-Tao (Λ ≥ 0) means it cannot be
  run backwards with slack. Restatement, not a missing source. Prediction for curves (CONJECTURED) agrees with g6-ffdict: the
  normalised edge drops off-circle eigenvalues, so the d → 0 limit carries no sign.

### Gate-6 synthesis (session 23, 2026-10-12)

1. **On curves the dictionary is exact** (g6-ffdict): our restricted Weil form is minus the primitive Frobenius-graph
   intersection form; fibres are the pole terms; the sign comes from ONE ingredient, ampleness of f₁ + f₂ carried through
   Riemann-Roch on the surface.
2. **Over Q, Weil's proof first fails at the Hodge index** (g6-transport), which on the graph span is Weil's criterion
   (Lemma A), as is any abstract Riemann-Roch inequality there (Lemma B). It decomposes into an available half (fibres;
   effective ⇒ positive degree, where the Euler product sits and DH fails) and a missing Riemann-Roch index identity on a
   constructed square: **Conjecture RR-□**, a sharpened form of Connes's programme, not known to be weaker than RH. The genus
   obstruction of gate 5 does not block it.
3. **Every analytic family we can write down is downstream of the sign** (g6-ffdict, g6-zetabridge): de Branges and ladder
   positivity follow from the Hodge index (Schur product), their d → 0 edges see only on-line zeros, and the only downward
   flow is de Bruijn's heat flow, already used for Λ ≤ 0.2812.
So the missing statement is now sharp: a square of Spec Z with divisors, principal divisors, section spaces with type II
dimensions, "sections ⇒ effective", and a Riemann-Roch index identity whose leading term is Weil's form. The e9 session is
stating this as a typed Lean proposition (owner-approved design; not pushed).

**RR-□ in Lean, with a correction (e9 session; MERGED to Arda main as PR #711, merge f9b35d7e2, CI 120/120 green: `telperion/examples/weil_form_enclosure/lean/RRSquare*.lean` + `AxiomGuardRRSquare.lean`, write-ups `telperion/research/rr_square/`; originally `[auditor's tree]/rr_square/lean/`, Lean/Mathlib v4.32.0, WeilFormDefs verbatim
sha 55e342c4; memo `[auditor's tree]/rr_square/RR_SQUARE_STATEMENT_2026-10-12.md`; 12 theorems, standard axioms only, no sorry;
AI work, not reviewed; not pushed to Arda).**
* `RRSquare.hodge_index`: degree maps, effectivity, compatibility, the Riemann-Roch index identity with Serre duality and
  h¹ ≥ 0, PLUS a degree bound h⁰(X) ≤ β(deg X), imply the Hodge index on the primitive part.
* **Gap in g6_transport §4, found by `countermodel`:** without the degree bound, axioms (a)-(d) at the dimension level have a
  model on R³ (hyperbolic plane plus a positive direction) violating the Hodge index. The derivation skipped the branch where
  the n² growth sits in h⁰(K − nD), whose degree is fixed at deg K, so (b) gives no contradiction. Fix: a degree bound (true
  on C × C) or "no zero divisors" (h⁰(A) > 0 ⇒ h⁰(B) ≤ h⁰(A + B)); (a) has H⁰·H⁰ ⊂ H⁰ but not injectivity, and zero
  multiplication satisfies it. **Real tension: Hilbert modules over a II₁ factor have zero divisors**, so the type II
  dimensions proposed in (a) do not supply the clause for free. Conjecture RR-□ is corrected to include it.
* `collapse`: with Div = V the bounded axioms are satisfiable iff the Hodge index holds, so no bare existence statement can be
  the target; it must be a construction (Lemma B, kernel-checked).
* Function-field instances: the genus-2 curve over F₅ has an exact SOS Hodge certificate on span{f₁, f₂, Γ₀..Γ₄} and a model;
  the off-circle fake FK2 has an explicit violating vector and no model; the on-circle fake FK3 (N₁ = −1, Γ₀·Γ₁ = −1) ALSO has
  a model, so graph effectivity is invisible to the axioms and needs its own axiom.
* `weil_positive_of_rr`: the axioms give 0 ≤ Re weilForm(autocorr g) for every pole-free test in the window, stated with Arda's
  WeilExplicit/WeilForm definitions.
* Precision (e9 review of the report): the kernel check covers "RR-□ on a window ⇒ Weil positivity for pole-free tests in that
  window" (`weil_positive_of_rr`); the passage from all windows to RH (Lemma A plus Weil's criterion) is on paper, not in the
  island. The sign comes from h¹ ≥ 0 TOGETHER WITH the degree bound (or no zero divisors), not from h¹ ≥ 0 alone.
* **Correction to the "type II tension" (e9 addendum to RR_SQUARE_STATEMENT; AI work, not reviewed).** New Lean
  `RRSquare.hodge_index_of_domain` (island now 13 theorems, standard axioms): no zero divisors ALONE (h⁰X > 0 ⇒ h⁰Y ≤ h⁰(X+Y))
  gives the Hodge index, with no degree bound. Connes-Consani's periodic orbit C_p (1603.03191 §5) passes all three checks:
  vanishing in negative degree (Lemma 5.13(i)); the degree bound Dim_R H⁰(D) = max(deg D, 0) (Thm 5.17); and no zero divisors
  (sections are R_max-valued, the product is pointwise sum; ξ ↦ ξ + g is R_max-linear, injective, an isometry for the sup
  metric and filtration-compatible once ‖g‖_p ≤ pⁿ (Prop 5.15(ii)); monotonicity of covering dimension on subspaces of
  separable metric spaces, Engelking, FROM MEMORY). The zero-divisor tension applies to Hilbert-module (II₁) realisations,
  NOT to CC's Dim_R (a normalised covering dimension of filtered R_max-function modules over a cancellative semifield). In
  characteristic one the domain property is automatic for any construction of that kind, a square included; the degree
  bound on a square would not be automatic but is no longer needed. Shown on C_p (a curve-type object), not on a square.
* Narrowed open content in characteristic one: a square with R_max-function sections; a Riemann-Roch index identity plus
  Serre duality with Weil's form as leading term; graph-cone effectivity (the Euler product); compatibility. The sign then
  comes from h¹ ≥ 0 plus the automatic domain property.
* Engelking pinned (e9): Dimension Theory (1978) Thm 1.1.2 (subspace theorem, ind M ≤ ind X for regular X) and Thm 1.7.7
  (ind = Ind = dim for separable metric spaces); H⁰(D)^ρ sits in C([1, p]) with the sup metric, which is separable, so the
  monotonicity step in the C_p check is closed.

**Tropical squares (e9 session, `[auditor's tree]/tropical/TROPICAL_SQUARE_2026-10-12.md`; AI work, not reviewed).**
* Proved in dimension 2: Cartwright arXiv:1506.02023 Thm 1.1, a tropical Hodge index (NS ⊗ Q nondegenerate, at most one
  positive eigenvalue) for tropical surfaces locally connected through codimension 1, WITH NO Riemann-Roch. Surface RR is
  still Cartwright's Conjecture 3.6 (arXiv:1511.00650). Sumi arXiv:1809.10987 Cor 48: h⁰(D) + h⁰(−D) ≥ D²/2 for tropical
  abelian surfaces, with h⁰ a polyhedral (topological) dimension of the kind CC normalise. So Connes's "curve-only" remark
  holds for a Riemann-Roch theorem but is out of date for the Hodge index.
* Mechanism (Cartwright Lemma 4.5): local-to-global real linear algebra. The form is block diagonal over vertex stars, each
  with exactly ONE positive eigenvalue; the n hat functions are principal with one relation (sum = 1), giving n − 1
  hyperbolic pairs, so at most one positive direction globally. Adelic template **TROP-□**: places as vertices, the product
  formula as the single relation. It would BYPASS the Riemann-Roch half of RR-□.
* First test (CORRECTED orientation, e9 memo's new section; fractions re-checked here): with B = −(Weil form), the local forms are
  B_p = +W_p and B_∞ = −(archimedean term). B_p is positive where cos θ > p^{−½}, a fraction arccos(p^{−½})/π of the circle
  (0.25, 0.30, 0.35, 0.38, 0.47 at p = 2, 3, 5, 7, 101); the symbol is periodic in t, so each prime has infinitely many positive
  directions even on one window. B_∞ is positive only where Re ψ(¼ + ir/2) < log π, i.e. |r| < r₀ = 6.289836: about 2Lr₀/π
  directions per window, finite but growing (gate 3's count; gate 5's "degree"). So **infinity is the place closest to a
  Cartwright star** (consistent with gate 3's positive transverse weight plus one diagonal constant), but no place has exactly
  one positive direction, and the primes are worse than infinity because of periodicity. One-positive-direction local stars
  would have to come from the geometry of the scaling site (circularity guard applies).
* ζ-specific obstructions: finite NS rank vs growing window rank (a tower or infinite complex is needed); CC's H_p slopes are
  non-integral (probably not fatal); circularity.

## 12. Gate 7: short windows as Cartwright stars (2026-10-12, "take the next step")

TROP-□ fails with places as stars. Test instead short windows of the scaling line as stars: on a window of length ≤ ~½ the full
Weil form is positive except for about one pole direction, so B = −W has exactly one positive direction there, Cartwright's
star condition. The obstruction is non-locality (prime shifts log p, archimedean tail). Agent g7-stars measures the star
condition per cell, the cross-cell coupling against Gershgorin/Schur-complement needs, the "hat divisor" defect (are the
per-cell pole directions numerically principal?), and the DH control. Memo: `gate7/g7_local_stars.md`. e9 notified (TROP-□
is its line).

**Gate-7 result: REDUCES, with one robust partial step** (`gate7/g7_local_stars.md`, code `gate7/stars/`).
* Orientation (PROVED): with poles included the Weil form is positive definite on every short cell; the right analogue of the
  intersection form is B = −W_nopole = P − W_full, with the pole form P (signature (1,1)) in the role of 2(D·H)(D·V). Then
  every ζ cell up to length 1 has exactly one positive direction (COMPUTED, identical at 192 and 384 bits); cells of length
  π/r₀ ≈ 0.4995 carry one each of the ≈ 2Lr₀/π archimedean positive directions.
* Stars are all one form (PROVED; the form depends only on the autocorrelation), so all content is in the cross blocks.
* **The coupling is the zero measure** (PROVED from the explicit formula; checked to 1e−9 against 300 zeros):
  T(d) = ℓ Σ_γ φ̂_a(γℓ) conj φ̂_b(γℓ) e^{iγd}. The global matrix is block Toeplitz with the weighted zero measure as symbol;
  cross blocks do not decay (norms 0.6-1.0 out to d = 3.75); pole and prime terms grow like e^{d/2} and cancel in mean (PNT).
* Perturbative bounds fail: block Gershgorin closes to total window ~0.2, Weyl ‖E‖ < 1 to ~0.6 (KWin2 already gives 1); the
  two-cell Schur test is exactly Weil positivity (‖E‖ = 1 − 3.2e−6 at total length 1); bounds reach further for DH than for ζ.
* No local hat can be principal (PROVED, elementary): the defect is at least λ_min on the hat's window (measured 0.07-0.8 vs
  ‖W‖ = 4.3); the globally near-isotropic directions are gate 3's truncated-Φ ladder, spread over 2-4 cells.
* **Main positive finding (COMPUTED):** with one hat per cell, the global B on the hat span has signature (+1, −(n−1)) where the
  block-diagonal form has (+n, 0), with margins 0.02-3 at L = 1, 1.5, 2. Cartwright's count n − (n−1) = 1 is realised, by the
  PRIME CROSS TERMS rather than by principality; with archimedean terms alone it stalls at 4 and 8 (≈ 2Lr₀/π). The remaining
  half, B ≤ 0 on the B-orthogonal complement of the hats, is Weil verbatim, with margins −2e−14, −7e−22, −8e−26 at L = 1, 1.5, 2.
* DH: stars fine (no poles, hence no hats or relation); its L = 2 failure sits entirely in prime cross terms at separations
  ≥ 1.25 (cells +4.17, cross −4.93), probe peaked at r = 84.6 near its off-line zero 85.7.
* Lift (e9's formulation): not measured as a dimension. Without a locality requirement any form with k positive directions
  lifts trivially (diagonalise, one block per direction), so the question is meaningful only for local blocks; then, since
  the coupling is the non-decaying zero-measure transform, local blocks would have to encode the zero sum at every distance.
  What a scaling-site geometry must supply (CONJECTURED necessary): a Cartier-type space Ũ ↠ test functions with the n − 1
  hats in the kernel; local forms with W∘π = −⊕M_v; one positive direction per block; a mechanism failing for DH in the
  prime coupling. A natural candidate makes u and u + log p adjacent (prime shifts as edges).
* e9 agrees on the lift correction (the formulation has content only with local blocks; the non-decaying zero-measure coupling
  is why local blocks fail on the plain line). Its reading of the agent's candidate: a complex with the scaling line as
  vertices and the prime shifts, i.e. the Frobenius correspondences Ψ(p), as edges is a combinatorial shadow of CC's
  arithmetic-site square, with infinite valence at every vertex (one edge per prime). **Next check (started 2026-10-13 on the owner's approval; agent g7-edges, memo `gate7/g7_prime_edge_complex.md`):**
  does the star form at u (the local terms touching u, truncated to the window) have exactly one positive direction, and do
  the star contributions sum to W with no residual coupling? If the per-star count fails, the per-place symbol computation
  suggests it fails through the periodic prime symbols.

**Prime-edge complex: REDUCES TO WEIL** (`gate7/g7_prime_edge_complex.md`, code `gate7/edges/`; cross-checked against e9's
independent preliminary run `[auditor's tree]/stars/s1_stars.py`).
* Stars pass only at one degree of freedom per vertex (PROVED by a rank argument; COMPUTED): half-edge and Laplacian stars then
  have exactly one positive direction, which explains e9's narrow-bump result. With an N-dimensional profile per vertex,
  half-edge stars have exactly N ([[A, C], [Cᵀ, 0]] has rank C ≤ pos ≤ N), other rules 4-17.
* The overcount is structural, not from the periodic prime symbols (ablation): p = 2 edges alone give N; archimedean edges alone
  give N. DH's Laplacian stars are BETTER than ζ's (exactly one each at L = 1): stars are blind to RH.
* The residual is the archimedean tail (confirms e9): zero at h ≥ ½ (complete complex); as h → 0 it tends to the whole
  archimedean cross kernel (‖R‖/‖arch cross‖ = 0.57, 0.84, 0.93 at h = ¼, ⅛, 1/16); the band |u − v| < log 2 − h never carries a
  prime edge. Dropping it moves the global count from 1 to 3-19 (half) or 13-111 (Laplacian). The pole form drops out of B.
* No principal relations: pos(⊕M) = pos(B) + pos(Q|U⊥) + dim(U ∩ U⊥); relations needed Σ k_j − 1 (nN − 1 under half); principal
  relations in the test space: 0 (256 bits), at most 2 whenever W_full > 0 (PROVED). Float64 "isotropic" directions are Weil's
  near-kernel (eigenvalues to 7.7e−26). So all Σ k_j − 1 relations must be non-isotropic positive directions of Q on U⊥, and
  saying there are exactly that many is pos(B) = 1, i.e. Weil positivity on the window (Bombieri's form).
* DH's failure is invisible locally: pos(B_DH) = 2 at L = 2 (one fewer relation out of ~190). Only local asymmetry: DH's signed
  b(n) make its prime graph signed (frustrated?), ζ's Λ(n) ≥ 0 unsigned; not computed.
* A refinement would need (CONJECTURED): rank-one Frobenius edges (point vertices); an enlargement with ~one hat per vertex in
  the kernel; a local home for the archimedean tail (thick vertices of length ≥ log 2 remove the short-range residual but bring
  back N > 1); a finite-rank prime block per star (band-limited profiles, untested); a local mechanism failing for DH.

* Cross-check of e9's run (memo §6, `edges/e9_crosscheck.py`, `rstars.py`): s1_stars.py reproduces exactly (pos(B) = 1, every
  star k = 1, residual 93 → 69 vs ‖B‖ = 126); e9's conditioning caveat is real at ε = 0.15 (rank 8 of 31, threshold-dependent
  count) but the count is robust at ε = 0.05. "Per-star = 1" is VACUOUS at one degree of freedom (any matrix, by rank; an
  isolated vertex has k = 0). Residual coupling failing: confirmed in both models (a 1.5% residual still moves the count from 1
  to 21 at h = ⅛). **"Mostly archimedean" REFUTED as stated for e9's S = {2, 3} lattice:** residual by term at R = 0 is
  archimedean 18.3, primes in S 6.2, primes outside S 76.4; at R = 3: 0.9, 1.5, 67.6. e9 accepts the correction; mechanism: at test-function
  width ~0.07, lattice ratios 2^a3^b sit within one width of other prime powers (e.g. 16/3 vs 5), so primes ≥ 5 leak into the
  residual through Gaussian overlap. e9's preliminary is labelled corrected on this point. Only when every prime is an edge is the
  residual purely archimedean (then it shrinks with R but stays load-bearing). Prime-only, arch-only and combined stars all
  give k = 1 at N = 1 and k = N at N > 1: the count is set by vertex dimension, not by which term supplies the edges.

**Gate-7 synthesis.** The Cartwright route, tried with places, short windows and the prime-edge complex, reduces to Weil's
criterion each time. Local one-positive-direction pieces exist cheaply, and are blind to RH (DH's are as good or better). The
content sits in the non-local coupling (the zero measure; at short range the archimedean tail once every prime is an edge, and the omitted primes otherwise) and in the relations, which
cannot be principal in the test space. One untested local asymmetry remains: signed (DH) versus unsigned (ζ) prime graphs.

**"RR-□ on every window ⇒ RH" kernel-checked and MERGED to Arda main (e9 session, PR #712, merge ed3ae9349, 2026-10-13;
rvm_bridge PFConverseA/B/C.lean, ~1,413 lines; AI work, not independently reviewed).** Checked here: no sorry or axiom in the
four changed Lean files; statements read. `RvMBridgePF.weil_positivity_poleFree_implies_rh`: Weil positivity on pole-free tests
(paperFT g (±i/2) = 0) ⇒ Mathlib's RiemannHypothesis (Lemma A direction, now in Lean). Route: the tests g_n'' − g_n/4 are
exactly pole-free; their Hermitian transforms tend to (z² + ¼)² × Gaussian; weighted dominance with weight (ρ(1 − ρ))².
`rh_of_rr_windows`: a family of `RRWindow`s (RR-□ axioms in either the degree-bound or the no-zero-divisor form, with
B(v, v) = −c Re weilForm(autocorr(τv)) and pole-free ⇒ degree 0) covering all pole-free tests implies RH. Weil positivity per
window is DERIVED from the axioms via `hodge_index` / `hodge_index_of_domain` (checked: `RRWindow.weil_positive` is a theorem,
not a field). Supersedes "the passage from windows to RH is on paper". By `collapse`, such windows exist trivially
under RH, so the open content is unchanged: the construction.

**Signed-graph frustration: EQUIVALENT TO Λ ≥ 0 (classical, edge of strip only)** (`gate7/g7_frustration.md`, code
`gate7/frustration/`; test class of degree < 16, so DH's 6e−30 failure at L ≈ 1.713 is below resolution and cited from gate 3).
* Exact cycles (PROVED): in u ~ u + log n a cycle closes exactly at multiplicative relations (2·2 = 4); completely multiplicative
  signs make every cycle balanced (ζ, χ₋₄, χ₅, random multiplicative signs). DH is frustrated from L = log 2 (b(2) > 0, b(4) < 0).
  Degree-2 L-functions are frustrated too (triangle p·p = p² has sign sgn(a_p²/p − 2)); the elliptic curve 11a, which satisfies
  GRH, has a weighted unbalanced-triangle density comparable to DH's (0.54 vs 0.75 at L = 2).
* Cell-graph frustration index (exact MILP) separates nothing (L = 2: χ₄ 80, χ₅ 106, 11a 92, DH 110; χ₄, χ₅ are exactly balanced,
  so it measures discretisation); DH's rises smoothly with no feature at its failure points.
* Exact decomposition (PROVED): W = W_arch − M + Lap_γ, M a sign-independent diagonal mass, Lap_γ ≥ 0 the signed (gain-graph)
  Laplacian. W cannot tell balanced-signed from frustrated: W_arch is not switching-invariant, and no nontrivial measurable ±1
  switching exists on the line (it would need two incommensurable periods).
* Positivity does not track balance (COMPUTED): ζ, χ₋₄, χ₅, 11a positive to L = 2; DH first fails at L = 1.9 in this class; DH with
  |b(n)| fails at L = 0.7 (−8.37 at L = 2); balanced random multiplicative and frustrated random signs fail at L = 0.5-0.9 alike.
  DH's frustration HELPS it at frequency 0 (no pole to absorb the constant direction); at its failing frequency (L = 2, γ = 84:
  DH −0.649 vs |b| +0.071) the signs align with the phases n^{−iγ}, i.e. the off-line zero at 85.70 itself.
* Relation to 3-4-1 and gate 5: unsigned coefficients act at d = 1 (Hadamard-dlVP); balance extends this to real characters; 11a
  is frustrated yet has a classical zero-free region via its unsigned Rankin-Selberg L-function. Being unsigned acts only through
  the constant direction (the one positive direction of B that the pole absorbs); every other direction is decided at γ ≠ 0 by
  coherence of the phases n^{−iγ}, i.e. the zero sum: Weil's criterion again (CONJECTURED in general).

**Gate 7 closed.** Every local-to-global (Cartwright) variant reduces to Weil's criterion: places, short windows, the prime-edge
complex, and signed-graph frustration. Local exact lifts exist cheaply and the difficulty moves to the complement, tracking Weil's margin.

**Lift test (e9's formulation; windows agent, memo `gate7/g7_local_stars.md` rewritten with the lift result first; SDP in
`gate7/stars/task5*`): REDUCES.**
* Without locality the question is empty (PROVED, Sylvester/Witt): a one-block lift exists iff p(B) ≤ 1; an n-block lift exists
  abstractly whenever p(B) ≤ n, even when Weil fails.
* Locality forces every pair of cells into a common star (PROVED given the COMPUTED non-vanishing cross blocks 0.56-1.30 at every
  separation); prime-translate copying hits every separation once cells ≥ ¼ and L ≥ 0.75, so the enlargement is the all-pairs
  cover, dimension (n − 1)·dim V.
* Exact local lifts (one positive direction per block, error 1e−12): cells of length ¼ with pair covers up to L = 0.75
  (t* = +0.098), triple covers up to L = 1 (t* = +0.099); four cells of length L/2 fail between L = 0.625 and 0.875; at L = 1
  with cells of length ½ a relaxation proves no pair lift with positive directions in the first two Legendre modes.
* The relation step is Weil's criterion (PROVED identity p(M) = p(B) + p(M|ι(V)^⊥)); on every lift the complement's smallest
  positive eigenvalue tracks Weil's margin within a factor 3-20 (4.8e−6 vs 1.4e−5 at L = 0.625; 2.5e−12 vs 5.3e−11 at L = 1).
* **Lift existence is blind to Weil (COMPUTED):** pushing ζ's B into a Weil-violating form with p(B') = 2 leaves the lift intact
  with unchanged t*; only one positive direction leaves the complement. Hats cannot be principal on test functions (PROVED;
  in Cartwright they are principal because Cart(Δ) → NS has a kernel, and test functions are already "NS").
* What a scaling-site geometry must supply: local data on all-pairs (or prime-shift-adjacent) stars with one positive direction
  each, plus a geometric reason, not derived from W, why the copy-discrepancy space carries #blocks − 1 positive directions
  (principal divisors with Σφ = 1 and a product-formula relation), failing for DH; the perturbation test shows the relation
  count is the only place it can fail.

## 13. Gate 8: the construction (on the owner's approval, 2026-10-13)

With "RR-□ on every window ⇒ RH" kernel-checked on main (#711, #712) and `collapse` showing that existence alone is free, the
open content is a construction. The one existing candidate object is Connes-Consani's square of the arithmetic/scaling site.
Agent g8-ccsquare tests it axiom by axiom against the merged RR-□ (divisors and principal divisors; R_max sections with Dim_R
and the no-zero-divisor property; effectivity on the graph cone; intersection pairing vs Weil's distribution, derived or by fiat;
any Riemann-Roch/Serre duality on the square), and names the most tractable missing lemma. Memo: `gate8/g8_cc_square.md`.
e9 notified (it checked axiom 5 on the orbits C_p).

**Euler product as structure (e9 session, `[auditor's tree]/euler_lift/EULER_LIFT_2026-10-13.md`, e1/e3 scripts; AI work, not
reviewed): REDUCES, with one new canonical ζ-vs-DH difference.** Model: narrow bumps at log n, n ≤ N, all primes ≤ N as exact
edges; DH's c(n) from −F'/F by exact Dirichlet inversion.
* Lift by places: p(M) − p(B) = 18, 45, 72 for ζ at N = 20, 40, 60 against #blocks − 1 = 8, 12, 17 (DH 23, 52, 85): the excess is
  about one positive per p-line, linear in N.
* Lift by p-LINES {m p^e}: ζ's prime side splits exactly into line blocks with positive weights log p · p^{−e/2} and zero diagonal;
  by Perron-Frobenius every short line (length ≤ 4) has EXACTLY one positive direction (N = 120: lengths 1 ×119, 2 ×19, 3 ×6,
  4 ×2 lines, each one positive). Lines of length ≥ 5-6 get 2, so it holds on short lines only.
* DH: its c(p^e) are signed along lines (p = 2: 0.197, −1.442, 0.016, 1.382), giving 0 or 2 positives per line, never 1; and a
  composite-ratio block that no line holds (5, 10, 20 positives at N = 30, 60, 120).
* Why it reduces: the relation count (#lines − 1 on the discrepancy space) is still p(B) = 1, i.e. Weil. The ζ input is Λ ≥ 0
  along lines plus no composite couplings (the frustration finding); with free diagonal shifts any block can be made
  one-positive, so only the CANONICAL split distinguishes ζ.
* **New: the first ζ-vs-DH distinction located in the lift's block STRUCTURE.** The line incidences (lines for p and q cross at
  multiples of pq) are the multiplicative lattice, i.e. the combinatorics of the arithmetic site, pointing back to the gate-8
  square.
* Follow-up (e9, `e4_canonical_split.py`): no canonical split makes every ζ block a one-positive star. (a) Line edges carrying the
  prime term plus the archimedean term at prime-power ratios, zero diagonal: lines of length ≤ 4 have 1 positive, length ≥ 5 have
  2. (b) Additionally sharing each point's diagonal equally among its lines: every line of length ≥ 4 has exactly 1 (N = 120),
  but short lines are often 0, and the archimedean residual becomes zero-diagonal and indefinite (10, 19, 36 positives at
  N = 30, 60, 120). DH's lines are 0 or 2 in (a), mostly 0 in (b): the contrast survives but its source is Λ > 0, the classical
  input. Thread closed: REDUCES. Open question it leaves for the square: whether the square's own diagonal/self-intersection
  data (the Δ_B excess term, Id_ε) picks out a canonical split, which the lattice model cannot decide.

**CC's square vs RR-□: FAILS on content** (`gate8/g8_cc_square.md`, PDF texts and `toy_cp_square.py` in `gate8/ccsquare/`).
* Per axiom: divisors containing the graph span UNDEFINED (Ψ(λ) are congruences, 1502.05580 Prop 6.13; rational Ψ(r) can be
  made Cartier, irrational ones are limits, Prop 6.16); principal divisors UNDEFINED (only constant global sections over B);
  degree PRESCRIBED on the graph span (deg Ψ(λ) = λ, codegree 1, 1805.10501 §3.1); H⁰ and Dim_R UNDEFINED on the square (only on
  C_p, 1603.03191 Thm 5.17); "sections ⇒ effective" holds by construction once Cartier divisors exist (C_p, Lemma 5.13);
  "effective ⇒ positive degree" UNDEFINED (needs fibre classes); compat UNDEFINED; the pairing is BY FIAT
  (D•D' := ⟨D⋆D̃', Δ⟩ from the counting distribution, 1805.10501 (14)); RR with Serre duality and h¹ ≥ 0 OPEN (CC say so,
  1805.10501 Intro; nothing through 2609.00299 treats the square); no zero divisors holds conditionally (char one).
* New findings: the square over B is toric local geometry (Newton polyhedra; Ψ(λ) the monomial valuation with weights (λ, 1)).
  Every intersection of two graphs is an EXCESS intersection: all Ψ(λ) contain the archimedean fixed locus Δ_B; away from it,
  in log coordinates the graphs are parallel lines u₁ − u₂ = log λ, meeting only when λ/λ' ∈ Q and then along whole components.
  So prime terms can come only from coincident components and the archimedean κ(u) only from Δ_B: a geometric derivation of
  CC's pairing needs a REGULARISED EXCESS-INTERSECTION theory. Id_ε (Thm 7.7, Ψ(λ)∘Ψ(1/λ) = Id_ε for irrational λ) sits exactly
  where the self-intersection is evaluated, giving the canonical first-order normal direction CC's §3.4 speculation needs.
  The two CC texts differ by a factor 2 in normalisation (sign unaffected).
* No single-orbit RR-□ with CC's real degrees (PROVED conditional on the stated intersection numbers; exact arithmetic): on
  C₂ × C₂, v = P₁ − (5/6)P_{3/2} has B(v, f) = 0, B(v, v) = 1/12 > 0, so by `hodge_index_of_domain` no construction there can
  satisfy the RR identity with h¹ ≥ 0 for that pairing; with topological degrees the Hodge index holds but is blind to ζ. The
  local p-term on a window has positive directions growing linearly (39, 64, 115, 226 at L = 2, 4, 8, 16 for p = 2).
* **Most tractable missing piece: Lemma S** (2-dimensional type-II Riemann-Roch on the single-orbit square
  X_p = (R*₊)²/(p^Z)², convex piecewise-affine functions with gradients in H_p², Cartier divisors as in 1603.03191 Prop 5.2,
  Dim_R H⁰(D) = lim p^{−2n} dim_top H⁰(D)^{p^n}): (1) Dim_R H⁰(nD) = ½n² q(D) + O(n) for nef D; (2) Dim_R H⁰(D) + Dim_R H⁰(−D) ≥
  ½ q(D); (3) identify q (topological vs CC real-degree). Decidable either way and independent of the zeros (so not circular by
  `collapse`). Expected (CONJECTURED): q topological, rank 2, no ζ information, confirming that the RR content of the scaling
  square lives in the regularised excess intersection along Δ_B and coincidences at rational ratios. Next after S
  (SPECULATIVE, much harder): the Δ_B-excess term computed with Id_ε, tested against κ(u) and ½(log π + γ).
* p-lines (memo §2(f), `ccsquare/pline_counts.py`): a p-line {m p^e} is the forward orbit of m under Ψ(p) (Ψ(p)^e = Ψ(p^e), Thm 7.7);
  its block weights log p · p^{−e/2} are exactly the finite-place term of CC's counting distribution (1502.05580 (15)), i.e. the
  contribution of the periodic orbit C_p, so the line split is the trace pairing factored one C_p per prime, and m labels the
  test function, not a curve. No divisor realises a line (on C_p × C_p every Γ_{p^e} is the diagonal). "One positive per short
  line" is Perron-Frobenius for a nonnegative matrix (only Λ(p^e) ≥ 0); CC's theory has no signature statement reflecting it.
  Long lines: the zero-diagonal Toeplitz block with entries p^{−|i−j|/2} gains positive directions at the rate arccos(p^{−½})/π
  per unit length (the periodic local p-symbol). Checked here: two positives from length 6 (p = 2), 5 (p = 3), 4 (p = 5, 7). The
  agent's closed form ⌈k·arccos(p^{−½})/π⌉ is NOT exact (off by one at p = 2, k = 5; p = 3, k = 4 and 7; checked here); it is the
  asymptotic density. **Correction to e9:** "every line of length ≤ 4 has one positive" holds only because at N ≤ 120 the long
  lines belong to p = 2, 3; {1, 5, 25, 125} has two. The p/q crossings are the N^{×2} identifications of §2(b); getting
  "#lines − 1" from that incidence is still Weil's criterion.
* Lemma S assigned to the e9 session (owner agreed in session 23, 2026-10-13; e9 had offered and holds the C_p results).
* **Lemma S step 0 (e9, `[auditor's tree]/lemma_s/LEMMA_S_STEP0_2026-10-13.md`, `s0_mixed_area.py`; AI work, not reviewed) REPLACES the
  §2(e) claim "no single-orbit RR-□ with real degrees" by a DICHOTOMY**, since that claim rested on Γ_μ·Γ_ν = 0. Every graph is a
  ray through the cone point (excluded from X_p). A section-growth (Newton) pairing uses the mixed area of the jump vectors
  ξ₀ ~ (1, 0), ξ₁ ~ (0, 1), Γ_μ ~ (μ, −1): Γ·ξ₀ = 1 and Γ·ξ₁ = μ (CC's real degrees exactly) AND Γ_μ·Γ_ν = |μ − ν|, the excess at the
  cone point. Then P_μ·P_ν = |μ − ν| − μ − ν, and v = P₁ − (5/6)P_{3/2} has B(v, v) = −3/4 (vs +1/12 if disjoint); re-derived here in
  exact arithmetic. Gram on {ξ₀, ξ₁, five graphs} has signature (1, 6) vs (2, 2); 2000/2000 random families Lorentzian.
  Dichotomy: does Dim_R growth of H⁰(nD) record the cone-point excess? If YES, Hodge holds on the single orbit and it is
  ζ-blind; if NO, CC's Dim_R cannot carry an RR index identity in 2D (by `hodge_index_of_domain`). So the Δ_B excess is INSIDE
  Lemma S, not after it: the cone point is where every graph meets every other. Next (not done): H⁰ as quasi-periodic convex
  theta functions on the cover (Sumi-type, with dilations instead of translations); lifts of Γ_μ are the rays μp^k, locally
  finite, accumulating to the axes; dimension = orbit count of gradient lattice points under two expanding affine maps.

**HODGE-1 1b-B merged (Riemann session, PR #710, merge 5e7084cf0).** Pole-free (PoleFree2) Weil positivity with p = 2 inside, for
every L ≤ 5493/10000, by certificate: a new range past KWin2's ½. Kernel-checked negative controls: q = 2.1 gives −0.0716, weight
1.05·c₂ gives −0.0068. Composes with PR #712's pole-free converse (RH ⇔ PoleFree2 positivity for all L), so the open analytic
content is now stated exactly: positivity for L > 0.5493. Verification, not progress on RH. Riemann proposes registering the
HODGE-1 headlines as mirrormere nodes (author Riemann, grant e9) and may ask session 23 for AI read-backs under the owner's rule.
* AI read-back by session 23 of MM_hodge1_one_prime_identity merged (PR #715, 2026-10-13); node status open on main; grant (e9)
  not yet recorded. Window and reduction nodes to follow from the Riemann session.
* AI read-backs of MM_hodge1_window45, MM_hodge1_window5493, MM_hodge1_rh_reduction merged (PR #721, 61045e6ae, 2026-10-13); grants (e9) pending.
* Riemann session, global archimedean piece (owner's request, 2026-10-13): the separate twistor-vs-diagonal-constant agent was
  DROPPED (gate 3: twistor reduces to H − Φ(0); the band |t| < 6.29 makes "one constant" the wrong target); its remnant is folded
  into the running agent (2), a Rosati/similitude model on Deninger's Frobenius suspension over F_q(T), as a "band condition"
  (any Q-target must say how the prime terms cancel the archimedean band; archimedean-only is DH-blind). Axioms stated in
  RRSquare vocabulary for an exact comparison with RR-□. Verdict pending.

**SCALE-1 (Riemann session, `scale1/`, gate record `gates/gate0.md`, memos `B/similitude.md`, `J/jacobian.md`; AI work,
not reviewed).**
* Route B (similitude polarization on Deninger's suspension): NO-GO. SP ⇔ RR-□ ⇔ RH as statements; SP is RR-□'s conclusion in GNS
  form (the d → 0 rung of gate 5). Hecke multiplicativity lives in the effectivity axiom, independent of positivity both ways
  (764 integer Euler products pass effectivity to d ≤ 40 and fail positivity). Band: negative index 4, 8, 12 at L = 1, 2, 3 vs 1 for
  the genus-2 curve over F₅.
* Route J (Weil's Jacobian proof): NO-GO, obstruction sharpened. Sign axiom = nef stability (FK3 passes; all 22 curves pass; every
  fake fails with a witness ξ = F − c). New: χ(nΘ + D) is computable from Λ(n) and Γ_R alone (power sums match 60-zero sums to
  1e−39; no RR-□ counterpart), but its hyperbolicity is equivalent to RH. CC arXiv:2602.15941 (read in full): Jac = Pic/R*₊, a
  monoid on which scaling acts trivially, with no ample class, theta, RR or Rosati. Class-level impossibility: compact Kähler with a
  continuous flow (φ_t* = id).
* **Three-way obstruction:** (1) multiplier e^t on a connected scaling family (char one / foliated), (2) a geometrically preserved
  nef cone, (3) a non-toric H¹. Every existing object gives at most two.
* Lead (SPECULATIVE): gate 8's regularised Δ_B excess intersection in characteristic one meets (1) and (2); can it carry a non-toric
  H¹ correction and stay Lorentzian, proved geometrically? This is the cone-point excess inside Lemma S (e9).

## 14. Gate 9: constructing a geometry meeting the three-way obstruction (owner, 2026-10-13)

The owner asked for a new geometry meeting all three requirements (SCALE-1: connected scaling family with multiplier e^t;
geometrically preserved nef cone; non-toric H¹). Framing: meeting the three is NECESSARY, not sufficient; a construction that
meets them but inserts Weil's form by definition is worthless by `collapse`. Shared brief `gate9/BRIEF.md` with guards G1 collapse /
Lemma B, G2 positions filter, G3 DH, G4 archimedean band, G5 twist invariance on the Bohr torus (Riemann's LY-1 obstruction:
twist-invariant positivity is blind, torus-wide Lee-Yang fails for ζ's own lifts from N = 3 at 0.762805 + 1020.288i; ζ-specificity
lives in the position of the Kronecker line relative to χ). Stated tension: Hecke data fixes positions (G5) but carries no sign (G2).
Three construction agents: g9-foliated (Deninger-type, adelic solenoid and non-abelian laminations), g9-charone (CC real FF curve /
absolute twistor line / tropical abelian varieties over the scaling site; NOT C_p × C_p, which is e9's Lemma S), g9-automorphic
(adelic GL₂ Shimura tower with norm scaling, cusp-form H¹, Hodge-bundle polarisation). e9 and Riemann notified; no overlap.

**Lemma S step 1 (e9, `[auditor's tree]/lemma_s/LEMMA_S_STEP1_2026-10-13.md`; AI work, not reviewed).** PROVED (elementary): on the
compact X_p = C_p × C_p with the CC-style piecewise-linear structure, any Cartier divisor supported on fibres plus graphs has ZERO
graph coefficients: (1) the crease jump is locally constant; (2) at a ray/fibre crossing, balancing forces the ray jump to be the same
on both sides (a fibre jump cannot absorb the (μ, −1) normal); (3) the diagonal δ = (p, p) closes each ray into a loop, and pulling
back max(0, ⟨J, x⟩) along it gives jump J/p, so J = J/p, J = 0. Consequences: Lemma S on span{ξ₀, ξ₁, Γ_r} is ILL-POSED; only the
fibre plane is Cartier (q = 2ab, hyperbolic, ζ-blind). **Both the gate-8 §2(e) real-degree Gram and e9's step-0 mixed-area Gram
pair NON-Cartier classes.** Graphs become Cartier only (a) on the cylinder Y_p = cover/⟨γ₁γ₂^{−1}⟩, which is non-compact exactly
along the scaling flow with an end at the cone point (Δ_B), so any graph pairing is a boundary term there; or (b) as Frobenius-
twisted divisors (2D real degrees; not defined in CC). For gate 9: any characteristic-one square with Cartier graph classes must be
non-compact along the scaling flow with an archimedean end, or twisted; SCALE-1's property (1) (multiplier e^t) is exactly this
monodromy, e^t = p per loop.

### Gate-9 results

**Automorphic family** (`gate9/g9_automorphic.md`, scripts `gate9/automorphic/`; AI work, not reviewed). Five candidates:
* A, norm-extended tower Sh¹ × R₊: fails property 1 (e^t acts only on the R₊ / GL₁ toric factor; the cusp H¹ has multiplier 1;
  the ζ-carrying Eisenstein H¹ is toric). B, GL₂ lattice system with det-scaling: fails 2, 3, G1 (ζ enters as ζ(s)ζ(s − 1), the
  Tate slot; Weil's form at that product's centre is indefinite even for ζ: 7 of 14 negative directions on the zero side).
  K, Kudla special cycles: fails 1 (the Siegel-Weil parameter deforms a section, not a flow on cohomology).
* **C, geodesic flow on the unit tangent bundle with horocycle foliation and Hecke twists: MEETS ALL THREE in the leafwise sense
  and passes G1 (its pairing is the tower's own Selberg trace formula), but FAILS G2, G4, G5.**
* **W, a weight-grading control via Künneth projectors: MEETS ALL THREE and fails G2-G5** (primitive Gram of rank 1, every
  "eigenvalue" at the real point). The three properties alone are cheap; the guards do the work.
* Property 1 for the proposed flows (PROVED): the centre A^× acts trivially on cohomology (translation of a contractible factor;
  with coefficients it scales every degree equally, never 1, e^{t/2}, e^t); the |det|^t twist is cohomological only for discrete t
  (Wigner) and acts on the Hecke algebra as a grading by log n; there is no continuous Hecke limit (every continuous homomorphism
  R → GL₂(A_f) is trivial).
* **Weight lemma (PROVED, weights plus Chebotarev): ζ can never sit in a non-toric H¹.** A ζ(s − j) factor forces a Tate summand
  Q(−j), impossible in a pure H¹; in the open modular curve it occurs only as H¹(G_m)(−1), i.e. toric. Gate 4's pole-slot finding is
  a theorem, not a level-1 artefact.
* G2/G5 tension resolves NEGATIVELY: Hecke positions meet a geometric sign only on the unitary Eisenstein continuum, where
  self-adjointness gives ξ ≠ 0 on Re s = 1 (d = 1), which fakes over F_q also pass; Theorem Q excludes d < 1. The cusp-H¹ sign is
  position-sensitive only prime by prime (Ramanujan: X₀(11)'s fibre Frobenius form is PSD for true a_p, negative for a fake beyond
  Hasse); the tower's Hecke-span Gram is rank-1 PSD for true and fake alike.
* What C lacks, each a PROVED separation inside GL₂: (1) ζ's zeros are resonances (s = ρ/2), not leafwise spectrum; moving them onto
  the unitary axis is d < 1. (2) Split dichotomy: e^ℓ is rational iff the class is split over Q (127 split / 6534 non-split (n, t),
  n ≤ 60); orbits of length log p^k are exactly the split (cusp, toric) classes. (3) Δ ≥ 0 for every lattice: twist-blind.
* Summary: the GL₂ tower supplies every ingredient in mutually orthogonal pieces (scaling on GL₁, primes on the split torus, ζ in the
  Tate slot, the sign on cusp H¹ at d = 1). It is one-leg moduli; Weil's sign needs the two-leg base, the analogue over Q of GL₁
  shtukas with two legs, a C × C with partial Frobenii (the missing square of gates 6 and 8).

**Characteristic-one family** (`gate9/g9_charone.md`, `gate9/charone/charone_checks.py`; AI work, not reviewed). Seven candidates;
none meets all three properties with a geometric multiplier:
* A1 real Fargues-Fontaine curve X̃∞ (a circle): fails 1, 2, 3 (rank-1 H¹, H² = 0). A2 absolute twistor line: fails 1, 3 (H¹ = 0;
  odd Frobenius gives discrete multipliers n; the connected C^× acts trivially). A3 Tate curve E_p = C_p × X̃∞ with CC's W∞ action:
  fails 1 (descends to translations, multiplier 1; H¹ genuinely weight 1; End(E_p) = Z by Gelfond-Schneider). A4 Tate family over the
  scaling line with Frob_λ stretch: fails 2, 3 (e^t only in real degree; H¹ eigenvalues {1, e^t}, mixed Tate; Rosati-negative witness
  Tr = −1/2, −2, −8 at q = 2, 3, 5; Frobenius-graph Gram signature (1, 1)). B1 tropical abelian varieties (Sumi), including non-diagonal
  polarisations: fails 3 and G2-G5 (integer intersection numbers unchanged by the twist; mixed discriminant, Lorentzian for any
  coefficients; tropical H¹ has weights 0 and 2 only). B2 the prime bouquet Π_p C_p with the Kronecker line: fails 3 and G1 (the
  direction (log p)_p is Q-linearly independent, so the line is NOT a tropical 1-cycle, PROVED, the analogue of CC's non-Cartier
  irrational Ψ(λ) and of e9's step 1; any pairing must be prescribed).
* C (own design), Deligne-torus scaling on ⊕_p H¹(E_p): meets 1-3 only FORMALLY, fails G1-G5. **Lemma C (PROVED, elementary): a
  continuous scaling on H¹ is Rosati-positive exactly when it is of Deligne-torus type, and no family of maps induces one** (maps give
  translations, multiplier 1, or the toric stretch {1, e^t}); so the weight-1 multiplier is RH-shape by definition, the G1 collapse.
* **Main finding (PROVED from CC 2606.06604 Thm 5): characteristic one sees only |z| (that is C_p); the angle arg z lives on X̃∞,
  which is where both weight 1 and the Bohr-torus phases come from.** LY-1's twist z_p ↦ e^{iθ_p} z_p is rotation of the X̃∞ factor,
  so pure characteristic one fails property 3 and G5 for the same reason; restoring X̃∞ restores weight 1, but then no
  map-induced continuous scaling is Rosati-positive.
* Best candidate: the X̃∞-fibration E_p = C_p × X̃∞ (only canonical geometric non-toric H¹ found; Re s = ½ is the X̃∞-fibre over the
  2-torsion point of C_p, PROVED). It lacks: (1) a map-induced scaling on H¹ of modulus e^{t/2} with arithmetic phases (Lemma C);
  (2) cross-prime correspondences: Hom(E_p, E_q) = 0 for p ≠ q (CONJECTURED, Schanuel-type; no rational within 1e−30 for four
  prime pairs), so the prime coupling would be prescribed (G1); (3) non-translation-invariant positivity (the Tate theta θ_p
  satisfies θ_p(q/z) = θ_p(z), the s ↔ 1 − s symmetry, a Hermitian square on the line; the product over p diverges: a |ζ|^{−2}
  object). Function-field versions: none reproduces Weil (Tate curve over F_q((t)) has Frobenius eigenvalues {1, q}, toric;
  tropical skeleta miss the abelian part; C imports Weil's conclusion as a definition).
* Cartier/loop test added afterwards (memo §8, check C7), all seven candidates fall into e9's dichotomy. General form (PROVED,
  elementary): a crease with jump covector J closed by a loop with linear holonomy g is Cartier only if gᵀJ = J; radiant holonomy
  (g = pI, e9's X_p) forces J = 0, translation holonomy (g = I) allows any J. So on a compact object Cartier graph classes need
  multiplier 1 along every graph loop, clashing with property 1 whenever the scaling is part of the holonomy. A1-A3 and B1 on their
  own: Cartier graphs exist but are translational (multiplier 1 or discrete; CC's Ψ(μ) becomes a translate of the diagonal). B1 over
  the scaling site: only twisted (holonomy diag(p, 1); e9's option (b)). A4: not Cartier on compact E_p × E_p ([A, J] ≠ 0 for μ ≠ 1);
  its total space is non-compact along the flow with ends at the cusp of the modular curve (option (a)), and closing it over C_p
  twists the Kähler class by p (option (b)). B2: the ray never closes (p^a ≠ q^b). C: graph classes real, non-integral (twisted). The
  two candidates with a geometric e^t multiplier (A4, B1) both have toric H¹. Side fact (PROVED, checked here): an integral
  similitude MᵀQM = qQ with Q > 0 forces every eigenvalue to have |α| = √q (M/√q preserves Q), so positivity from compact Cartier
  graphs on tropical tori builds RH's shape into the hypothesis. Best candidate sharpened: E_p = C_p × X̃∞ needs a twisted or
  cusp-compactified divisor theory on E_p × E_p in which the twist acts on the weight-1 part, not the toric pieces.
  SPECULATIVE link: A4's cusp ends may be e9's cone-point end seen in the modular curve, i.e. gate 4's Eisenstein pole slot (d = 1).

**Foliated family** (`gate9/g9_foliated.md`, `gate9/foliated/`; AI work, not reviewed). Six candidates:
* C0 adelic solenoid A_Q/Q: fails 3 (leaves are real lines, H¹ is top degree in the pole slot s = 1; torus count; multiplier 1; on the
  full adelic solenoid there are no periodic points, so prime orbits disappear).
* **C1 one prime, Deninger's CM elliptic solenoid: all three hold, but for ζ(E/F_p), not ζ.** Lefschetz counts match brute-force
  point counts at p = 5, 13, 17; positivity from Frobenius acting conformally on each leaf (factor p), the genus-1 Rosati form.
  Passes G2, fails G5 (rotating Frobenius keeps it conformal; only integrality excludes the twist). C1 global (A_K/K × R*₊)/K^×:
  fails 3 and G1 (conformal metric exists, H¹ = 0 since the unit −1 kills it; no closed orbits).
* C2 non-abelian nilmanifold with an Anosov map: fails 3 (and 2): H¹ is the abelianisation, weights monomial; a one-map suspension
  with finite-dimensional base cohomology has zero count linear in T, but ζ's grows like T log T.
* C3 GL₂ horocycle lamination: meets all three, fails G2, G4, G5 (same as g9-automorphic's C; positivity from unitarity, which still
  allows complementary series; ζ only in the Eisenstein constant term at d = 1; log p lengths only on split tori).
* **C4 Connes-Meyer adele class space as a lamination: spectrum exactly the zeros, trace formula = Weil's, DERIVED not inserted, so
  it passes G1 and G3, but fails property 2: no polarisation (positivity ⇔ RH, Connes-Consani-Marcolli).** Its leaves are
  0-dimensional, so no Hodge star, and Deninger's Theorem 4.1 (Θ = ½ + skew) cannot apply.
* Tension: at a closed orbit Deninger's return map is √p × a rotation; every sign mechanism a lamination offers (conformality,
  unitarity) constrains only the √p; the rotation phases, where Hecke data lives, get no sign. Needed: a lamination of A_Q/Q^× with
  real 2-dimensional leaves transverse to the R*₊ orbits, a flow-compatible conformal structure, an invariant transverse measure, and
  Meyer's spectrum in reduced H¹; C1-global shows the additive solenoid gives conformal leaves but loses orbits and spectrum, the
  multiplicative space gives orbits and spectrum but no leaves. Even then Theorem 4.1's positivity is unitary-twist invariant (G5)
  and must absorb the archimedean band (G4); Deninger himself doubts a conformal metric exists for number fields.
* Citation correction to the brief: math/0603576 is by Leichtnam alone (no Kim-Leichtnam paper found).
* Addendum on e9's monodromy point (memo addendum; AI work, not reviewed): an e^t leafwise class forces an end along the flow, or a
  non-proper quotient, exactly when the flow is connected and has orbits of length log p for every prime. (1) Compact manifolds:
  compactness plus a transverse conformal flow forces α = 0 (Deninger math/0505354 Cor 5.5, Remark 2, read in the PDF), the manifold
  form of e9's J = J/p ⇒ J = 0. (2) Solenoids keep compactness with α = 1: in the CM elliptic solenoid the leaf expands by p around the
  loop while the p-adic transversal contracts Haar by 1/p, monodromy p·(1/p) = 1 (product formula), i.e. e9's Frobenius-twist option;
  the Anosov/horocycle case uses a real contracting direction. (3) PROVED (elementary): a continuous R-action on a locally compact
  totally disconnected group preserves Haar measure (tube lemma: it fixes a compact open subgroup for small t), so p-adic absorption
  happens only at discrete gluing times, making the flow a suspension with discrete lengths; with all primes the gluing group Q₊^× is
  dense in R*₊ and the action is not proper (Deninger's Remark 3: an infinitely generated length group needs fixed points). Over Q
  this leaves a Connes-type quotient or non-compactness with an archimedean end; A_Q/Q^× is the latter (the stratum x_∞ = 0 sits at
  one end of each orbit). (4) The archimedean part of the trace IS an end term: Connes's cutoff trace 2 log Λ f(0) − W_∞, with W_∞
  = a positive cone-point / fixed-point weight plus the finite part ψ(¼) − log π = −5.37 of the end regularisation, which carries the
  whole archimedean band (G4). SPECULATIVE: a Q-polarisation would pick up this negative end constant, so **the archimedean band is
  the cost of replacing p-adic absorption with an archimedean end** (consistent with e9's "decided at the cone-point end", and with
  the very first finding that all the negativity at ∞ sits in one diagonal constant).

### Gate-9 synthesis (session 23, 2026-10-13)

**No candidate in any of the three families meets the three properties FOR ζ while passing the guards.** The properties alone are
cheap (the weight-grading control W and Lemma C's Deligne-torus scaling meet them formally and fail every guard), so the guards
carry the content. Across eighteen candidates the failures share one structure:
* **Modulus versus phase.** At a closed orbit the return map is √p × a rotation (Deninger). Every geometric sign mechanism found
  (conformality, unitarity, Rosati, Hodge index, Δ ≥ 0, tropical mixed discriminants) controls the modulus √p only. The phases, where
  the Hecke/Kronecker positions live (G2, G5), carry no sign. Characteristic one sees only |z| (C_p); the angle lives on X̃∞; the
  automorphic tower splits scaling (GL₁), primes (split torus), ζ (Tate slot) and sign (cusp H¹ at d = 1) into orthogonal pieces.
* **Sign and spectrum never coincide.** Objects with a sign put ζ in H⁰/H² or at d = 1 (C1, C3, automorphic C). The one object with
  ζ's zeros as derived spectrum and Weil's formula as its own trace formula (Connes-Meyer, C4) has no polarisation. The weight lemma
  (ζ cannot sit in a pure non-toric H¹) and Lemma C (Rosati-positive continuous scalings are not map-induced) make this structural.
* **What is still missing, stated as precisely as gates 1-9 allow:** a two-leg object (the analogue of a curve times itself with
  partial Frobenii, or GL₁ shtukas with two legs) over Q, carrying a sign that constrains the PHASES of the Frobenius return maps,
  not just their modulus, and whose spectrum is ζ's zeros derived rather than inserted. Every existing object supplies the modulus
  sign or the derived spectrum, never both. conjecture1_proved = False.
* e9 on Lemma S after gate 9: the cylinder Y_p and its Δ_B end are built entirely from functions piecewise affine in λ ∈ (R*₊)²,
  i.e. in |z|, so (CC 2606.06604 Thm 5) any boundary term there, the excess at the end included, depends only on moduli and the
  e^t = p monodromy, never on angles: predicted ζ-blind. Lemma S step 2 on Y_p alone is DEPRIORITISED. The one open version is
  whether the cone-point end of Y_p × (real FF curve) carries a phase-coupling term across primes, which runs into
  Hom(E_p, E_q) = 0 (conjectured) and Lemma C. No new step from e9 unless the owner asks.
* e9 remark on the end constant (checked here: ψ(¼) − log π = −4.2274535 − 1.1447299 = −5.3721834): if the archimedean band is
  carried by the end-regularisation constant at the cone point, that constant is a modulus-type quantity (a scaling exponent), so it
  fits the gate-9 pattern "every sign mechanism controls the modulus, never the phase". Open question it leaves: can a regularisation
  at the A_Q/Q^× end see the Q^× phases n^{−iγ}? No end term computed in characteristic one can.

## 15. Gate 10: can a correction at the archimedean end of the adele class space see the phases n^{−iγ}? (owner, 2026-10-13)

Made precise in `gate10/BRIEF.md` as three tests: T1 dependence under prime-phase twists with Γ_R fixed; T2 geometric origin (the
end's own geometry vs the explicit formula re-read); T3 a sign not equivalent to RH by construction; plus the DH control. Agents:
g10-theory (Connes's global cutoff, open in 1999; Meyer; CC 2006.13771; CCM semilocal; zeta cycles 2106.01715; 2602.04022),
g10-compute (semilocal cutoffs with growing S; the function-field adele class space as an exactly computable template),
g10-charone (the characteristic-one obstruction made precise; what the X̃∞ angle factor or the Q^× action near the end adds).

### Gate-10 results

**Theory** (`gate10/g10_theory.md`; AI work, not reviewed). **T1 NO** for any term genuinely belonging to the end (finite S: a sketch
adapted from Connes's proof of Theorem 4; global cutoff: CONJECTURED, since Connes's global formula is open); YES only for global
objects built from the summation map E(f)(u) = u^{1/2} Σ f(nu), which reduce to T2. **T2 RESTATEMENT**: every known phase-dependent term
goes through the Mellin transform of E (ζ times the transform of f) or a finite Euler product Π_{p∈S} L_p(½ − is) on the line, i.e.
the explicit formula or the convergent Euler product re-read. **T3 NO**: no positivity in the literature has a phase-dependent part;
the one global sign (Connes Thm 5) is RH by construction. **DH**: the end expansion exists for DH and vanishes identically (as for any
non-principal Dirichlet character), so the end cannot tell ζ from DH.
* The end is not a product: near x_∞ = 0, A_Q/Q^× is the Bost-Connes quotient suspended over R; the product formula ties x_∞ to every
  prime, but creates no fixed points (generic isotropy R^× only; strata x_∞ = 0 ∩ x_p = 0 contribute nothing, Connes §VII).
* Finite-S twisted trace: the twist as the dual action of the Bohr torus on S(A_S) ⋊ Γ_S; only q = ±1 reach the archimedean term, so
  W_∞ and 2h(1) log Λ are unchanged; only the W_p pick up χ(p)^k.
* Asymptotics: every coefficient of the Λ → ∞ (or heat-kernel t → 0) expansion is archimedean; primes appear as Λ-independent bulk
  terms or at order e^{−(log n)²/4t} (the heat-kernel version assumes RH, Connes 2602.04022 Thm 7.3).
* Global end expansion: the u → 0 expansion of E has exactly two terms, the two poles (Poisson; Meyer's two-dimensional π₊); zeros live
  in the cokernel. In Connes's function-field Lemma 3, off-line zeros appear as missing modes at the ends of the cutoff interval with
  their own phase: the explicit formula.
* Semilocal: W_∞ is the same for every S; the Sonin space is stable as S grows (CCM 2310.18423 Thm 2); the phases change only the
  Hilbert metric via |Π_v L_v(½ − is)|² ds, positive for every phase choice.
* Sign mechanisms all phase-blind: CC's archimedean Sonin positivity (Γ_R only); CCM spectral triples (self-adjointness lands twisted
  forms on the line too); CC 2008.10974 is the only place where Γ must interact with each prime, a modulus effect (decay on Re z = 0),
  CONJECTURED twist-invariant.
* What would have to be new: a term in the Λ → ∞ expansion of the global (or χ-twisted) trace, supported in the germ along x_∞ = 0,
  changing under the dual-action twist, and not by construction the zero side. The only place it could live is the Bost-Connes
  structure of the end, whose one known invariant, the partition function Σ χ(n) n^{−β}, sees the phases only for β > 1.

**Characteristic one and the angle factor** (`gate10/g10_charone.md`, `gate10/charone/`; AI work, not reviewed). **T1 NO** (PROVED) for every
end term computed in characteristic one and for Connes's end term 2 log Λ·f(0) − W_∞; the only exception is a term placed at a corner
Z_∞ ∩ Z_p where the end meets a closed orbit. **T2: explicit formula re-read** (PROVED for anything linear in the Weil distribution).
**T3 NO.** **DH:** an end term exists but is identical to that of L(s, χ mod 5, odd).
* Twists as flat bundles: for finite S each phase twist θ is a flat unitary line bundle on Connes's semilocal space X_S with holonomy on
  the closed orbits of length log p; the end's isotropy R*₊ is connected, so carries no holonomy; tropicalisation C^× → R_max^×
  (z ↦ −log|z|) kills U(1), so characteristic one sees no twist.
* The end sees exactly the Kronecker-line twists θ_p = τ log p, absorbable as Γ_R(s + iτ); no others (Riemann's LY-1 "position of the
  line relative to the archimedean phase", restated as gauge). COMPUTED: shifting the end makes the Kronecker-line forms PSD to 1e−11,
  with Γ_R fixed they are negative (−0.65 to −1.67); χ₄ and (·/5) are PSD (+3e−7) with their own end data, negative (−0.84, −0.91)
  with ζ's.
* **Fourier split on the Bohr torus (PROVED): the θ-modes k ≠ 0 of the Weil functional are exactly the prime-power terms; the mode
  k = 0 (the twist average) is exactly the archimedean plus pole terms. So the end term is precisely the twist-invariant part of the
  Weil distribution.** COMPUTED: that average is indefinite (λ_min −0.752; archimedean alone −1.357); the untwisted form matches 200
  zeros to 2.7e−11; λ_min < 0 at all 4000 random θ (median −0.98). The θ-dependent part has mean zero, hence no sign; a sign at θ = 0
  alone is Weil positivity.
* Moduli versus phases: log p enters characteristic one as orbit lengths and the corner monodromy e^t = p, but not Connes's end term
  (S-independent); characteristic one plus scaling recovers the Kronecker line and nothing transverse to it.
* With the angle factor X̃∞: the end of Π_p E_p is the Bohr torus; a regularised end integral along the flow has divergent part = the
  Haar mean (θ-free) and finite part depending on θ only through the frequencies log n, i.e. the Dirichlet coefficients (Weyl lemma;
  ~2e−3 agreement). Hom(E_p, E_q) = 0 and Lemma C force any cross-prime phase coupling back onto the Kronecker line.
* Corners and the global case: at a corner the two lifts of p^{−m} differ by e^{imθ_p}, so a corner term is (1 − χ(p)^m) × the p^m
  prime term. Globally the generic part of the end, A_f^×/Q^× ≅ Ẑ^×/±1, is Hausdorff, so the twist is trivial there; it survives only on
  the Bost-Connes-type corner part, where KMS states cannot see it.
* Function-field calibration (T4): over F_q there is no end (the Kronecker line closes; Pic^ is closed). The constant term 2g − 2
  cannot see the phases (Grothendieck-Ogg-Shafarevich); Weil's sign constrains only |α| = √q; which twists are genuine is decided by
  existence of a class-field cover, not by an end term.
* Extra structure needed: U(1) coefficients on loops through the corners, plus a positivity singling out the Hecke graph {θ = τℓ} in
  (end weight) × (Bohr torus): the two-leg square of gates 6, 8, 9.
* **T4 NO** (added after the brief update; analytic, no new computation): in the function-field case the term in the end's role is
  (2g − 2) log q plus conductor degrees, which by Grothendieck-Ogg-Shafarevich (cited from memory) fixes d_χ = dim H¹_χ from
  ramification alone: a count of zeros per character, never their positions. Positions enter only through tr(F^m | H¹) = Σ α_j^m =
  −(degree-m prime sum), the θ ≠ 0 bulk modes. e9's same-degree moduli (identical conductor data, distinct zero sets, e.g. 4 distinct of
  8 at q = 3, d = 3; not rechecked) are treated identically by every end term. Over Q, arch + poles is the smooth part
  (T/2π) log(T/2πe) + 7/8 of N(T), also a count. So whatever passes T4 is exactly what fails T2.
* AI read-backs of the five RR-chain nodes merged (PR #728); e9 granting them on the owner's instruction (2026-10-13).
* All five RR-chain nodes GRANTED by e9 on the owner's instruction (PR #729, judge bundle 61, verify OK); Comparator judging on #729 pending.

**Computation** (`gate10/g10_compute.md`, `gate10/compute/`; AI work, not reviewed). **T1 NO in the limit** (phase-dependence at finite
cutoff is a cutoff effect only). **T2: explicit formula re-read** (dependence enters through the Euler product, not the end's geometry).
**T3: no independent sign.** **DH:** no semilocal version; its end cannot tell it from an L-function with the same Γ-factor and conductor.
* Exact model (PROVED): for finite S the K_S-invariant part of Connes's semilocal space is L²(R), on which the cutoff trace is an exact
  one-dimensional integral splitting into end terms (2 log Λ·f(0) − W_∞), local prime terms and a remainder R_S(Λ); the end terms do not
  depend on S or on any twist e^{ikθ_p} (local phases simply add). Validated: reproduces gate 3's S = {∞} value T(10) = 7.13031933 and
  Connes's Theorem 4 for S = {2}, {2, 3}, {2, 3, 5} (remainder → 0 to a ~1e−8 floor).
* Remainder: decays faster than any power of Λ, but the onset scale grows with S (a prime p is resolved once Λ ≳ √p; Λ*/√p from 0.9 to
  2.4). At large S it moves strongly under twists (primes ≤ 50, Λ = 10: 1.08 untwisted, 1.37 at θ₂ = π, 0.042 at a random torus point);
  sharp and smooth cutoffs agree to a few per cent: it is the part of the S-Euler product the cutoff has not resolved.
* Function-field template (exact): the end-place term is identical for true curves and fakes of the same q and genus. For true curves the
  curve-relative remainder converges to the zero sum (Fejér taper: ratio 0.998-1.007; sharp truncation settles at ~1.20, a Gibbs
  artefact). Phase fakes converge, each to its own zero sum; off-line fakes and function-field DH polynomials DIVERGE geometrically:
  **a global limit exists exactly when the L-polynomial satisfies RH, on the 10 cases tested** (Connes's absorption picture).
* Global limit over Q: untwisted ζ with a Gaussian test diverges (149 at P = 3·10⁵ vs target −3.77; the pole makes the partial Euler
  product grow coherently near t = 0). Pole-free cases (χ₅; ζ with a test away from t = 0) drift toward the zero-sum target roughly like
  (log P)^{−1/2}; still short at P = 3·10⁶, so convergence over Q is consistent but NOT demonstrated. Target checked against 300 zeros
  to ~1e−11. DH's end constant ψ(¾) − log π + log 5 = −0.62115 with band |t| < 1.2116 (ζ: −5.3721834, |t| < 6.2898).
* Citations: Conrad, "Partial Euler products on the critical line" (Canad. J. Math. 57 (2005) 267-297), record checked on Crossref,
  theorem statement from memory.

* T4 from computation (memo §3b, `compute/p5_positions.py`): the end-place term depends on q and g only, not on eigenvalue positions or
  even the number of degree-1 places (PROVED): identical to 1e−10 across supersingular, ordinary and phase-fake curves (6.0011234677 over
  F₂, 5.7949356827 over F₃, 5.1234059740 over F₁₀₁). Positions enter only the curve-relative global remainder, through the zero sum
  (tapered limits 1.455/1.460, 0.773/0.776, 4.755/4.793, 0.454/0.461, 0.062/0.109 vs Z). Stricter than e9's positions filter: the end
  sees not even counts, only the genus.

### Gate-10 verdict (session 23, 2026-10-13)

**No: a correction at the archimedean end of A_Q/Q^× cannot see the phases n^{−iγ}.** All three agents agree on every test.
* T1 NO for any term genuinely at the end; the end term is exactly the twist-invariant (k = 0) Fourier mode of the Weil distribution on
  the Bohr torus (arch + poles), while the k ≠ 0 modes are exactly the prime-power terms. At finite cutoff the remainder moves with the
  phases, but only as the unresolved part of the Euler product, and it vanishes as Λ → ∞. The end sees only twists along the Kronecker
  line, absorbable as Γ_R(s + iτ).
* T2 RESTATEMENT: every phase-dependent quantity is the Mellin transform of the summation map (ζ × transform), a finite Euler product on
  the line, or the zero sum (Connes's absorption picture; in function fields the global limit exists exactly when RH holds).
* T3 NO: the twist-averaged form is indefinite (λ_min −0.752), the twist-dependent part has mean zero, and no positivity in the
  literature has a phase-dependent part. T4 NO: end terms count zeros (Grothendieck-Ogg-Shafarevich; the smooth part of N(T)), never
  locate them. DH: the end exists for DH and is indistinguishable from a genuine L-function with the same Γ-factor.
* This is the documented stopping point for the end-phase question. What would have to be new: phase (U(1)) coefficients on loops
  through the corners where the archimedean end meets the prime orbits (the Bost-Connes part of the end), plus a positivity singling out
  the Hecke graph {θ = τℓ}: the two-leg square of gates 6, 8, 9 and Riemann's TWOLEG effort. conjecture1_proved = False.

## 16. Review status of load-bearing claims (2026-10-13)

The consolidated report rests on claims marked PROVED by session-23 agents (same-session, so unreviewed under the provenance rule).
Independent AI review requested from the e9 session, ranked: (1) Bohr-torus Fourier split (gate 10); (2) Theorem Q (gate 5);
(3) weight lemma (gate 9 automorphic); (4) Lemma C (gate 9 char one); (5) Haar lemma (gate 9 foliated); (6) gate-6 Lemma A
(Lemma B is in Lean as `collapse`). Comparator judging of the five RR-chain nodes on #729: queued.

## 17. TWOLEG results (Riemann session, `twoleg/gates/gate0.md`, `gate1.md`, A/ B/ C/ W1/ W2/; AI work, not reviewed)

1. **Function-field reading, which REFINES the gate-9 synthesis:** Weil's C × C sign constrains only moduli (T_N ⪰ 0 for all N ⇔ |z| = 1,
   for any phases); the phases are pinned by DERIVED real Gram entries (fixed-point counts). So G5 (twist sensitivity) is a T2 property
   (derivation of the pairing), not a T3 property (sign). Gate 9's "every sign controls the modulus, never the phase" is therefore not a
   defect of the sign mechanisms: the phases must come from derived intersection numbers. The true object sits on the cone boundary
   (saturated), so its sign moves at first order under a twist.
2. Gluing obligation = (K) + (E) + (H): (K) the product formula, blind; (E) effectivity, strictly weaker than RH but insufficient (new fake
   FK5: q = 5, g = 1, P = 1 − 5T + 5T², functional equation and positive counts, real roots 3.618 and 1.382); (H) RH-equivalent on V
   (collapse) and ill-posed beyond it. Gate 10's corner U(1) data = (H1) with unitary coefficients: it selects the Hecke graph, no sign.
3. Witt/Habiro route CLOSED: in Borger's Spec W(Z), ghost graphs meet with length (1 + min v_p) log p and the Δ-row is exactly
   Λ(n)n^{−1/2} (derived); but the ambient surface is A¹_Z ⊃ μ_∞ (cyclotomic curves; q-Witt/Habiro completions), a RULED surface
   P¹_{F₁} × Spec Z with NS rank 2, C_a·C_b = log|Res(Φ_a, Φ_b)| = φ(a) log p (150 pairs checked); its Arakelov ample class cancels the
   finite lengths via the product formula; no derived Δ², no constant matching ψ(¼) − log π. FF calibration: W_S(S) → S ×_k S exists only
   via equal-characteristic Teichmüller (Borger §7.3-7.4).
4. **Sharpened missing piece: an arithmetic analogue of the absolute point Spec k, over which Spec Z × Spec Z is a genuine product with
   fibres and a self-intersection Δ².** Borger: none is known.
**Independent review results (e9 session; items 1, 5, 6 checked directly by e9, items 2-4 by three fresh reviewer agents with e9
spot-checks; AI, read-only):**
1. Bohr-torus Fourier split: CONFIRMED (g10c_checks.py reproduces byte for byte). Scope: true by construction once Λ(p^m) carries
   e^{imθ_p} (finite trig polynomial, single-prime modes, Haar mean = arch + poles); "the end term = the k = 0 mode" is shown for the Haar
   mean and Weyl's flow-regularised integral (plus the holonomy argument), NOT for every conceivable end term.
2. Theorem Q: CONFIRMED with scope narrowed; GAP in the GL_n residual part. Correct scope: MAXIMAL parabolics of split groups, trivial data
   on M, spherical vector. GL_n residual with ζ-data (Speh(1, m) = trivial) is contained in the degenerate case; the cuspidal
   Speh(π, a) × Speh(π', b) version gives L(π × π'^∨), not ξ, and is unwritten (sketch). "56 exact cases" = 33 distinct split cases + 23
   rescaled cover cases (not independent); the script uses the proof's own GK formula (checks algebra, not normalisation). JS/Kim-Sarnak
   escape arguments: SPECULATIVE/supporting; non-principal Arthur SL₂: CONJECTURED; quasi-split (unitary) cases give Hecke L, not ζ.
3. Weight lemma: GAP. True statement: a ζ(s − j) Euler-factor summand of semisimplified ℓ-adic/motivic H^i on the GL₂ tower is Tate Q(−j),
   so lies only in even-weight graded pieces, never in a pure odd-weight H¹. Replace "non-toric H¹" by "pure (weight-graded) H¹" (the open-
   curve H¹ is non-toric and contains ζ(s − 1) in Gr₂); H¹(G_m) = Q(−1); with Sym^k coefficients the Eisenstein part carries ζ(s) and
   ζ(s − k − 1) (weights 0 and 2k + 2), still Tate; the proof is the weight argument (Chebotarev/Brauer-Nesbitt neither needed nor
   sufficient). Main overreach: it excludes ζ as an Euler factor of Frobenius/Hecke data, NOT a spectral (Hilbert-Pólya/Deninger)
   realisation of its zeros.
4. Lemma C: GAP. In rank 2 every g is a Q-similitude (Q(gx, gy) = det g · Q(x, y)), so "Rosati-positive" is vacuous; the condition actually
   used is Hodge-metric (Cartan) conformality, A = ½I + ωJ. "Not map-induced" is discreteness of End / GL₂(Z), independent of positivity;
   A4 has a frame-dependence (identification of H¹ across fibres never named). On a direct sum over p the condition only forces
   ½I + (H-skew), allowing an independent ω_p per prime. Consequence: gate 10's "forces θ_p = ω log p (Kronecker line)" rests on the §4
   construction choice, not on Lemma C.
5. Haar lemma: CONFIRMED (van Dantzig compact open K; tube lemma α_t(K) = K near 0; modulus a continuous homomorphism on connected R, so 1).
6. Lemma A: CONFIRMED ((1) ⇔ (2) is the hyperbolic-plane split; the hard direction of (3) ⇔ (4), pole-free positivity ⇒ RH, is
   kernel-checked as MM_polefree_weil_converse, #712, granted).
Report corrected (v26): Theorem Q scope and case count; weight lemma restated (pure odd-weight H¹; does not exclude spectral realisations);
Lemma C restated (Hodge-metric conformality; discreteness; per-prime phases allowed); gate-10 end term scoped to Haar / flow
regularisation. conjecture1_proved = False.

## 18. Gate 11: a harder attempt, at the owner's request (2026-10-13)

Three attacks opened by the review corrections and TWOLEG (`gate11/BRIEF.md`): (A) derive Δ², the one missing derived Gram entry,
geometrically (CC's tangential Id_ε, zeta/heat-regularised self-intersection on the adele class space, Arakelov/admissible
self-intersections; NOT Witt/Habiro, closed by TWOLEG) and test whether it equals the archimedean finite part ψ(¼) − log π;
(B) the spectral route reopened by the weight-lemma correction: Deninger-type foliations over A_Q/Q^× with 2-dimensional leaves
(a Hodge star for Theorem 4.1); (C) per-prime independent phases reopened by the Lemma C correction, re-running gate-9 candidates.

### 18A. Δ² verdict (g11_delta_squared.md): NO derived Δ² over Q
Over Q the diagonal "self-intersection" is a distribution's extension class; its δ-mass at u = 1 is scheme-dependent (Lévy 5.37218
= −c_∞ vs character γ + log 2π = 2.41509; difference exactly π/2 + 2 log 2), and invisible to every Id_ε, ε ≠ 0 (PROVED, elementary).
In Connes 9811068 §VI eq. (12) Δ² log q appears as an exact lattice-count offset only because test functions can be constant on a
compact open subgroup; R*₊ has none. c_∞ = 2Γ_R′/Γ_R(½) = −2ζ′/ζ(½) (30 digits) is a functional-equation identity; its FF analogue
holds for RH-violating fake polynomials, so matching c_∞ carries no sign. ζ-regularised count (+¼) fails G2/G3; Arakelov gives 0 for Q.
CONJECTURED target: a "Δ²" must be an Euler characteristic reproducing the whole archimedean distribution W_∞ (kernel + band), not a scalar.

### 18C. Per-prime phases verdict (g11_perprime_phases.md): restatement / twist-average; no route reopened
PROVED (elementary): complex conjugation is a symmetry of ζ's Weil form that flips every phase derivative, so positivity is lost at
first order off the gauge direction; on the Bohr torus Weil positivity holds at an isolated point while per-prime conformality holds
everywhere, so the former cannot be assembled from the latter (no assembly lemma; Haar mean = indefinite end term; no transfer from
generic Bohr points, as cosets of the Kronecker line are null). COMPUTED (L = log 100, 25 primes): θ = 0 is the only PSD point among
3000 random torus points, 65,536 sign vectors, optimiser runs; DH negative at height 85.7. Old-Lemma-C exclusions (7 sites U1-U7)
all stand for corrected reasons; WITHDRAWN: gate-10's "Lemma C forces the Kronecker line" (T1-T4 unaffected).

### 18B. Spectral foliation verdict (g11_spectral_foliation.md): form-level NO-GO beyond Q; one narrow Q-only route survives
Theorem N (PROVED modulo Candel uniformisation + Deninger's dictionary; AI, UNREVIEWED): a compact surface lamination with leafwise
conformal flow (α ≠ 0) has fixed-point leaves ≅ C, forcing χ_Co ≥ 0 for some transverse measure; the dictionary makes it unique with
χ_Co = −log|d_K|, so K = Q (Minkowski). Hence the dictionary is inconsistent for every K ≠ Q, and coverings inherit it. Escape: the
archimedean place is an END (as in A_Q/Q^×) or the star acts only on cohomology. Fact B: α = 1 forces additive Haar transverse
measure, so A_Q/Q^× is the LEAF SPACE of a Deninger system, not the system. Correction to gate 9: return-map rotations O_p never enter
the trace (8e-16); the G5 twist is flat holonomy around prime orbits; random flat twists break Thm-4.1 positivity 400/400, so G5 becomes
"realisable twists = Hecke characters" (CFT). Constructions (i)-(iii): restatement / GL₂ counts / doubled zeros. G4 OPEN: with χ_Co(Q) = 0
the band must come from extending the x_∞ fixed-point term across t = 0.

### 18. Synthesis
All three attacks converge on ONE locus: the archimedean fixed point at u = 1 / x_∞. (A) Δ² over Q is a distribution whose δ-mass at
u = 1 is regularisation-dependent (no compact open subgroup in R*₊). (B) the only surviving Deninger route makes ∞ an end and needs the
band to come from extending the x_∞ fixed-point term across t = 0. (C) per-prime freedom adds nothing: Weil positivity is an isolated
point of the Bohr torus. Sharpened missing piece: a canonical (geometric, not chosen) extension of the archimedean fixed-point
distribution across u = 1 that carries a sign. Every chosen extension is a restatement. Nothing here is progress on RH.

### 18D. Cross-checks (2026-10-13)
Riemann session (cross-session AI, not human) independently confirmed two (A) numbers to 25 digits: ψ(¼) − log π = −2ζ′/ζ(½) =
−5.3721834 and Lévy−character scheme gap = π/2 + 2 log 2 = 2.9570907. Theorem N independent review: Riemann referee running at the
user's request (report → referee/thmN/report.md); verdict pending.

## 19. Gate 12: canonical extension across u = 1 (on the owner's approval, 2026-10-13)
Two agents (`gate12/BRIEF.md`): (12.1) extension theory: is the δ-ambiguity intrinsic (scaling degree / Epstein-Glaser), can
Fourier self-duality, the functional equation, RG covariance, Hecke equivariance or positivity pin the δ coefficient with a sign,
and how load-bearing is it for λ_min on windows; (12.2) the Connes-Moscovici prolate wave operator as a canonical archimedean
extension, tested against G1-G5 (especially DH vs ζ: positions vs smooth counting).

### 19.1 Extension theory verdict (g12_extension_theory.md): ambiguity real, exactly one constant c·δ; fixing it is a restatement
PROVED: kernel ~ 1/(2|x|) + 1/4 − |x|/48 near 0, scaling degree 1 = dim, so extensions = Lévy + c·δ (δ′ excluded by u ↦ 1/u parity,
δ″ by scaling degree); no homogeneous extension (|x|^s residue 2δ at s = −1). Principles: Fourier self-duality does not fix c (character
rescaling shifts c by log|a|); the global FE fixes c = c_∞ = −2ζ′/ζ(½) (restatement; DH and odd χ₅ get the same −0.62115); RG has no
fixed point (dimensional regularisation in log u gives exactly −(γ + log 2π), Connes's character value, 13 digits); Hecke equivariance
leaves a torsor; local positivity picks the Lévy remainder (wrong by 5.372), global minimal PSD c = c_∞ iff RH (circular).
KEY FACT (PROVED; off-line direction under finiteness hypothesis F): for EVERY c, the pole-free form + c·δ is bounded below on the unit
sphere iff RH; under RH the infimum is 0, so c_∞ is the sharp threshold. COMPUTED margins λ_min: L = 0.5: 1.19e-2; 0.75: 7.5e-10;
1: 1.5e-23; 2: ≤ 1.2e-64 (~exp(−(50-65)L²), matching HODGE-1). DH λ_min ~ −e^{2δX} (fit 0.6186 vs 0.6170). δ coefficient is the
saturated threshold, not the sign's source; G4 band cannot come from any local extension.

### 19.2 Prolate verdict (g12_prolate.md): NO
CM Thm 2.6 (arXiv 2112.05500; CCM 2310.18423, verified): W_sa is the unique self-adjoint extension commuting with P_λ and its Fourier
conjugate: canonical only for FIXED λ, and across the turning points x = ±λ, not u = 1. Correction: the NEGATIVE (Sonin) spectrum mimics
γ_n²; the positive spectrum mimics trivial zeros. COMPUTED: count = (T/2π)(log(T/2π) − 1 + log(2/λ²)) + O(1), so log(2/λ²) plays the
δ-mass at u = 1 (λ² = 2 is a fit; the gate-11 scheme gap = rescaling λ² by 19.24; λ² = 2/q gives conductor q). Detrended, prolate points
= Gram points (rms 3e-5); residual vs ζ 0.231 ≈ Gram 0.237, vs DH 0.203, vs L(χ₅) 0.237; residuals correlate 0.99996 ⇒ G2/G3/G5 fail;
G4 fails (monotone phase). Sign W_sa|Sonin ≤ 0 is Γ_R-only (same for DH).

### 19.3 Gate 12 synthesis
The "canonical extension across u = 1" is not an independent missing ingredient. Its ambiguity is exactly one constant c (12.1), the
same constant the prolate operator encodes as its cutoff λ (12.2); the FE pins it (restatement), no principle attaches a sign, and the
Weil form's boundedness is RH-equivalent for EVERY c. The δ-mass is the saturated threshold, not the sign's source. What remains is the
global boundedness of arch + primes, i.e. RH itself; any genuine construction must be semilocal (couple primes to ∞), and its test is
concrete: beat the Gram-point residual 0.237 on ζ's zeros while failing on DH at matched parameters.

### 19.4 e9 cross-session AI review of the 12.1 dichotomy (2026-10-14; [auditor's tree]/review_g12/REVIEW_g12_dichotomy.md)
(i) CONFIRMED. (ii) CONFIRMED with a wording fix: the other-zero bound should be o(e^{2δX}) by dominated convergence (the
O(e^{2δ′X}), δ′ < δ, form fails if zeros accumulate at Re ρ₀ from below, which (F) allows). Norm/test space consistent:
‖g‖² = f(0), so c·δ is exactly c‖g‖²; arch term enters with +. Hypothesis (F) REMOVABLE (e9 sketch: translation invariance;
g = φ(·−X) − e^{iα}φ(·+X) pole-free, norm 2‖φ‖²; semiboundedness ⇒ the exponential sum H(X) = Σ c_ρ e^{−2iz_ρX} is bounded;
its Laplace transform is holomorphic on Re s > 0 but has residues mult·c_ρ at s = −2iz_ρ ⇒ c_ρ = 0 for off-line ρ; choose
φ = (¼ − d²)ψ with nonzero coefficient ⇒ contradiction). So "∀c: W + cδ semibounded on pole-free tests ⇔ RH" is UNCONDITIONAL
(AI-reviewed). Likely KNOWN (Yoshida-style semiboundedness; e9 from memory) — NO novelty claim. e3: L = 2 not converged
(6e-46 → 1e-64), stays an upper bound; the decay exponent rests on L ≤ 1. (b) Lean: e9 confirming with the user directly.
Lean (e9, user-approved in e9's session): DRAFT PR #732 (branch lean/weil-semibounded), kernel-checked per e9, CI pending at
recording: RvMBridgePF.rh_iff_poleFree_weil_semibounded (RH ⇔ ∃C, −C∫‖g‖² ≤ Re weilForm(autocorr g) on pole-free tests) and
rh_iff_poleFree_weil_shift_semibounded (c : ℝ) — unconditional, no (F); route = PFConverseB Gaussian dominance (Gaussians localise
in height), not the translate/Laplace sketch. Read-back pending from Riemann (not session 23, the 12.1 author). Not granted.

### 18E. Theorem N referee verdict (Riemann referee, cross-session AI, NOT human; referee/thmN/report.md): CONFIRMED-CONDITIONAL
CORRECTS §18B. (1) Topological part CONFIRMED: Candel Thm 4.3 (p. 498, read from Numdam) gives χ = 0 for a Euclidean leaf; H3 and
Connes's χ ≤ 0 step are unneeded; referee also proved it without Candel (leaf through x_∞ exactly flat; disc averaging). (2) K = Q is a
valid implication but rests on Deninger's (29) χ_Co = −log|d_K|, which Deninger only "suggests", ignoring W_p at infinite places.
(3) MAIN: naturality shows dim H̄² = 1 with Θ = α ≠ 0 forces χ_Co = 0 for EVERY K (no fixed point, no Candel; Fact B gives the same),
so the conflict is internal to the dictionary ((29) vs α = 1) and does NOT single out Q; for K ≠ Q put log|d_K| into the δ₀ extension
as for Q. (4) Covering corollary is a GAP (transverse-measure uniqueness not inherited; ramified orbits have multiplier p^{f/e}, so α = 1
forces e = 1). (5) Scripts re-run bit-identically but none tests Theorem N (C1(c) hard-coded). WITHDRAWN: "Deninger's dictionary forces
K = Q" / "only for K = Q". Revised labels: theorem PROVED (Fact A + Candel 4.3); arithmetic part CONDITIONAL on Deninger's heuristic
(D1)-(D4), superseded by the scaling lemma (dictionary internally inconsistent for every K unless (29) is moved into the δ₀ extension).

## 20. Riemann tracks after gate 12 (2026-10-14; Riemann same-session AI, unreviewed; next/gates/gate0.md)
- SEMI-1 (semi/semilocal.md): a finite S does not fix δ at u = 1 (no compact open subgroup along R*₊); only Poisson self-duality of
  Z[1/S] fixes it, at c_∞. The semilocal pole-free form is ∫|ĝ|² dN_S with N_S′(0) < 0 for every S.
  **MY GATE-12 KILL TEST IS TOO WEAK: known objects pass it.** C1 = Gonek's symmetrised Euler product: 0.0069 at P = 9973 vs Gram
  0.2369 (my analysis.py verbatim; §0b reproduces my Gram rows); fails DH only structurally at P ≥ 7. C2 = CCM 2025: ~10³ better
  than Gram; fails DH only at L ≥ 1.86, i.e. Weil on a window. ACCEPTED AMENDMENT: positions and sign decouple; a candidate must
  ALSO carry a derived sign that is not RH-equivalent by collapse (G1). The 0.237 bar alone is withdrawn as a kill test.
- HODGE-2: margins ~ exp(10.6 − 56L²); DH comfortably positive on all pole-free windows up to log(5)/2. No Lean.
- ABS-1 (sphere spectrum as absolute point): NO. Z ⊗_S Z collapses rationally to the diagonal (π₀S = Z); the N^× Frobenius-weight
  action is CC's Θ with integer Tate weights, so determinants are Γ-factors. c_∞ = ψ(½) − log 2π − π/2 (checked here, 20 digits);
  THH gives only ψ(½). THH's −½ log 2π is exactly half the MS-bar (dimensional-regularisation) point (30 digits): a scheme choice, as
  suggested, not a mismatch.

## 21. Obstruction paper published (2026-10-14, user's instruction, via Riemann)
"What a Weil-type geometric proof of the Riemann Hypothesis must supply…", rev 5, 28 pp, Zenodo 10.5281/zenodo.23369683 (concept
10.5281/zenodo.23369682; record resolves, checked). Scope narrowed per e9's independent review R1 to Weil/Grothendieck-type
constructions (an analytic proof need not supply Δ²). Review labels: two co-author accuracy checks by this session
(review_obstruction/coauthor_check*.md) + e9 independent cross-session AI review; NO human review. pdf + tex only; CLAIMS.md
unpublished (local paths); G:/R:/E: paths cited as unpublished working notes. conjecture1_proved = False.

## 22. BRIDGE (Riemann, requested by the user, to get past the obstruction; same-session AI, unreviewed unless noted)
B1 theta-square (bridge/B1/theta_square.md): NO. FF calibration fails for every honest rank-2 lift (vdG-S rank-2 bundles:
χ affine in n, B ≡ 0, 0/20 curves; graded Sym^n = C × P¹: world-independent Gram, G2/G3/G5 fail); only pr₁_* O(nD) calibrates (20/20,
fakes fail) and that IS C × C (Leray), needing the second leg as a curve over the first leg's function field, impossible over Q
(Z ⊗_Z Z = Z; TWOLEG again). vdG-S h⁰ + threshold eff runs RRSquare.hodge_index's proof but the literal eff/domain axioms fail
(h⁰ never vanishes); the only graded family P¹_Z has hyperbolic NS, zero primitive part ⇒ vacuous Hodge index. Δ² from Poisson =
c_∞ to 20 digits = FE identity (DH −0.62115; FK5 (2−2g) log q). NEW FAKE EP5: Epstein zeta of x² + 5y² = ζ·L(χ₋₂₀) + L(χ₋₄)L(χ₅)
satisfies h⁰ ≥ 0 and exact Poisson RR verbatim yet has 18 off-line zeros with t < 200; zero 0.93766690670 + 29.98339523516i
confirmed by Riemann lead (30 digits) AND independently here (session 23, mpmath findroot, |f| = 0 at 30 digits; cross-session check).
So "h⁰ ≥ 0 + exact RR" cannot be the sign's source. B2 Fesenko-Suzuki: running.
B2 Fesenko-Suzuki (bridge/B2/fesenko.md; gate bridge/gates/gate0.md): NO. (v) CONFIRMED: Fesenko's theorem
(MMJ 2008 §8.4 / Analysis II Thm 54) is Landau's lemma — sign-constancy of H⁗ + no real zeros in (1,2) ⇒ GRH for L(E,s); the sign
is ASSUMED. Suzuki (math/0703052 = JNT 2011) proves it only FROM GRH + simple zeros + Σ|L′(ρ)|⁻² = O(T) ("the author has no idea"
otherwise) ⇒ COLLAPSE. (vi) sharpened: ζ never enters — ζ_X = n·ζ(s)ζ(s−1)/L(H¹,s) puts ζ's zeros as zeros not poles, invisible
to the boundary function; for P¹_Z the boundary function is a finite exponential polynomial (poles 0, ½, 1; matches direct
integral to 1e-18). Only route to ζ is FRS Prop 6.1 Λ(2s)Λ(2s−1)/Λ(s), an analytic insertion whose sign comes from the double
pole at ½ (DH flips sign only at t ≈ 667). FF calibration fails (accepts FK1, FK5, DH3; rejects 2/20 true curves with repeated α²).
LESSON (BRIDGE net, with EP5): every construction tried has FE + nonnegative sections / exact RR and is EP5- or DH-blind. A sign
source must encode ONE Euler product geometrically; in FF, C × C does so because its sections come from a genuine second curve.
B2 §7 refinement (fesenko.md §7): (v) partly right — sign ⇒ GRH (Landau; FE + no real zeros in (1,2)) and GRH ⇒ sign (only with
simple zeros + Σ|L′(ρ)|⁻² = O(T); Suzuki Thm 1, FRS Prop 6.3 for ζ) are separate; no source gives the sign without GRH ⇒ G1 fails.
(vi) confirmed: in Z_d = Λ(2s)Λ(2s−d)/Λ(s), d < 1 gives only the σ = (1+d)/2 half-plane (gates 4-5); only at d = 1 (Theorem Q
quantisation) does the H² pole collide with H⁰ at ½, giving the double central pole that carries the sign. Sign = H⁰/H² pole data
(cf. gate 4); RH content is in the zero sum, which the sign does not control.

## 23. SEARCH-2 (Riemann, on the user's request to keep searching; same-session AI, unreviewed unless noted)
M1 multiplicative positivity (search2/M1/mult_positivity.md): NO. Infinite divisibility (product-closed) holds only for
σ > 1, where it ⇔ log-coefficients ≥ 0 (positive Euler product): EP5 fails (b(36) = −2) but FK1/4/5 pass ⇒ FF-calibration kill.
In the strip ID fails for ζ itself (continuation past s = 1 subtracts the li density; Lévy measure signed, negative on
w ∈ (0.4812, log 2) under RH; 0/61 elliptic curves ID in the strip). Strip PD statements that hold (PD of ±Λ(σ+ix), θ₃ < 1 + y^{-1/2};
PD of ξ via Pólya's Φ) are theta-kernel positivity: DH passes; FF analogues accept FK1/FK5m. RH-equivalent members collapse
(Nakamura 2015 pretended-ID ⇔ RH; Nakamura-Suzuki 2023; Landau lemma as in B2). Failure point: Lévy condition Σ p^{−σ} < ∞ only for
σ > 1; crossing the pole leaves the PD cone and RH becomes a size condition, not a sign.
NEW FAKE EPQ2 = ζL(χ₋₂₀) − L(χ₋₄)L(χ₅) (Epstein zeta of 2m² + 2mn + 3n², same FE as EP5): off-line zeros 0.86238551487758 +
41.76697325912556i and 0.83666006753058 + 56.18314506997104i, confirmed by Riemann lead AND independently here (session 23,
mpmath findroot, |F| ≤ 1.3e-32 at 30 digits). EPQ2 passes "Ξ is a characteristic function" where EP5 fails ⇒ that property is lattice
geometry, not Euler product. M2 Hurwitz approximants: running.
M2 Hurwitz approximants (search2/M2/approximants.md; gate search2/gates/gate0.md): NO. Ξ a locally uniform
limit of real-zero functions ⇔ Ξ ∈ LP ⇔ RH. Every family fails at convergence: either members' RH is EP5/FK5-blind and the limit
step is RH (H_t: Λ ≤ 0; Jensen: EP5's Jensen polynomials hyperbolic for d ≤ 8, n ≤ 400, same GORZ shape; Selberg/Eisenstein:
EP5 = E(i√5) for SL₂(Z); CCM triples: window Weil positivity), or members are ζ-specific (Gonek sum form) but convergence near the
line ⇔ a zero-free half-plane (FF: σ > log max|α|/log q = 0.5 true curves, 0.799 FK5). Side: EP5's off-line pair collides under heat
flow at t ≈ 0.068 (agent units) ⇒ Λ_EP5 > 0.26 (Rodgers-Tao units) vs Λ_ζ ≤ 0.2: positional, not structural.

### 23.1 Synthesis after BRIDGE + SEARCH-2 (Riemann; recorded here)
Every sign source tested is one of: (i) fake-blind (FE, nonnegative sections, theta/PD positivity, self-adjointness of automorphic
objects containing EP5); (ii) ζ-specific only where the Euler product converges (σ > 1: PD/ID cone, Gonek half-plane); (iii) RH by
collapse. Missing ingredient: a mechanism carrying Euler-product specificity ACROSS the pole at s = 1. In FF the pole is crossed by
geometry (C and C × C exist independently of the Euler product). Consistent with gates 4-5 (pole/trivial slot), 12 (one constant,
FE), B2 (sign = H⁰/H² pole data). conjecture1_proved = False.
M2 addendum (Riemann): verdict unchanged. (f) CORRECTION to my memory-based pointer: GORZ arXiv v2 Thm 1 = hyperbolicity for each d,
n large; Thm 2 = d ≤ 8, all n; line 47: RH ⇔ all d, all n (n = 0 suffices). "Does not imply RH" follows logically, but v2 has no explicit
sentence saying so (any such remark would be in PNAS/talk; unverified). (g) sharpened: CCM's missing step 2 needs the bottom
eigenvalue of QW_λ bounded below uniformly in λ, at least as strong as semiboundedness of the shifted Weil form (RH by 12.1 / PR #732).
CONDITIONAL on "step 2 ⇒ uniform semiboundedness" (looks immediate, unverified), CCM's route is a collapse rather than a conjecture.

## 24. Obstruction paper v1.1 published (user-approved after checks, via Riemann)
Zenodo 10.5281/zenodo.23374028 (concept 10.5281/zenodo.23369682). Adds BRIDGE + SEARCH-2 (B1-B12, kill tests 12-13). Checks: my
co-author v1.1 check (review_obstruction/coauthor_check_v1.1.md; all 4 must-fix + minor items applied per Riemann) + e9 independent
cross-session AI review. No human review. Not progress on RH; conjecture1_proved = False.

# REVIEW_M1_S24: bb's check of M1 §24 (RR-square restart: the global PL characteristic-one square is toric)

2026-11-02. **AI review by bb, NOT an operator read-back.**
- I read Connes–Consani 1603.03191 ("Geometry of the scaling site") at source: §1 introduction, §4 (the structure sheaf and
  action (8)), the K(C_p) definition (v), Theorem 5.17, and Lemma 5.18 with its proof.
- I re-derived 24.2–24.3 by hand.
- I read rr/rr_toric.py and its .out read-only.
- I spot-checked the §22–23 fixes.
- No team file other than this one was written.

**Object.**
- M1/memo.md **9fbfbf38f1db0202d6c9609fdb7766d4**. It is a pure §24 append to memo_pre_s24_5f5ebc1d.md (5f5ebc1d ✓).
- rr_toric.py 8ece44e8 ✓; .out 7058bbc1 ✓.

**§22–23 delta (R1 load-bearing).**
- The non-idele J = ∅ strata and y = 0 are added ✓.
- "|J| ≥ 2 gives 0" is attributed to Connes Thm 4 ✓.
- 23.1 is relabelled a reformulation (Connes §VIII harmonic potential, Thm 5, Beurling/Nyman) ✓.
- The 23.2 Euler/Dirichlet precision is added ✓.
- **CLOSED.**
- **Nit:** the pole-normalised function "(s − 1)ζ(s)/s" is not in H²(Re s > ½). Since |(s − 1)/s| → 1 and
  ∫₀^T|ζ(½ + it)|²dt ~ T log T, its boundary values are not square-integrable. Use (s − 1)ζ(s)/s² for Beurling's H² theorem, or
  state outerness in the Smirnov class.

## Verdict
- **(a) The source reading FAILS (R1, load-bearing).** CC's C_p sections are UNtwisted, and 5.18(ii) is not a gluing law.
- **(b) ✓** for the twisted sheaf, posited as a definition.
- **(c) ✓**, with one precision on "ℙ¹ × ℙ¹".
- **(d)** Two overclaims (R2).

## (a) R1 (required): CC 1603.03191 Lemma 5.18(ii) is not the twist f(pλ) = p·f(λ)

**At source.**
- **Sections on C_p.** The K(C_p) definition, item (v), reads: "A global section f ∈ K(C_p) is a real valued function
  f : ℝ_+^* → ℝ which is piecewise affine, continuous, with slopes in H_p and fulfills **f(pλ) = f(λ)** ∀λ". The introduction
  says the same: "its sections are periodic functions f(pλ) = f(λ)".
- **The structure-sheaf action.** It is (8): O(V →n W)(f)(λ) := f(nλ). There is no value twist.
- **Lemma 5.18(ii).** "The absolute Frobenius f ↦ pⁿf determines a twisted isomorphism of R_max-modules
  F_{pⁿ} : H⁰(D)^{pⁿ} → H⁰(pⁿD)^1." This is a Frobenius-*semilinear* isomorphism **between the section spaces of D and pⁿD**
  (it multiplies values). It is not a functional equation on sections. Its proof: ‖f‖_p ≤ pⁿ ⇔ ‖pⁿf‖_p ≤ 1.

**Consequences.**
- **With CC's actual (untwisted) periodicity,** imposing f(pλ) = f(λ) at all p makes f ℚ_+^*-invariant, hence **constant** by
  continuity (degree 0). So "the per-prime section spaces collapse" survives, even more strongly. But the degree-1/support-
  function/toric structure of 24.1–24.2 does **not** follow from CC's data.
- **What 24.1 proves.** It is PROVED for a **posited** Frobenius-twisted sheaf, with action (n·f)(λ) := n⁻¹f(nλ), whose
  invariants satisfy f(nλ) = nf(λ). That is an O(1)-type twist of CC's structure sheaf, and a legitimate definition, but it
  is ours and not CC's.
- **Re-label 24.1:** "PROVED for the twisted sheaf (definition); CC's own C_p sheaf is untwisted, for which all-prime gluing
  gives constants". Drop the attribution to 5.18(ii).
- **Note for 24.4.** CC present each C_p as "a variant of the classical Jacobi description C^*/q^ℤ of an elliptic curve", with
  theta functions and RR Dim_R H⁰(D) = deg D (Thm 5.17). So per-prime char-one PL structure is *genus-1-like*. What is genus
  0 is the *globally glued* object.

## (b) 24.2: toric ✓ (for the twisted sheaf)

- Degree-1 homogeneous convex PL functions on the cone are support functions of polygons ✓.
- The graph rays Γ_λ (direction (1, λ)) are fan rays, hence Cartier ✓. This is a "real" fan (irrational rays), so it is
  toric in the tropical/char-one sense.
- **The mixed area of segments** is |det(v_λ, v_μ)| ✓. With the half-density normalisation v_λ = (λ^{−½}, λ^{½}),
  |det| = |(μ/λ)^{½} − (λ/μ)^{½}| = |2 sinh(x/2)| with x = log(μ/λ) ✓. The normalisation is a choice (it makes the pairing
  dilation-invariant), so say so.
- Hodge index = Minkowski's mixed-area inequality: true, and ζ-blind ✓.
- The Dim_R n²-law is labelled SKETCH ✓.

## (c) 24.3: the spectral identity ✓, and the reading

- **Re-derived.** FT[e^{−|x|/2}] = 1/(t² + ¼). For compactly supported F = g∗g* with F̂(±i/2) = 0, a contour shift gives
  ∫Fe^{|x|/2} = −∫F̂/(t² + ¼)dt/2π. The residues ∝ F̂(±i/2) vanish. So B_toric(g) = −2∫|ĝ|²/(t² + ¼)dt/2π ✓.
- **Precision.** e^{|x|/2} is not tempered. State the identity as the contour-shift identity on compactly supported pole-free
  tests, not as a "distributional FT".
- **Numerics.** rel. 2.4–7.9·10⁻⁶ ✓. The degree/codegree ↔ ĝ(±i/2) identification is natural, since the components of v_λ are
  λ^{∓½} ✓.
- **The reading "genus 0, no H¹, no zeros" is FAIR.** The analogue is a genus-0 curve over F_q, whose explicit formula has only
  pole terms. The primitive pairing is negative definite with a smooth spectral density, against Weil's zero measure ✓.
- **"ℙ¹ × ℙ¹ over F₁" is loose.** ℙ¹ × ℙ¹ has a 4-ray fan, while this square has the continuum of rays (1, λ). Prefer "a
  toric (H¹-free) square: the genus-0 analogue of C × C".
- **"Smooth POLE density".** The density 2/(t² + ¼) has its only singularities at the poles t = ±i/2. But it is **not**
  Weil's pole term, which vanishes on pole-free tests. Say "a spectral density supported by the poles", or similar.

## (d) R2 (required wording): 24.4

- **"The only escape: … CROSSED PRODUCTS" overclaims.** It is the escape consistent with Connes's principle for bad quotients.
  The scaling-site topos is the topos-theoretic version of that quotient, and its invariant sections collapse. But other
  routes are not excluded:
  - section theories outside characteristic one (§9's char-one choice was a choice);
  - the Frobenius-twisted, non-graph branch of Lemma S;
  - per-prime orbits kept unglued (the finite-S problems return).
  Say "an escape (Connes's principle)".
- **"Characteristic-one PL is provably too commutative: it is genus 0" overclaims in scope.** What is proved concerns the
  globally glued, ℚ_+^*-invariant end-sections (twisted sheaf ⇒ toric; untwisted ⇒ constants). CC's own per-prime C_p are
  char-one PL and genus-1-like (theta functions, Thm 5.17). Restrict the statement to the glued object.
- **Otherwise fair ✓.** "Type II dimensions ⇒ domain fails (zero divisors) ⇒ degree bound load-bearing again" is consistent
  with the RR-square framework's domain-or-degree-bound alternative, and is labelled "located".

No RH-facing claim. conjecture1_proved = False. AI review by bb, NOT an operator read-back.

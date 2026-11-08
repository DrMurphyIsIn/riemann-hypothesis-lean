# DQ-1 wave 4 / Y4: the location-free eigenvector requirement, as a theorem (memo, 2026-11-01)

Agent Y4. Same-session AI work. Not reviewed by bb. conjecture1_proved = False. Nothing in this memo is progress on RH.

Inputs read: WAVE4.md (1a847b4f); S4/memo.md (bed7b9c5) §2, §6, §12; S2/memo.md (7802741e) §7.2, §12; S3/memo.md §N+1, §FINAL,
§ERRATA; S1/memo.md §N+1, §G; P2/memo.md §2; R3/memo.md §0 (Lemma U); R4/memo.md §0–§4; REVIEW_S4 (+DELTA), REVIEW_S2 (+DELTA),
REVIEW_S1 (+DELTA), REVIEW_P2 §0–§1; CORE.md (v2026-10-31.15); KT_INDEX.md (5f218d29) rows KT1, KT4, KT5, KT30, KT63,
KT74, KT75.

**Labels.** CITED-READ = read at source this session (alphaXiv), with page. CITED-SECOND = read in a team memo that read it at
source (named). FROM MEMORY = never load-bearing. PROVED = argument given here, elementary, same session, unaudited. COMPUTED =
float64 / mpmath, script and output named, not certified. SKETCH = argument outlined, a step not written out.

---

## 0. Verdict

**Outcome: a no-go theorem (with its class), plus one precisely located escape requirement with its first test run.**

1. **The shared obstruction is one statement (Theorem NG, §2).** For a *Hilbert–Pólya datum* (a Hermitian form B, a B-symmetric A,
   and eigenvectors v_ρ with eigenvalue (ρ − ½)/i), the three clauses LF (every zero gives a non-zero eigenvector), ND (no v_ρ in
   the radical of B) and P (B ≥ 0) imply RH. That part is a two-line lemma. The content is in three further parts, all PROVED:
   - **(b) inertia = Weil.** Under LF and ND, the negative index of B on the eigen-span is exactly the number of distinct zeros with
     Re ρ > ½. That is the same inertia as Weil's zero-side form (Lemma K). So **every** location-free construction is
     inertia-equivalent to Weil's form on its eigen-span. Its positivity there has exactly the truth value of RH, never less and
     never more. This is the precise sense of "carries no extra information" (a strong, eigenvector form of KT1).
   - **(c) uniformity.** If LF, ND and P are each proved by an argument valid on domains 𝔇_LF, 𝔇_ND, 𝔇_P, then every function in
     𝔇_LF ∩ 𝔇_ND ∩ 𝔇_P satisfies RH. So the triple intersection must be **fake-free**. Quantitatively, a spectral-inclusion clause
     proved on a domain containing DH can give no zero-free half-plane left of Re s = 1 + η_DH (Saias–Weingartner). That is worse
     than the Euler product's trivial region. This is why "every candidate on record is location-free or positive, never both":
     each positivity on record is proved on a domain containing a named fake (table §3).
   - **(d) no margin.** No location-free construction that is norm-continuous along the backward heat flow (or along S1's Pólya
     homotopy, or along Blaschke families) can be coercive at ζ. The reasons: Rodgers–Tao's Λ ≥ 0 (CITED-READ), and the new
     unconditional fact that S1's homotopy family contains RH-false members (Corollary H, from S1's ER-vacuous falsity). So ζ sits
     on the boundary of the positive set, and any positivity proof must be non-perturbative.
2. **Escape attempts, each taken at least two levels deep (§5).**
   - **E1, Krein/Pontryagin.** The index is now a theorem, not FROM MEMORY. It equals the number of distinct off-line zeros
     (Lemma K) for Weil-type forms, and the off-line multiplicity plus Jordan defects for the Connes–Consani LF realisation
     (Lemma J). **The independent bound it would need is Theorem HI**, a Hodge-index-shaped criterion: write Weil's form as
     Q = Q_pole + R, where Q_pole is a rank-two hyperbolic term from the pole. Then RH ⇒ ν₋(R) ≤ 1, and ν₋(R) ≤ 1 ⇒ N_off ∈ {0, ∞}.
     The infinite case is SKETCH. The parity step uses "ζ has no real zero in (½, 1)", which is exactly what makes the ζ_K version
     Siegel-hard, consistent with CORE.
     - First test RUN (COMPUTED, §4): ν₋(R_ζ) = 1 at every window 0.25 ≤ a ≤ 6, and ν₋(G_ζ) = 0.
     - Blaschke fakes: ν₋(G) = 2 and ν₋(R) = 3 once the zero is visible.
     - DH (no pole, so R = G): ν₋ = 0 up to a = 1.8, then 2 by a ≈ 1.85–1.9, then growing (≥ 42 by a = 6).
     - In the function-field case the bound comes from the Hodge index theorem via Riemann–Roch on C × C. Over ℤ it is CORE's
       (Sign source over Z). Located.
   - **E2, de Branges chains.** Every nested chain has non-decreasing index (Chain lemma). That is the wrong direction. Flows that
     decrease the index (universal LP-preservers) move away from ζ, and no universal one arrives at ζ (S1 P1/P2). The Knopp flow
     does not decrease the index (S2 §12.1). Located: a non-universal flow that decreases the index and ends at ζ, whose
     index-decrease uses P*.
   - **E3, semilocal / CCM zeta spectral triples.** Self-adjointness is free for any input: CCM subtract the minimal eigenvalue
     (CITED-READ 2511.22755 Thm 5.10). So positivity there is uniform (𝔇_P ∋ DH), and by (c) LF can hold only in the limit. The
     limit is Weil positivity, i.e. (Precision). First test named: CCM's construction on DH must fail to converge at the
     85.70 + 0.3085i window.
   - **E4, arithmetic positivity.** The two Connes–Consani realisations are the two halves of the dichotomy inside one framework.
     The ζ-cycle realisation is Hilbert but sees only critical zeros. The Hochschild Δ = H(1+H) realisation sees all zeros but has
     no form (CITED-READ 2207.10419 Thm 1.1, Prop 4.2, Cor 4.3). By Lemma J, a Δ-symmetric positive form exists on block N **iff**
     the zeros in block N are on the line **and simple**. Escape requirement: the domain on which positivity is proved must be a
     class of arithmetic objects whose zetas lie in P*, as in the function-field template (curves, Frobenius, Rosati). Located at
     (Sign source over Z).
3. **No escape candidate survives as a sign source.** The best new handle is HI: it states exactly what an "independent bound
   forcing index 0" must be. It is a reformulation (F7), but it isolates the pole plane and reduces the needed bound to "at most
   one negative square".

---

## 1. Target, stated exactly

**Setting.**
- Let 𝔉 be the class of entire functions ξ_F of order 1 with ξ_F(s) = ξ_F(1 − s), ξ_F(s̄) = conj ξ_F(s) and ξ_F(½) ≠ 0.
  Examples: ξ; the completed DH, EP5, Knopp Z_{s₀}, Blaschke fakes ξ·Q; Selberg zetas.
- Let Z(F) be the zero multiset and put z(ρ) := (ρ − ½)/i.
- The z-multiset Ẑ(F) is symmetric under z ↦ −z and z ↦ z̄. An off-line zero has Im z ≠ 0.
- N_off(F) := #{distinct ρ ∈ Z(F) : Re ρ > ½} ∈ ℕ ∪ {∞}. It is even when F has no real zero in (½, 1), since ρ ≠ ρ̄.

**Definition 1 (Hilbert–Pólya datum for F).** A datum is (V, B, A, (v_ρ)_{ρ∈Z(F)}) where:
- V is a complex vector space and B a Hermitian sesquilinear form on it;
- A: D(A) ⊆ V → V is B-symmetric, i.e. B(Ax, y) = B(x, Ay);
- A v_ρ = μ(ρ) v_ρ with μ(ρ) = z(ρ).
  - Any μ with μ(ρ) ∈ ℝ ⇔ Re ρ = ½ on the relevant set, and μ(1 − ρ̄) = conj μ(ρ), works the same way.
  - An example is ρ(1 − ρ) off [0, 1], which is the Laplacian or Hochschild normalisation.

Clauses:
- **(LF)** v_ρ ≠ 0 for every ρ ∈ Z(F), whatever its location;
- **(ND)** no v_ρ lies in rad B;
- **(P)** B ≥ 0;
- **(P₊)** B(v_ρ, v_ρ) > 0 for on-line ρ (signature normalisation).

Variants:
- **(D)** B ≥ 0 and Im B(Av, v) ≥ 0 (dissipative). This is the Lax–Phillips shape.
- **(Ω)** spectral inclusion μ(Z(F)) ⊆ Ω. This is the Pick-depth shape.

**Definition 2 (construction; uniform proof).**
- A construction 𝒦 on a domain 𝔇 ⊆ 𝔉 is a rule F ↦ datum.
- A clause X is *proved on* 𝔇_X ⊆ 𝔇 if a single argument establishes X for every F ∈ 𝔇_X.
- The class 𝒞 of the no-go is **all constructions**. Nothing is assumed about how the datum depends on F, except in part (d),
  which adds a continuity hypothesis.

**The target (WAVE4 §4 Y4), as one statement.** "Every candidate has LF or P, never both" is the observation. The theorem behind it
is Theorem NG (c): the two clauses can coexist only on a fake-free domain, and their joint content is exactly Weil's (NG (b)).

---

## 2. The no-go theorem

### 2.1 Algebraic core

**Lemma N (neutral eigenvectors). PROVED.**
- Suppose A is B-symmetric, Ax = μx and Ay = νy. Then (conj μ − ν) B(x, y) = 0.
- *Proof.* B(Ax, y) = conj(μ) B(x, y) and B(x, Ay) = ν B(x, y). □
- Hence:
  - an eigenvector with non-real eigenvalue is B-neutral;
  - B(v_ρ, v_σ) = 0 unless μ(σ) = conj μ(ρ), i.e. σ = 1 − ρ̄ (the functional-equation partner, z ↦ z̄).

**Lemma R (PSD radical). PROVED.** If B ≥ 0 and B(x, x) = 0, then B(x, w) = 0 for all w, by Cauchy–Schwarz for semidefinite forms.

**Theorem NG (a).** For any F and any datum, LF ∧ ND ∧ P ⇒ RH(F).
- *Proof.* An off-line ρ has non-real μ(ρ). So v_ρ ≠ 0 is neutral (Lemma N), hence in rad B (Lemma R), contradicting ND. □
- Dissipative variant: LF ∧ ND ∧ (D) ⇒ no zero with Im μ < 0. The functional equation μ(1 − ρ̄) = conj μ(ρ) then gives RH.
  - So (D) needs LF only on the "bad" half.
  - Lax–Phillips has LF on that half (FJS (3.1), CITED-SECOND via S4 L2), but its axis is Re w = 1 (Lemma E, KT75), not ½.

### 2.2 Inertia: every location-free construction is Weil-congruent on its eigen-span

**Theorem NG (b). PROVED.**
- Let S ⊆ Z(F) be a finite set closed under ρ ↦ 1 − ρ̄, consisting of simple zeros. Assume LF and (P₊) on S, and ND on
  span{v_ρ : ρ ∈ S}.
- Then span{v_ρ} decomposes B-orthogonally into:
  - 1 × 1 blocks (on-line ρ), each positive;
  - 2 × 2 blocks [[0, b], [b̄, 0]] with b ≠ 0 (off-line pairs {ρ, 1 − ρ̄}), each of signature (1, 1).
- Hence ν₋(B | span) = #{ρ ∈ S : Re ρ > ½} and ν₊ = #{on-line in S} + #{ρ ∈ S : Re ρ > ½}.
- *Proof.*
  - Block-orthogonality is Lemma N. The diagonal entries of an off-line block vanish by Lemma N with x = y.
  - ND on the span forces b ≠ 0.
  - [[0, b], [b̄, 0]] has determinant −|b|² < 0. Sympy confirms that every Hermitian form making diag(μ, μ̄) symmetric has this shape
    (`y4_finite_lemmas.out`). □
- Weil's zero-side form, evaluated on the coordinates (ĝ(z(ρ)))_{ρ∈S}, has exactly this block structure (Lemma K below, with
  weights m_ρ > 0). Therefore:

> **On its eigen-span, every LF + ND + P₊ construction has the inertia of Weil's form.** Positivity there ⇔ no off-line zero in S.
> This is KT1's "Gram = −Weil by definition" upgraded from a guard to a theorem: whatever a location-free construction is, the sign
> question it poses is Weil's, zero by zero.

- **Multiple zeros.** In the Hochschild realisation, a zero of order m gives a Jordan block (CC 2207.10419 p. 10: "a triangular
  matrix whose diagonal is given by n_ρ terms all equal to −ρ(1−ρ)", CITED-READ).
- **Lemma J (PROVED for m = 2; general m FROM MEMORY, the Gohberg–Lancaster–Rodman canonical form).**
  - Every Hermitian B making J₂(λ) (λ real) symmetric has B₁₁ = 0, so det B = −|B₁₂|². It is therefore either degenerate (ND fails)
    or of signature (1, 1). Sympy: `y4_finite_lemmas.out`.
  - Consequence: on a finite block of the CC realisation, a positive-definite Δ-symmetric form exists **iff** every zero in the block
    is on the line **and simple**.
  - The minimal negative index of a non-degenerate Δ-symmetric form on a block is Σ_{Re ρ>½} n_ρ + Σ_{on-line} ⌊n_ρ/2⌋.

### 2.3 Uniformity: the dichotomy as a theorem

**Theorem NG (c). PROVED (from (a)).**
- If LF, ND and P are proved on 𝔇_LF, 𝔇_ND, 𝔇_P, then every F ∈ 𝔇_LF ∩ 𝔇_ND ∩ 𝔇_P satisfies RH.
- So if the triple intersection contains any zoo fake, one of the three proofs is wrong.
- Quantitative form: if LF is proved on 𝔇_LF and the inclusion μ(Z(F)) ⊆ Ω is proved on 𝔇_Ω, then
  Ω ⊇ ⋃_{F ∈ 𝔇_LF ∩ 𝔇_Ω} μ(Z(F)).

**Corollary C (DH calibration). PROVED from Saias–Weingartner (CITED-SECOND via S4 L10, 0807.0783 Thms 2, 4).**
- DH has ≍ T zeros in every strip ½ < σ₁ < σ < σ₂ < 1 + η_DH.
- So for any vertically translation-invariant Ω (a half-plane or strip condition) proved together with LF on a domain containing DH,
  Ω contains the whole strip ½ < Re ρ < 1 + η_DH.
- **A DH-uniform location-free positivity cannot even reproduce the Euler product's region Re s > 1.**
- This is KT75's and KT4's content, seen from the eigenvector side.

**The observed dichotomy, explained** (§3 has the table): every positivity on record is proved on a domain containing a named fake.
By (c), each such construction must lose LF (or ND) on that fake.
- The location-free ones lose P on ζ unless RH holds, by (a).
- The positive ones are LF on ζ only if an RH-strength completeness statement holds. (In each case on record that statement is RH:
  S4 §11.2, BG Cor 53; Connes p. 37.)

### 2.4 The boundary theorem: no margin at ζ

**Theorem NG (d). PROVED (given the cited inputs).**
- Let F_t (t ∈ (−ε, 0]) be a family in 𝔉 with F₀ = ξ such that F_t is RH-false for a sequence t_k → 0. Let 𝒦 be defined, LF and ND
  on every F_t, with all B_{F_t} on one normed space and ‖B_{F_t} − B_{F₀}‖ → 0.
- Then B_{F₀} is not coercive (there is no c > 0 with B_{F₀} ≥ c‖·‖²).
- *Proof.* Coercivity with constant c and ‖B_t − B₀‖ < c/2 give B_t ≥ (c/2)‖·‖² > 0. An off-line zero of F_{t_k} then contradicts (a). □

Three families satisfy the hypothesis on F_t:
1. **Backward heat**, F_t = H_t for t < 0. Rodgers–Tao (CITED-READ 1801.05914, abstract and Thm 1): H_t has only real zeros iff
   t ≥ Λ, and Λ ≥ 0. So every H_t with t < 0 is RH-false.
2. **Blaschke families.** ξ·Q_{T,η} → ξ locally uniformly as T → ∞, and each member is RH-false. Unconditional.
3. **S1's Pólya homotopy** H_t = (1 − t)ξ* + tΞ. **Corollary H (PROVED, from S1 §G.1 Lemma H′ and §G.5, bb-confirmed in
   REVIEW_S1_DELTA).**
   - S(t) is unbounded, so ρ = Ξ/ξ* has a negative local maximum ρ_c at some x_c.
   - At t_c = 1/(1 − ρ_c) ∈ (0, 1) the two real solutions of ρ = ℓ(t) near x_c merge. For t slightly above t_c there is no real
     solution near x_c.
   - Local conservation of the zero count (Hurwitz) then puts a non-real pair near x_c.
   - **So the homotopy contains RH-false members unconditionally.** They are fakes manufactured from ξ and ξ* alone, with no Euler
     product.
   - Consequence: no LF + ND + P construction exists on the whole homotopy family.

**Consistency checks** with the forms on record:
- Suzuki's screw kernel G_g[a] is trace class (CITED-READ 2206.03682 Thm 1.5, §6.1). So its eigenvalues accumulate at 0, and it is
  never coercive. The COMPUTED min-eigenvalues of G_ζ fall from 3e-9 to 3e-12 as the quadrature is refined (`y4_onset_conv.out`).
- CCM's μ_λ (the lowest eigenvalue of QW_λ) is decreasing in λ (CITED-READ 2511.22755 (3.27)). Under RH it tends to 0 (Cor 3.8).
- (d) says this zero margin is structural, not an accident of normalisation: **any proof of P for ζ must be exact (an identity or a
  sum of squares), not an open-condition estimate.**

### 2.5 Lemma K: the Krein index of Weil's form is the off-line count

Normalisation (CITED-READ CCM 2511.22755 §3, (3.2), (3.19); Suzuki 2206.03682 (3.1), §3.5):
- For g ∈ C_c^∞(ℝ), f = g ∗ g̃ and ĝ(z) = ∫ g(u)e^{izu} du, the zero side is
  Q(g) = Σ_z m_z ĝ(z) conj ĝ(z̄), with the sum over z ∈ Ẑ(F).
- For real z the term is m_z|ĝ(z)|². A conjugate pair {z, z̄} contributes the hyperbolic term 2m_z Re(ĝ(z) conj ĝ(z̄)).
- The arithmetic side is Q = Q_pole + R, where:
  - Q_pole = 2 Re(ĝ(i/2) conj ĝ(−i/2)) (CCM (3.19)), a rank-two hyperbolic term;
  - R = W_∞ − Σ_p W_p is the archimedean part minus the prime part.

**Lemma K. PROVED for N_off < ∞; for N_off = ∞, κ = ∞ is PROVED when only finitely many off-line zeros have Re ρ − ½ ≥ ε for each
ε > 0, and SKETCH otherwise.**
- κ(Q) := ν₋(Q on C_c^∞) = N_off(F).
- The windowed index κ_a (supp g ⊆ [−a, a]) is non-decreasing in a, and κ_a ↑ κ.

*Proof.*
- **(≤)** Let S be the set of off-line z with Im z < 0 (one per hyperbolic term). On the subspace {ĝ(z) = 0 for z ∈ S}, Q equals its
  on-line part, which is ≥ 0. That subspace has codimension ≤ |S|. So any negative-definite subspace has dimension ≤ |S| = N_off.
- **(≥, amplification lemma).** Let S′ = {w₁, …, w_n} be the finitely many off-line points, plus ±i/2 when needed (§2.6).
  1. The functionals h ↦ ĥ(w_k) are linearly independent on C_c^∞, because distinct exponentials are independent. So pick
     h_j ∈ C_c^∞ with ĥ_j(w_k) = δ_jk c_j.
  2. Translate: h_j(· ∓ τ) multiplies ĥ_j(z) by e^{±izτ}. Its modulus at w_j is e^{|Im w_j|τ} for the right sign, and zeros stay
     zeros.
  3. Normalise: g_j := e^{−|Im w_j|τ} e^{−iRe(w_j)(±τ)} h_j(· ∓ τ) and g := Σ g_j. Then ĝ(w_k) = c_k exactly.
  4. The on-line mass Σ_γ m_γ|ĝ(γ)|² is ≤ (Σ_j e^{−|Im w_j|τ} ‖ĥ_j‖_Γ)², and this → 0 as τ → ∞.
  5. Choose c with c_{z̄} = −c_z. Then Q(g) → −2Σ m|c|² < 0 on an n-dimensional space.
- **Infinite case.** Order the off-line zeros by Im. Under the stated finiteness, take S′ to be the top n. The others are damped by
  e^{−δτ}, and the strip sum Σ|ĥ_j|² is finite. Otherwise the zeros near S′ in height must also be handled by localisation in Re z
  (SKETCH).
- **Windows.** Nesting gives monotonicity. The amplification uses support [−τ − c, τ + c], so κ_a ↑ κ. □

Remark (multiplicity): Q counts **distinct** off-line zeros. A zero of order m enters with weight m on one coordinate. Contrast
Lemma J, whose minimal Krein index counts multiplicity.

**Corollary (Weil's criterion, recovered).** RH ⇔ κ = 0. The direction "N_off ≥ 1 ⇒ κ ≥ 1" is also Weil's theorem (CITED-READ as
stated in Suzuki 2206.03682 Thm 1.3 and CCM 2511.22755 §8). That covers the case the SKETCH leaves open.

### 2.6 Theorem HI: the Hodge-index form of the bound

**Theorem HI.**
- (i) **PROVED.** RH ⇒ ν₋(R) ≤ 1.
  - *Proof.* R = Q − Q_pole with Q ≥ 0. −Q_pole has ν₋ = 1, and ν₋ is subadditive. □
- (ii) **PROVED.** If 0 < N_off < ∞, then ν₋(R) ≥ N_off ≥ 2.
  - *Proof.* Restrict to V₀ = {ĝ(±i/2) = 0}, where Q_pole = 0 and R = Q. Run the amplification lemma with ±i/2 added to S′ with
    target value 0; translation keeps zeros. This gives ν₋(Q|V₀) ≥ N_off.
  - N_off is even, because ζ has no real zero in [½, 1): (1 − 2^{1−s})ζ(s) is an alternating series there (CITED-READ, as used in
    Suzuki 2206.03682 p. 25). □
- (iii) Hence **ν₋(R) ≤ 1 ⇒ N_off ∈ {0, ∞}**. With Lemma K's infinite case (SKETCH), **RH ⇔ ν₋(W_∞ − Σ_p W_p) ≤ 1**.
- (iv) **COMPUTED** (§4): ν₋(R_a) = 1 for ζ at every tested a, including a = 0.25. The pole plane alone already supplies one
  negative square.

Reading:
- "The arithmetic part of Weil's form has exactly one negative square, and it is used up by the pole plane." This is the shape of
  the Hodge index theorem.
  - In the function-field case, the fibre classes of C × C span a hyperbolic plane. Hodge index (via Riemann–Roch on the surface)
    makes the form definite on its orthogonal complement. Castelnuovo–Severi then gives RH (FROM MEMORY, not load-bearing; HI above
    is proved without it).
- **What HI isolates.**
  - (α) The independent bound "index forced to 0" that E1 asks for is precisely "ν₋(R) ≤ 1".
  - (β) Its parity step is ζ-specific through "no real zero in (½, 1)". For a quadratic ζ_K that is the Siegel-zero problem, so the
    ζ_K version of HI is Siegel-hard, exactly as CORE's P* paragraph requires.
  - (γ) Any bound ν₋(R) ≤ r < ∞ would give N_off ≤ r: a "finitely many" theorem. That is weaker than RH, and new if ever proved.

---

## 3. How S4, S2, S3, S1 and P2 each meet Theorem NG

| Agent | Construction | Which clause it has | Which it lacks, and why (NG part) | Fake in the proof's domain |
|---|---|---|---|---|
| S4 §12.1 | E(·, ρ) | LF, unconditional (Hecke eigenvector for every zero, S4 R1.3) | P: not normalisable; truncations stay eigen only on the line (BG Cor 53) | — (LF side) |
| S4 §6.2 | BG pseudo-Laplacian S̃_θ, its φ_θ | P (self-adjoint) | LF: off-line zeros are never eigenvalues (Herglotz, O2′) nor resonances (O2″); (c) | EP5 = E(i√5, s): BG's construction applies verbatim (bb REVIEW_S4 §3) |
| S4 §2, KT75 | Lax–Phillips / Maass–Selberg / time delay | (D) dissipative, half-LF | axis at Re w = 1 (Lemma E); (c) quantitative | Blaschke fakes b = 0.8, 0.55 |
| S4 R5.1 | Maass–Selberg form on resonant pairs | LF + P | symmetry (A is not B-symmetric: truncation boundary term); 4β(1−β) ≤ 1 allows every β | — |
| S4 R2.3 | Krein / Pontryagin | LF + ND + symmetry | P, by exactly N_off (Lemma K, now PROVED) | — |
| Connes L3 | δ-Sobolev; cut-off trace formula | P on L²_δ / LF as resonances | LF ("artificially eliminates the non-critical zeros", p. 37); P = Weil | any FE function |
| CC 2106.01715, 2207.10419 | ζ-cycles (Hilbert) / Hochschild Δ (Fréchet) | P (Thm 1.1(i): spectrum ⊆ critical zeros) / LF (Prop 4.2: all non-real zeros, with Jordan blocks) | each lacks the other; Lemma J: P on Δ-blocks ⇔ RH ∧ simple | the restriction map from the strip quotient to the line quotient is injective ⇔ RH (§5 E4, level 2) |
| CCM 2511.22755 | D_log^{(λ,N)}, rank-one perturbation | P at every (λ, N), for any input (QW − ε_N ≥ 0 by construction) | LF only in the limit (Hurwitz), which is RH | DH, whose truncated Weil matrix is also defined (§5 E3) |
| Suzuki 2206.03682 | screw kernel G_g[a] | LF (sum over all zeros, (1.9)) | P ⇔ RH (Thm 1.3); never coercive (trace class): (d) | the kernel is defined for every F ∈ 𝔉 (§4: DH, Blaschke) |
| S2 §7.2, §12 | Knopp family Z_{s₀} | a continuous family through ζ | LP-preservation fails (§12.1), so the index is not monotone in s₀; any FE-uniform positivity runs on every Z_{s₀} (c) | Z_{s₀} itself, if the 7005 run shows an off-line pair (not yet run) |
| S3 §N+1 | χ-tower at the identity; O-mono | monotone local quantities: P-like, but decided by the PNT main term, so zero-blind; the signed sum: LF-like, unsigned | the dichotomy at the level of Euler partial sums | DH pseudo-tower converges to the wrong function (S3 §N+1 §3) |
| S3 §N+1 §4 | missing unitary U_y on the y-crystal | would be LF + P | over ℚ, unitarity of an LF realisation is RH by (a); in FF it exists (finitely many Weil λ) | — |
| S1 §G | Pólya homotopy; ER | the zero ledger is LF | P on the family is impossible: Corollary H; ER-global = "the index returns to 0" | the homotopy's own members H_{t_c+} |
| P2 §2.2, §2.4 | Theorem M margin 2Σ_ρ Re K_L(ρ − s) | LF (every zero), on-line terms Fejér-positive | off-line terms are signed; Lemma D (O28): positive kernel ⇔ no power-saving approximation, a proved instance of the dichotomy inside the Euler-model class | DH (P2 LHB-C calibration) |
| R3 §0 | heat-flow Lyapunov functionals | — | Lemma U: ζ-specific only at t = 0; with (d), the t < 0 side is RH-false (Rodgers–Tao) | DH (same flow) |

---

## 4. Calibration pilot: the Krein index of Suzuki's kernel on ζ, Blaschke fakes and DH (COMPUTED, float64)

**What was computed.**
- G(t, u) = −Ψ_F(|t − u|) + Ψ_F(|t|) + Ψ_F(|u|) on L²(−a, a). This is Suzuki's G_g = Σ_z (e^{izt} − 1)(e^{−izu} − 1)/z², i.e. the zero
  side (CITED-READ 2206.03682 (1.4), (1.9)).
- Its pole part is G₀ = −4[p(t)q(u) + q(t)p(u)], with p = e^{t/2} − 1 and q = e^{−t/2} − 1. This is rank two and hyperbolic
  (derived here from (4.8)).
- R = G − G₀.
- Discretisation: Nyström with Gauss–Legendre nodes, M ∈ {160, 320, 640, 1280}. A negative count uses the threshold
  ev < −10⁻⁹ max|ev|.

**Ψ for general F (derived here; checked).** Let ξ_F = (N/π)^{s/2} Γ((s + k)/2) F, times s(s − 1)/2 if F has ζ's pole, and
−F′/F = Σ b(n)n^{−s}. Then:
  Ψ_F(t) = [4(e^{t/2} + e^{−t/2} − 2) if pole] − Σ_{n≤e^t} b(n)n^{−½}(t − log n)
          + (t/2)[ψ((½ + k)/2) + log(N/π)] + Σ_{j≥0} (1 − e^{−a_j t})/a_j²,   with a_j = 2j + ½ + k.

Checks:
- For ζ it reproduces Suzuki (1.1) to 1e-8.
- Laplace identity ∫₀^∞ Ψ_F e^{izt} dt = −z^{−2}(ξ_F′/ξ_F)(½ − iz) at z = 6i:
  - ζ: 0.0073090 (lhs) vs 0.0073091 (rhs);
  - DH: 0.0228292 vs 0.0228292.
- Ψ_ζ against the zero sum over 400 zeros: the gap is 0.0027, matching the tail estimate 0.0029.
- Files: `y4_psi.py`, `y4_dh.py`, `out/y4_dh.out`.

**Fakes.**
- F_{k,η}: ζ's zero pair ±γ_k is replaced by the quadruple ±γ_k ± iη in the z-plane, i.e. ρ_k → ½ + η + iγ_k and its images.
- DH: coefficients (0, 1, κ, −κ, −1) mod 5, k = 1, N = 5, no pole. b(n) is computed by Dirichlet-series log-differentiation.

**Results** (`out/y4_krein_index.out`, `out/y4_onset_conv.out`, `out/y4_dh.out`, `out/y4_onset_refine.out`):

| model | ν₋(G_a) | ν₋(R_a) | onset of visibility (a) | prediction (Lemma K, HI) |
|---|---|---|---|---|
| ζ | **0** at all a ∈ [0.25, 6] (M ≤ 1280 for a ≤ 0.6; M ≤ 960 at a = 3, 6; M ≤ 320 otherwise; min eig > 0, ↓ with M) | **1** at all a ∈ [0.25, 6] | — | 0 / 1 ✓ |
| F_{1,0.3} (γ₁ = 14.13) | 2 | 3 | (0.4, 0.5], stable for M = 640 and 1280 | 2 / 3 ✓ |
| F_{1,0.1} | 2 | 3 | (0.5, 0.6] at M = 1280; resolution-limited below that | 2 / 3 ✓ |
| F_{1,0.03} | 2 | 3 | (2.0, 2.5] at M = 320; resolution-limited | 2 / 3 ✓ |
| F_{5,0.1} (γ₅ = 32.94) | 2 | 3 | (1.5, 2.0] at M = 320 | 2 / 3 ✓ |
| DH (no pole, R = G) | 0 for a ≤ 1.5; **2 at a = 2.0** (both M); then 10, 15, 16, 19, 26, 33, 36, 42 at a = 2.5, 3, 3.5, 4, 4.5, 5, 5.5, 6 (M = 1280) | = ν₋(G) | ≤ 1.85 at M = 960 (≤ 1.95 at M = 480; one eigenvalue at 1.85, two by 1.90), drifting down with M | ≥ 2 at the 85.70 + 0.3085i pair, then ↑ ∞ ✓ |

Readings:
1. **Lemma K's count is exact where testable.** One moved conjugate pair gives exactly 2 negative squares (ρ and ρ̄ both have
   Re > ½). The pole adds exactly 1 to R. ζ has none, as RH in the verified range requires.
2. **HI calibrates.**
   - ν₋(R_ζ) = 1 from the smallest window on.
   - The Blaschke fake (which keeps the pole) has 3.
   - DH has no pole, so it has no "free" negative square, and its first off-line pair shows as ν₋ = 2 at a = 2.
   - DH's onset (≤ 1.85 at M = 960, drifting down with M) is consistent with KT4's "DH's form first fails at L ≈ 1.713 through the zero 0.8085 + 85.70i" if L = a.
     The normalisations were not cross-checked.
3. **Visibility depends on both height and η; no law.** F₁: a_vis ≈ 0.45 at η = 0.3 and ≈ 0.55 at η = 0.1. F₅ at height 33:
   ≈ 2. DH at height 86 (η = 0.31): ≲ 1.85, so onset is not monotone in height alone (η matters too).
   - The amplification bound of Lemma K (a ≳ log(·)/η) is therefore a crude upper bound, not the law. No law is claimed.
   - Onsets below M = 640 move with resolution. Only the η = 0.3 onset is resolution-stable.
4. **R-label.** Everything here is COMPUTED (float Nyström). A negative Nyström eigenvalue far above the discretisation floor
   (ζ's min-eig ≈ 1e-11 at M = 1280, against the fakes' ≈ 1e-5 at onset) is strong evidence of operator negativity, but it is
   not a certificate.
   - Route to a certificate (not run): fix the eigenvector as a polynomial φ, and enclose ∫∫G φ φ̄ in Arb with a rigorous
     quadrature remainder, as in X1's pipeline.

---

## 5. Escapes, each attempted (obstruction → workaround → attempt, at least two levels)

### E1. Krein / Pontryagin spaces with negative index = N_off, plus an independent bound forcing index 0

- **Level 1.** Is the index really N_off? It is: Lemma K (Weil-type forms; PROVED for finite N_off) and Lemma J (CC LF realisation;
  multiplicity plus Jordan defects). This replaces S4 R2.3's FROM MEMORY claim.
  - New obstruction O-E1a: any bound on κ is a zero count (Lemma K). "Independent" has to mean: derived from the arithmetic side
    without zero input.
- **Level 2.** Split the arithmetic side as Q_pole + R and ask what bound on R suffices. Answer: Theorem HI, "ν₋(R) ≤ 1".
  - Attempt with the archimedean part as the positive part: fails. W_∞ alone has ≈ 2Lr₀/π negative directions on window L (KT5,
    CITED via KT_INDEX row KT5), and the primes must cancel them. That is (Precision).
  - Attempt with Connes–Consani's finite-rank control: W_∞ ≥ (Sonin trace) − c|ĝ(0)|², i.e. a rank-one correction (CITED-SECOND via
    R4 §1.1, 2006.13771 Thm 1). It holds only for support < log 2, where there are no primes. There it gives
    only the weak form ν₋(R_a) ≤ 2 (a rank-one correction, on CC's codimension-one subspace ĝ(−i/2) = 0). §4 finds ν₋ = 1 at
    small a. Beyond log 2 the prime operators T(n) (CCM (3.20)) are not finite rank.
  - New obstruction O-E1b: there is no finite-rank structure in the prime part.
- **Level 3.** Where does HI come from in the function-field case? From the Hodge index theorem via Riemann–Roch on C × C. Over ℤ,
  Connes–Consani's Riemann–Roch for Spec ℤ̄ is a curve-level statement (CITED-READ, 2205.01391 abstract only). The surface version
  is missing.
  - This is CORE's **(Sign source over Z)** ("a scale Riemann–Roch …").
- **Calibration** (§4): ζ 1; Blaschke fake 3; DH ≥ 2 and growing.
  - Analytic: Z_Γ (cocompact, genus 2, λ₁ < ¼; KT63's one-pair object) has no pole, and λ₀ = 0 and λ₁ each give a hyperbolic plane.
    So ν₋(R_Γ) ≥ 2 and HI fails on it, as it should.
  - EP5 has a pole and infinitely many off-line zeros, so ν₋(R) = ∞.
  - Knopp: not a calibrator unless the 7005 run makes it RH-false.
- **Outcome.** LOCATED. The required bound is exactly HI. Its source would be a surface Riemann–Roch / Hodge index over ℤ. First test
  RUN (calibration ✓). **Next:** certify ν₋(R_a) = 1 and ν₋(G_{F,a}) = 2 in Arb at one window (a = 1, F_{1,0.3}). This gives a
  calibration certificate for the zoo, not an RH step.

### E2. de Branges chains with a monotone parameter

- **Level 1, the Chain lemma (PROVED).** For nested test spaces V_a ⊆ V_{a′}, ν₋ is non-decreasing. So every window, de Branges or
  canonical-system chain (Suzuki's a, CCM's λ, X1's L) propagates negativity outward and never positivity. CCM (3.27) is the
  instance: μ_λ is decreasing.
  - New obstruction O-E2a: the monotonicity runs in the wrong direction.
- **Level 2.** Look for a flow with **non-increasing** index (complex-zero-decreasing operators) that ends at ζ.
  - Forward heat qualifies (de Bruijn; Pólya, CITED-READ via Rodgers–Tao p. 2), but it starts at ζ and moves away.
  - The universal LP-preservers are exactly the universal factors, and none maps an RH-known base to Ξ (S1 Lemmas P1/P2, bb PASS).
  - The Knopp flow is not an LP-preserver (S2 §12.1, bb PASS).
  - New obstruction O-E2b: a **non-universal**, index-non-increasing family ending at ζ is needed. By NG (c) its index-decrease
    must use P*, because the Blaschke and homotopy fakes sit in every universal class.
- **Level 3.** Krein's extension problem: positivity on [−2a, 2a] admits positive extensions, parametrised by a Schur/Weyl-disk
  parameter. ζ's extension is one particular point, fixed by the primes beyond e^{2a}. Keeping it inside the disk at every step is
  exactly (Precision)'s missing inductive step (KT66/68/69, KF-1's Krein layer flow).
- **Outcome.** LOCATED at (Precision). Calibrated on Knopp (no monotone index) and heat (monotone, wrong side; ζ is on the boundary,
  NG (d)).

### E3. Connes's semilocal trace formula / CCM zeta spectral triples, with growing S

- **Level 1.** CCM (CITED-READ 2511.22755 Thm 1.1/5.10, §7–§8):
  - D_log^{(λ,N)} is self-adjoint in the inner product QW_λ^N − ε_N, for **any** input. The minimal eigenvalue is subtracted by
    construction.
  - All zeros of ξ̂ are real (CvS's Carathéodory–Fejér extension).
  - RH would follow from convergence (§7, §8). The missing steps are simple-even ε_λ, and k_λ approximating ξ_λ.
  - Suzuki proved simple-even for small a (CITED-SECOND via R4 §1.2).
  - So **P is proved on a domain containing DH**: DH's truncated Weil matrix exists, and DH's Weil-type form has negative
    directions from a ≲ 1.85 on (§4, Suzuki-kernel version; CCM's QW_λ for DH was not computed).
  - By NG (c), LF can only hold in the limit, and the limit must fail on DH.
- **Level 2.** Where must it fail? NG predicts: at the window where κ_a(DH) jumps (a ≈ 1.8–1.9, §4). The real spectrum of
  D_log[DH] cannot track 85.70 ± 0.3085i. There the minimal eigenvector of the DH form becomes the hyperbolic direction of that pair.
  - This is the "DH's W(a, π, λ_a)" question R4 left open, now with a predicted failure window.
  - New obstruction O-E3: on ζ, the convergence statement is lim μ_λ = 0 from above (CCM Cor 3.8), i.e. Weil positivity. That is
    (Precision) again.
- **Outcome.** LOCATED. **First test (named, not run): CCM's Theorem 5.10 construction on DH's QW_λ^N at log λ ∈ [1.5, 2.2].**
  Expected failure: a real eigenvalue near 85.70 that does not converge as N grows, or a ground-state degeneracy where ε crosses 0.
  Cost: CC's matrix formulas (Props 4.1–4.3) with DH coefficients. About a few hours of development; compute small.

### E4. Positivity from arithmetic (Hecke, Euler) rather than analysis

- **Level 1.** Arithmetic positivities on record (Rankin–Selberg, Landau, de la Vallée-Poussin's 3-4-1, Hecke-equivariant
  Maass–Selberg) are all edge-confined (S4 R1.3, S3 §N+1 level 2b, S4 R3.1).
  - By NG (c) the escape needs a proof of P whose domain excludes every fake. Positivity proved "per object" for a class of
    arithmetic objects whose zetas lie in P*.
  - The function-field template: LF by Lefschetz (Frobenius on H¹ sees every zero, unconditionally); P by Rosati/Hodge index; domain
    = curves, which contain no fakes (FROM MEMORY, not load-bearing).
- **Level 2.** Over ℚ, the two Connes–Consani realisations are the two halves.
  - ζ-cycles (Hilbert; spectrum ⊆ critical zeros, CITED-READ 2207.10419 Thm 1.1(i)).
  - Hochschild Δ = H(1 + H) on S(ℝ*₊)/closure(range Tr∘Δ). This sees all non-real zeros, with Jordan blocks, as finite blocks Π(N)
    of rank O(log N) (CITED-READ p. 10).
  - Attempt: transport the Hilbert structure along the restriction map (strip quotient → line quotient). That map is injective
    **iff** RH (PROVED: if ρ is off-line, f = ζ_*(z)h(z)/(z − z_ρ) restricts into the line ideal but has f(z_ρ) ≠ 0). Tautological.
  - Attempt: put a Δ-symmetric form on each block directly. By Lemma J it is positive iff the block is RH and simple. The question
    localises to finite dimensions, with no source for the sign.
- **Level 3.** The missing ingredient is an intersection pairing on the Hochschild side that is positive for arithmetic reasons.
  That is again HI's surface Riemann–Roch.
- **Outcome.** LOCATED at (Sign source over Z). New in this memo: on the CC LF blocks, positivity ⇔ RH ∧ simplicity. So the
  Hilbert–Pólya positivity for the CC realisation is **stronger** than RH: it also needs simple zeros.

---

## 6. Combine (asset ledger pairings)

- **Y4 × X1** (full-class Weil λ_min certificates at L = 1, 17/16, 1.15). An X1 certificate is a windowed κ_L = 0 statement, and
  it implies ν₋(R_L) ≤ 1. Pairing: X1's Arb pipeline plus §4's kernels give certified Krein indices for the zoo (Blaschke 2/3; DH 2
  at the 85.70 pair). These are calibration certificates. **Recommended**: cheap and useful.
- **Y4 × Y2** (cluster clause). Lemma K counts **distinct** off-line zeros, clusters included, with no isolation hypothesis. A
  windowed index certificate excludes every visible off-line zero, clustered or not. The bottleneck moves from isolation (P2
  M3-iso) to visibility length: §4 shows onset grows with height (height 14, η 0.3 → 0.45; height 33, η 0.1 → ≈ 2; height 86, η 0.31 → ≲ 1.85). Hand to Y2.
- **Y4 × S1** (Lemma H′, ER). Lemma DS (below) says collisions that eject a pair need opposite Krein signature. With Corollary H,
  the homotopy is a certified fake-generator: S1's Arb-certified departures (DH at t_c ∈ (0.80, 0.85], EP5 at (0.68, 0.72]) are
  already certificates that H_t is RH-false.
- **Y4 × KT63** ("finitely many ⇒ none"). HI gives "ν₋(R) ≤ 1 ⇒ N_off ∈ {0, ∞}". The failing brick on Z_Γ is "λ₀ is a zero, not a
  pole". KT63 rules the pole out as a *sole* failing datum, so HI is not offered as a KT63 mechanism. Recorded so a gate does not
  over-read it.
- **Y4 × CORE (Sign source over Z) and FF-1.** HI is the exact over-ℚ statement that the Hodge index theorem would supply. Seen not
  pursued: whether FF-1's three missing pieces map one-to-one onto HI's hypotheses.
- **Y4 × S4 KT75 / Corollary C.** KT75's two calibrators (Blaschke, DH) become, via NG (c), a quantitative statement: no
  DH-uniform inclusion beats Re s > 1 + η_DH.
- **Y4 × S2 Knopp.** If the 7005 run (S2 §12.3, skipped) shows an off-line pair for s₀ < 0, Knopp becomes a fourth family for
  NG (d), the "closest fake" version of Rodgers–Tao. Seen not pursued.
- **Y4 × P2 Lemma D.** O28 is the dichotomy proved inside the Euler-model class. Seen not pursued: whether Lemma D generalises to
  every LF-sum with a kernel.

**Lemma DS (definite-type stability). PROVED (finite dimensions; isolated finite-multiplicity eigenvalues the same way).**
- Let B_s and A_s depend continuously on s, with A_s B_s-symmetric. Let λ₀ be a real eigenvalue of A_{s₀} such that B_{s₀} is
  definite on its generalised eigenspace E₀.
- Then for s near s₀ every eigenvalue of A_s near λ₀ is real.
- *Proof.* The Riesz projection P_s onto the eigenvalues near λ₀ is continuous. B_s stays definite on ran P_s, by openness. A
  non-real eigenvector in ran P_s would be neutral (Lemma N). □
- So every collision that ejects a pair (S1 Lemma H′(c), S2's Knopp mechanism) is a collision of opposite Krein signatures.

---

## 7. Table: obstruction | workaround | outcome | next

| # | Obstruction | Workaround attempted | Outcome | Next |
|---|---|---|---|---|
| 1 | "LF or P, never both" (S4 §12.1, a survey) | state as a theorem with a class | **WORKS**: Theorem NG (a)–(d), class = all constructions; (b) inertia = Weil; (c) fake-free domain; (d) no margin | bb review; KT-LF candidate (below) |
| 2 | Krein index "= #off-line zeros" was FROM MEMORY (S4 R2.3) | amplification lemma | **WORKS**: Lemma K (finite N_off PROVED; infinite case SKETCH under accumulation); COMPUTED 2 per moved pair | write out the infinite case |
| 3 | Independent bound forcing index 0 | split off the pole plane | **PARTIAL**: Theorem HI, RH ⇒ ν₋(R) ≤ 1 ⇒ N_off ∈ {0, ∞}; calibrated (ζ 1, Blaschke 3, DH ≥ 2) | Arb-certify one window; HI's source = surface RR (Sign source over Z) |
| 4 | Archimedean positive part for HI | KT5 count; CC rank-one Sonin control | **FAILS** beyond support log 2 (prime operators not finite rank) | none |
| 5 | Chain monotonicity (de Branges / windows) | Chain lemma; index-non-increasing flows | **FAILS** (wrong direction; universal flows excluded by S1 P1/P2; Knopp non-monotone) | non-universal flow using P* |
| 6 | Semilocal / CCM limit | P is free (QW − ε); NG (c) | **LOCATED**: LF only in the limit, which is (Precision); failure on DH predicted at a ≈ 1.8–1.9 | run CCM on DH (hours of development) |
| 7 | Arithmetic positivity | CC ζ-cycles × Hochschild; restriction map; per-block forms | **FAILS** as a sign source; NEW: CC-block positivity ⇔ RH ∧ simplicity (Lemma J) | (Sign source over Z) |
| 8 | Margin of ζ's positivity | NG (d) via Rodgers–Tao, Blaschke, Corollary H | **WORKS** as a no-go: no coercive LF positivity, norm-continuous along any of the three families | — |
| 9 | Pólya homotopy as a positivity carrier (S1) | Corollary H | **FAILS**: the family contains RH-false members unconditionally | — |
| 10 | Visibility length a_vis(η, γ) | Nyström study, M ≤ 1280 | **PARTIAL**: finite onset, weak in η, strong in height; no law | resolution study at larger M; Arb |
| 11 | Float only (R-label) | resolution doubling, noise floor | COMPUTED, not CERTIFIED | X1-style Arb Gram |

**KT candidate (numbering is the user's call): KT-LF (location-free eigenvector test).**

> A construction offered as a Hilbert–Pólya-type sign source must state, for each of LF, ND and P (or (D)/(Ω)), the domain on which
> its proof is valid. It must name, for every zoo fake in the triple intersection, the clause that fails there and at which step.
> The intersection must be fake-free (NG (c)).
>
> It must also say why its positivity is exact rather than an open-condition estimate. Norm-continuity along backward heat, Blaschke
> moves or the Pólya homotopy makes coercivity at ζ impossible (NG (d)).
>
> Calibrators:
> - the Blaschke fake F_{1,0.3}: Krein index 2, and 3 with the pole;
> - DH: index ≥ 2 from a ≈ 2;
> - the homotopy members H_{t_c+} (Corollary H).
>
> Escape: P proved per arithmetic object, on a class whose zetas lie in P*. Equivalently, a proof of HI.

---

## 8. NEW ASSETS and NEW BLOCKERS (one line each, file:line in this memo)

NEW ASSETS:
- A1 Theorem NG (a)–(d), the location-free eigenvector no-go, class = all constructions — Y4/memo.md:118
- A2 Lemma K, Krein index of Weil's zero-side form = #distinct zeros with Re ρ > ½ (amplification lemma) — Y4/memo.md:214
- A3 Theorem HI, RH ⇒ ν₋(W_∞ − ΣW_p) ≤ 1 ⇒ N_off ∈ {0, ∞} (Hodge-index form; parity via no real zeros) — Y4/memo.md:243
- A4 Lemma J, positive Δ-symmetric forms on Connes–Consani blocks ⇔ RH ∧ simple zeros (m = 2 PROVED) — Y4/memo.md:147
- A5 Corollary H, S1's Pólya homotopy contains RH-false members unconditionally — Y4/memo.md:187
- A6 Lemma DS, ejecting collisions need opposite Krein signature — Y4/memo.md:464
- A7 Krein-index instrument: general arithmetic-side Ψ_F (checked) + Nyström inertia for ζ / Blaschke / DH — Y4/memo.md:291
- A8 Corollary C, DH-uniform inclusion cannot beat Re s > 1 + η_DH — Y4/memo.md:162

NEW BLOCKERS:
- B1 Lemma K's infinite case with positive accumulation of Re ρ − ½ is SKETCH — Y4/memo.md:230
- B2 HI needs an independent proof of ν₋(R) ≤ 1, i.e. a surface Riemann–Roch / Hodge index over ℤ (= Sign source over Z) — Y4/memo.md:353
- B3 CCM-on-DH failure test not run (needs CC matrix formulas with DH coefficients) — Y4/memo.md:398
- B4 no visibility-length law; onsets below M = 640 are resolution-limited — Y4/memo.md:339
- B5 the pilot is float (Nyström); no Arb Gram certificate — Y4/memo.md:343

---

## 9. Lean statement layer (for the lead: leanlock + plain lean; nothing built here, nothing run)

The statements are finite and algebraic. The analytic content of Lemma K, HI and NG (d) is not formalised. R-vac check: every
hypothesis is used in the intended proof, there are no junk values, and the binders range only where the statement is true.

```lean
import Mathlib

open Matrix

/-- Lemma N (neutral eigenvectors): if A is B-symmetric (Aᴴ B = B A) and A x = μ x, A y = ν y,
    then (conj μ - ν) ⟨x, y⟩_B = 0, where ⟨x, y⟩_B = star x ⬝ᵥ (B *ᵥ y). -/
theorem y4_neutral_eigen {n : ℕ} (A B : Matrix (Fin n) (Fin n) ℂ) (hsym : Aᴴ * B = B * A)
    (x y : Fin n → ℂ) (μ ν : ℂ) (hx : A *ᵥ x = μ • x) (hy : A *ᵥ y = ν • y) :
    (star μ - ν) * (star x ⬝ᵥ (B *ᵥ y)) = 0 := by
  sorry

/-- Theorem NG (a), finite form: PSD form + B-symmetric A + eigenvector x not in the radical
    (some y with ⟨x, y⟩_B ≠ 0) forces a real eigenvalue. -/
theorem y4_lf_nd_psd_real {n : ℕ} (A B : Matrix (Fin n) (Fin n) ℂ) (hB : B.PosSemidef)
    (hsym : Aᴴ * B = B * A) (x y : Fin n → ℂ) (μ : ℂ) (hx : A *ᵥ x = μ • x)
    (hnd : star x ⬝ᵥ (B *ᵥ y) ≠ 0) : star μ = μ := by
  sorry

/-- Lemma J (m = 2): a Hermitian form making the Jordan block J₂(l), l real, symmetric has B 0 0 = 0,
    so it is degenerate or has negative determinant (signature (1,1)). -/
theorem y4_jordan2_indefinite (l : ℝ) (B : Matrix (Fin 2) (Fin 2) ℂ) (hB : B.IsHermitian)
    (h : (!![(l : ℂ), 1; 0, (l : ℂ)])ᴴ * B = B * !![(l : ℂ), 1; 0, (l : ℂ)]) :
    B 0 0 = 0 ∧ (B.det ≠ 0 → B.det.re < 0) := by
  sorry

/-- Theorem NG (b) / Lemma K in coordinates: a finite Weil-type form with positive on-line weights and
    m hyperbolic (off-line) terms is nonnegative everywhere iff there are no off-line terms. -/
theorem y4_weil_finite_nonneg_iff (n m : ℕ) (w : Fin n → ℝ) (hw : ∀ j, 0 ≤ w j)
    (h : Fin m → ℝ) (hh : ∀ k, 0 < h k) :
    (∀ (x : Fin n → ℂ) (y z : Fin m → ℂ),
        0 ≤ ∑ j, w j * Complex.normSq (x j) + ∑ k, h k * (2 * (y k * star (z k)).re)) ↔ m = 0 := by
  sorry

/-- Lemma K (≤) in finite dimensions: a form that is PSD plus m hyperbolic terms 2 Re(ℓ_k v · conj(r_k v))
    has every negative-definite subspace of dimension ≤ m. -/
theorem y4_index_le_hyperbolic {N m : ℕ} (P : Matrix (Fin N) (Fin N) ℂ) (hP : P.PosSemidef)
    (ℓ r : Fin m → (Fin N → ℂ) →ₗ[ℂ] ℂ) (W : Submodule ℂ (Fin N → ℂ))
    (hneg : ∀ v ∈ W, v ≠ 0 →
      (star v ⬝ᵥ (P *ᵥ v)).re + ∑ k, 2 * ((ℓ k v) * star (r k v)).re < 0) :
    Module.finrank ℂ W ≤ m := by
  sorry
```

Notes for the lead:
- `y4_neutral_eigen` uses no Hermitian hypothesis, deliberately. The identity is purely algebraic.
- `y4_lf_nd_psd_real` uses `hB` twice: through `PosSemidef.dotProduct_mulVec_zero_iff` for x, and through Hermitian-ness to move B
  across. It uses `hnd` for the contradiction. If the Mathlib name differs on the pinned version, the statement is unchanged.
- `y4_index_le_hyperbolic`: the proof is W ⊓ ⨅ ker ℓ_k = ⊥, together with codimension ≤ m.

Telperion: no step here was certificate-shaped at the precision a certificate would need, so no Telperion verb was run. The Arb route
for B5 is described in §4 (4).

---

## 10. Files (md5)

| file | md5 | what |
|---|---|---|
| Y4/scripts/y4_psi.py | d0dc9ac6390964033f49a83533aa918c | Suzuki Ψ for ζ (1.1), vectorised; self-checks |
| Y4/scripts/y4_krein_index.py | 2a9752d8534c354360b30bfe0a99263b | Nyström inertia of G and R; ζ and Blaschke fakes |
| Y4/scripts/y4_onset_conv.py | 84b8e80a3d004994ad09187bc4c4829e | resolution study of onsets (M ≤ 1280) |
| Y4/scripts/y4_dh.py | ab056a9cb16908118aa40347913cdd42 | general arithmetic-side Ψ_F; Laplace checks; DH inertia |
| Y4/scripts/y4_onset_refine.py | 56c7f5866debe27ed33778f3a4622934 | DH onset refinement; ζ at M = 960 |
| Y4/scripts/y4_finite_lemmas.py | 097df0d7a11a316d41c2522694778b85 | sympy: J₂ and diag(μ, μ̄) symmetric forms |
| Y4/out/y4_krein_index.out | 64af6fd11fd36cb74e7372b534fdda0a | output of y4_krein_index.py |
| Y4/out/y4_onset_conv.out | a888158fcc3cc54ae331c87bd1b3560b | output of y4_onset_conv.py |
| Y4/out/y4_dh.out | 8165a98ee767d661d2d5252a54ff765d | output of y4_dh.py |
| Y4/out/y4_onset_refine.out | f54d7be0da6e28beac87ba5499595110 | output of y4_onset_refine.py |
| Y4/out/y4_finite_lemmas.out | 6511d78fff46532ae5f2b9d187c1975a | output of y4_finite_lemmas.py |

---

## 11. Addendum (2026-11-01): Y0's Lemma K (the Weil index κ(L)), folded in

Source: dq1/Y0/matrix_v2.md §3 Q1, read at md5 da0c2481. The lead's relay cited 0b6d5a01, so the file has changed since.
To avoid a name clash, Y0's lemma is called **K_Y0** here; "Lemma K" stays §2.5's.

**11.1 How the two lemmas fit.**
- K_Y0 (i), monotone, is this memo's Chain lemma (§5 E2).
- K_Y0 (ii) is the upper half of §2.5. Y0 has κ(L) ≤ 2N_{γ>0} + N_real counted with multiplicity, and κ⁺(L) ≤ N_off in the real-even
  sector. §2.5 sharpens this to **distinct** zeros: a zero of order m enters on one coordinate.
- §2.5's amplification lemma supplies the **lower half in the limit**: sup_L κ(L) = N_off^{distinct} when N_off < ∞, clusters
  included. Y0 lists this lower bound as the missing piece ("O-II … exactly the missing LOWER bound"). K_Y0 (iv), a reach bound at
  fixed L, is a different and still open statement. Amplification gives no reach: its support grows like τ.
- **Normalisation.** Y0's L (supp g ⊂ (−L, L), W_L(g) = Σ ĝ(γ)conj ĝ(γ̄)) is Suzuki's a used in §4. §4's DH onset (≤ 1.85 at M = 960,
  drifting down with M) is a resolution-limited **upper bound**. It is consistent with W1/X1's certified DH witness at L = 1.75,
  whose even-sector value is ≤ −2.2e−23 (X1/memo.md:754–757 via Y0), and with KT4's 1.713. A negativity of 1e−23 is far below §4's
  Nyström floor (min-eig of order 1e−9 at M = 960), so the float pilot cannot see it.

**11.2 The lead's three questions.**
1. **Is κ(L) the right integer for a Pontryagin realisation? Yes, with two qualifications.**
   - Completing C_c^∞(−L, L)/rad W_L under W_L gives a Pontryagin space Π_{κ(L)}. This is equivalently Krein–Langer's class G_{κ(L)}
     for Suzuki's screw function restricted to (−2L, 2L) (the κ = 0 case is CITED-READ 2206.03682 §1; the κ-classes are FROM MEMORY).
   - (a) It counts **distinct** off-line zeros, and only the ones visible at L. The limit sup_L κ(L) is the full count (§2.5).
   - (b) A realisation whose eigenvectors carry multiplicity, such as the Connes–Consani Hochschild blocks, has a different
     minimal index: multiplicity plus Jordan defects (Lemma J). κ(L) is the integer with a prime-side formula, and that is why it is
     the one to certify.
2. **What independent bound forces κ ≡ 0? Only a global one.**
   - Windowed parity fails. One member of a conjugate pair becomes visible before the other. Examples (COMPUTED): DH at M = 960 has
     κ(1.85) = 1 and κ(1.90) = 2; F_{1,0.1} at M = 320 has κ(1.0) = 1.
   - Windowed HI gives only ν₋(R_L) ≤ 1 ⇒ κ(L) ≤ 3.
   - The global form forces κ ≡ 0: sup_L ν₋(R_L) ≤ 1 ⇒ N_off = 0 (Theorem HI, finite case PROVED).
   - By NG (d) the bound cannot be an open-condition induction from L to L + δ. That is Y0's B92, now explained: ζ has zero margin.
   - The natural source of a global bound is a Hodge index over ℤ, i.e. (Sign source over Z).
3. **Can κ be computed or certified from the prime side alone? Yes, and the pilot already did it in float.**
   - §4 computed DH's index from DH's coefficients alone: the general Ψ_F formula, Laplace-checked, with no zero input. So did
     K_Y0 (v).
   - Advice for Y0's 192-mode Arb run:
     - (a) A certified lower bound κ(L) ≥ q needs only a **q-dimensional** negative-definite subspace. Search for it in float, then
       certify the q × q compressed Gram negative definite with an Arb LDLᵀ. That is far cheaper than full inertia. Full signature
       (IntervalGramInertia) is needed only for an exact count on the class. Even then, a finite class certifies only a lower bound
       for κ(L).
     - (b) Add **L = 2.0**. There §4 shows DH's two negative eigenvalues at about −1e−4, resolution-stable for M = 640 and 1280. That
       certificate needs ~30 digits, not 3072 bits. Keep L = 1.70–1.80 for the onset side: §4's float sees nothing there, so the Arb
       result will be the only evidence.
     - (c) Controls on the same class: ζ, with κ(L) = 0 and ν₋(R_L) = 1; the Blaschke fake F_{1,0.3}, with κ = 2 for L ≥ 0.5. These
       turn the run into a calibration of HI as well.

**11.3 Effect on the verdict.** None. K_Y0 and §2.5 together are the Pontryagin integer of E1, PROVED in both directions in the limit
(finite N_off). The escape still needs a global bound (HI). New pairing: **Y4 × Y0 Q1**, a certified DH index at L = 2.0 plus
controls, as the zoo calibrator for KT-LF.

conjecture1_proved = False. Nothing in this memo is progress on RH.

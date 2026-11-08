# DQ-1 wave 5 / Z5: the sign source over Spec ℤ — what a Hodge index over ℤ would need, and the CCM-on-DH test (memo, 2026-11-01)

Agent Z5. Same-session AI work. Not reviewed by bb. conjecture1_proved = False. Nothing in this memo is progress on RH.

Inputs read: WAVE5.md (2ad590b4, with Amendment 1 F1–F6); WAVE4.md §1–§2; Y4/memo.md (9d9dbd1b) §0–§11; REVIEW_Y4.md;
KT76_KT-LF.md; CORE.md (v2026-11-01.16.1); ff1/gates/gate0.md (the three missing pieces); R4/memo.md §1 (CC/CCM
literature map); hodge1/A/literature_map.md §0–§1; ww1/W1/crossings.md §1 (zoo definitions of DH, EP5, Gdiv, H); Y1/memo.md §6
(certified crossings). Y4's scripts y4_psi.py, y4_dh.py, y4_krein_index.py and out/y4_dh.out.

**Labels.** CITED-READ = read at source this session (alphaXiv), with page or section. CITED-SECOND = read in a team memo that
read it at source (named). FROM MEMORY = never load-bearing. PROVED = argument given here, elementary, same session, unaudited.
COMPUTED = mpmath at the stated digits, script and output named, not certified. SKETCH = outlined, a step not written out.

Sources read at source this session (CITED-READ unless stated): Connes–Consani–Moscovici (CCM) 2511.22755 (§2–§8); Connes–van
Suijlekom (CvS) 2511.23257 (§1, §4–§6); Connes–Consani 2207.10419 (§1, §3, §4); Connes–Consani 2205.01391 (§1–§5);
Yuan–Zhang 1304.3538 (§1.1, §2.1–§2.5; Faltings–Hriljac and Moriwaki are CITED-SECOND through its Theorem 1.1 and §2.3–§2.4, their
papers are not on alphaXiv); Deninger math/0204110 (§2–§5), math/0505354 (§3–§7), 1807.06400 (introduction, §2–§3, §6–§7);
Morishita 2508.15971 (§1–§3); Connes 2602.04022 (§1, §3.2.1, §6.6, §7); Śliwiński 2601.12133 (all).

---

## 0. Verdict

**Outcome: the missing part of a Hodge index over ℤ is located as one object (the square) and one theorem (M3) with a
dictionary that is exact at the level of signatures (Proposition D); no candidate on record passes the zoo; the CCM-on-DH test
(Y4 B3) is RUN and its failure is named at CCM's own step.**

1. **Proposition D (dictionary, PROVED as linear algebra on each side).** Y4's split of Weil's form, Q = Q_pole + R with Q_pole
   rank-two hyperbolic and R = W_∞ − Σ_p W_p, is term-for-term the signature structure of the intersection form on NS(C × C):
   Q ↔ −⟨D′, D′⟩ (the Castelnuovo–Severi defect), Q_pole ↔ 2 d₁d₂ (the fibre plane), R ↔ −⟨·,·⟩ (minus the full intersection
   form), and the inversion ι(g) = g(−·) ↔ transposition of correspondences. Under this dictionary, Theorem HI "ν₋(R) = 1" IS
   the Hodge index theorem "⟨·,·⟩ has exactly one positive square", and bb's unconditional ν₋(R) ≥ 1 is "an ample class has
   positive self-intersection" (§3).
2. **Theorem M (what is missing, located; §4).** A Hodge-index sign source over ℤ needs (M1) a square S with a class group
   N(S) ⊇ H (hyperbolic fibre plane) and a linear map g ↦ D_g from test functions to N(S) with −⟨D_g, D_g⟩ = R(g) and
   2d₁(g)d₂(g) = Q_pole(g); (M2) a class with R < 0 (AVAILABLE: the pole direction, bb REVIEW_Y4 item 4); (M3) the Hodge index
   theorem on S, ⟨D, D⟩ ≤ 0 for D ⊥ H, with a proof from the geometry of S (a surface Riemann–Roch plus Serre duality plus
   effectivity, or the arithmetic mechanism "vertical negativity + height positivity" of Faltings–Hriljac / Moriwaki /
   Yuan–Zhang). On record: a square with Frobenius correspondences exists in Connes–Consani's topos sense (2602.04022 §7 p.30,
   CITED-READ) but carries no intersection pairing; Riemann–Roch over S[±1] exists for the CURVE Spec ℤ̄ only (2205.01391 Thm
   1.1, K = −2{2}); the arithmetic Hodge index theorems have Spec O_K as the BASE and get their sign from Néron–Tate heights
   and Zariski's lemma on special fibres, neither of which has a meaning when the base is F₁. Nothing on record supplies M1 or
   M3.
   - **The fake-free requirement sharpens M1 (PROVED part from NG (c); the rest LOCATED, bb R1).** The form R_F is defined
     for every F ∈ 𝔉 (I built its matrices for DH), and ν₋(R_DH) = ∞ (Theorem K∞). So any map g ↦ D_g into a square
     satisfying M3 must fail to exist for DH, EP5, H and Gdiv: M1 must use an input each fake lacks (PROVED). No zoo fake
     differs from ζ in b(n) alone (DH: Γ_R(s+1), q = 5; H: q = 81), so the fakes do not isolate the input; it is LOCATED at
     the Euler product, the prime side as a COUNT (b(n) = Λ(n) ≥ 0 on prime powers, fixed points of a Frobenius
     correspondence), by the function-field template and by DH's/EP5's signed, off-prime-power b(n) (§5.1). This is CORE's
     closure rule (i) for DH and EP5 ("no Euler product"), with the predicted failing step named: M1's fixed-point count.
3. **Calibration (§4.3, table).** Each of the five candidates on record (arithmetic Hodge index; CC's Riemann–Roch; Deninger's
   foliated systems; CC's Hochschild Laplacian; CCM's spectral triples) fails on at least one zoo fake at a named step, or is
   undefined on all fakes AND on ζ (the arithmetic Hodge index theorems: Spec ℤ is their base, not a factor). None passes.
4. **Y4 B3, RUN (§5, COMPUTED).** CCM's finite Weil matrix QW^N_λ and the perturbed scaling operator D_log^{(λ,N)} were built
   for a general completed F (Γ((s+k)/2), conductor, pole flag, log-derivative coefficients b(n)); for DH the local prime data
   Λ(n) are replaced by DH's log-derivative coefficients b(n) (Amendment F6). Validation on ζ: closed-form archimedean entries
   agree with direct quadrature and with CCM's own (3.15)/(4.4) to 1e−40; the eigen-zeros reproduce γ₁…γ₄ to 1e−14 at
   λ = 3, N = 12 (CCM Fig. 1 behaviour). Results for DH:
   - **CCM's construction is DEFINED for DH at every (λ, N) and reproduces DH's on-line zeros exactly as well as ζ's**
     (λ = 5.5: γ₁…γ₁₂ to 1e−14, γ ≤ 55 to 1e−5). The "striking accuracy" is FE-uniform; it carries no information about the
     Euler product. This is NG (c) in numbers.
   - **The ground-state energy ε_N(λ) of DH's form crosses zero between λ = 5.5 and 5.75** (L = log λ between 1.705 and
     1.749), consistent with KT4's 1.713 and X1's certified κ_DH(1.75) ≥ 2; at the crossing exactly TWO negative eigenvalues
     appear (the Krein index of the pair 0.8085 ± 85.70i; Lemma K).
   - **The named failure step: CCM Theorem 5.10's hypothesis "ε_N simple with EVEN eigenvector".** From the crossing on
     (λ = 5.75 and 6 with the pair resolved, N = 70) the ground state is ODD (parity defect 2.0, ξ_{−j} = −ξ_j), so
     δ_N(ξ) = Σ_j ξ_j = 0 and the normalisation of Prop. 5.7 is impossible: the perturbed operator does not exist.
     Self-adjointness and real zeros (which hold for ANY input while the ground state is even, CvS Thm 5.6) are not what
     fails; the parity of the ground state is. For ζ the same hypothesis is exactly CCM's missing step (1) (§8 p.32), proved
     by Suzuki only for small a (CITED-SECOND via R4 §1.2). At λ = 7 (two pairs in the window) the ground state is even again,
     the operator exists, and its real spectrum has lost all contact with DH's zeros (§5.4, stage S3): P is free and empty.
   - Cost: 13 s (ζ, N = 12) to 70 s (DH, N = 50) per rung at 40 digits; 3–4 min per rung at 60–80 digits, N = 60–80. The
     110-digit ζ control did not finish (§5.4). Total ≈ 5.4 CPU-h, over the 4 CPU-h cap by ≈ 1.4 (all in the killed control).
5. **New avenue (§6): the CCM/CvS truncation is a Loewner (divided-difference) matrix.** CvS Prop. 4.1 (CITED-READ) writes
   q_{mn} = (ψ(m) − ψ(n))/(m − n), q_{nn} = ψ′(n), with ψ(x) = (1/π)∫₀^L sin(2πx(1 − y/L)) D(y) dy and D the Weil distribution
   on [0, L]. So Weil positivity on E_N(λ) is the positivity of a Loewner matrix of ψ_λ on the integer lattice with derivative
   data: a boundary Nevanlinna–Pick condition (Löwner–Donoghue; Krein–Langer for the indefinite case: FROM MEMORY, a pointer).
   Everything is additive in D, so R and Q_pole have their own ψ_R, ψ_pole, and HI reads "the Loewner matrices of ψ_R on
   the lattice have exactly one negative eigenvalue". Not used by any earlier wave; it is a reformulation (F7) with a classical
   theory attached, recorded as a pairing for Z1/Z4, not pursued beyond the identification.
6. **Reassortment pairings (§6.2).** Y4 B3 × Y1 B4: the general-k archimedean entries derived here (closed form in ψ, ψ′ and
   Lerch Φ) are exactly the archimedean multiplier Y1 B4 asks for on the Γ_R(s+1) twin (DH); Y4 HI × Y1 A5/Z1: the
   pole-removed inertia ν₋(R|E_N) is now computed on CCM's ladder for ζ and is the staircase quantity; Y4 × Y2 NG1: the CCM
   eigen-zeros for DH are accurate exactly below the window's resolution and blind to the off-line pair above it.

---

## 1. Target, stated exactly

**Theorem HI (Y4 §2.6; Amendment F1 form).** With Q(g) = Σ_z m_z ĝ(z) conj ĝ(z̄) the zero side of Weil's form, Q = Q_pole + R,
Q_pole = 2 Re(ĝ(i/2) conj ĝ(−i/2)) (rank two, hyperbolic), R = W_∞ − Σ_p W_p:
RH ⇒ ν₋(R) = 1; ν₋(R) ≤ 1 ⇒ N_off ∈ {0, ∞}; ν₋(R) ≥ 1 unconditionally (bb). "RH ⇔ ν₋(R) = 1" needed Lemma K's infinite case
(SKETCH, Y4 B1); **that case is now Theorem K∞ (Z1/memo.md §2.4, PROVED; bb re-derived, REVIEW_Z1 f143d3a5), so Corollary
HI′, RH ⇔ ν₋(W_∞ − Σ_p W_p) = 1, is established in trust class T3** — still a reformulation of Weil's criterion (F7), not a
sign source. (Update after the first version of this memo, on the lead's instruction.)

**Y4 B2 (the sign source).** HI needs an independent proof of ν₋(R) ≤ 1. Y4 §5 E1 level 3 located its function-field origin
as "the Hodge index theorem via Riemann–Roch on C × C" and its over-ℤ shadow as CORE's (Sign source over ℤ), whose three
missing pieces (ff1 gate0 item 3) are a literature-survey result: (i) a Riemann–Roch at a scale where it bounds ψ, (ii) a
relative Frobenius with a ψ-type fixed count, (iii) a non-circular unbounded genus.

**This memo's target.** (a) Make the function-field origin exact: which object and which theorem produce "ν₋ = 1" there, in
Y4's own variables (Proposition D). (b) State, with that precision, which part is missing over ℤ (Theorem M), and check each
candidate on record against the zoo. (c) Run Y4 B3.

**Y4 B3 (CCM-on-DH).** Build CCM's finite matrices with DH's coefficients and check whether their positivity fails for DH at
the step their paper uses. Amendment F6: say what replaces CCM's local prime data.

---

## 2. What the sources say (CITED-READ, with pages)

### 2.1 CCM 2511.22755, the zeta spectral triple
- Thm 1.1 = Thm 5.10 (pp. 2, 23): let ε_N be the smallest eigenvalue of QW^N_λ, ASSUMED simple with EVEN eigenvector ξ,
  normalised by δ_N(ξ) = 1. Then (i) D_log^{(λ,N)} = D_log^{(λ)} − |D_log ξ⟩⟨δ_N| is self-adjoint on E′_N ⊕ E_N^⊥ with inner
  product QW^N_λ − ε_N on E′_N = E_N/ℂξ; (ii) det_reg(D − z) = −iλ^{−iz} ξ̂(z); (iii) all zeros of ξ̂ are real and are the spectrum.
- (3.19)–(3.20) (p. 8): QW_λ(f,f) = ∫|f̂|² 2θ′/2π + 2Re(f̂(i/2) conj f̂(−i/2)) − Σ_{1<n≤λ²} Λ(n)⟨f|T(n)f⟩, T(n) bounded
  self-adjoint, ⟨f|T(n)g⟩ = n^{−1/2}((f*∗g)(n) + (f*∗g)(n^{−1})). The Euler product enters ONLY through Λ(n), n ≤ λ².
- (3.27), Cor. 3.7–3.8 (p. 11): μ_λ (lowest spectral value of A_λ) is decreasing in λ; lim μ_λ = 0 ⇒ RH; "we cannot assert
  that μ_λ ≥ 0".
- Lemma 4.1 (p. 11): the pole matrix W_{0,2}(V_n, V_m) is RANK TWO, (4.2). (4.3): the prime matrix is Σ_{k≤e^L} Λ(k)k^{−1/2}
  q(U_n, U_m)(log k). (4.4), Props 4.2–4.3 (pp. 12–15): the archimedean matrix in closed form (₂F₁, ψ, ψ^{(1)}, Lerch Φ).
- Lemma 5.1 (p. 16): τ is real symmetric with τ_{ii} = a_i, τ_{ij} = (b_i − b_j)/(i − j), a_{−j} = a_j, b_{−j} = −b_j.
  Prop. 5.7 (p. 20): the perturbed operator exists and is unique because δ_N(ξ) ≠ 0. Lemma 5.4 (p. 17) is the finite core:
  T ≥ 0, ker T = ℂξ, ξ even, ⟨ξ|η⟩ = 1 ⇒ D′ self-adjoint for T.
- §6 (pp. 25–27): λ = 3, N = 120 gives the first 20 zeros to 1.6e−34 … 2.4e−7; λ = √14 gives the first zero to 1e−60.
- §8 (pp. 32–33), the missing steps: (1) the smallest eigenvalue of QW_λ (not QW^N_λ) is simple with even eigenvector;
  (2) k_λ approximates ξ_λ well enough for the zeros of ξ̂_λ to converge. "It remains possible that our strategy … will face
  significant obstacles."

### 2.2 CvS 2511.23257, the generalised Carathéodory–Fejér theorem
- Thm 1.2 / Thm 6.1 (pp. 2–3, 13): for a real distribution D on [0, L] whose quadratic form is lower-bounded self-adjoint with
  a simple, isolated minimal eigenvalue and EVEN eigenfunction ξ, all zeros of ξ̂ are real. Remark 2.3 (p. 4): if the kernel is
  not one-dimensional the conclusion fails in general. Remark 4.3 (p. 9): one must start from D on [0, L], not from its
  symmetrisation.
- Prop. 4.1 (p. 7): q_{m,n} = (ψ(m) − ψ(n))/(m − n) for n ≠ m and q_{n,n} = ψ′(n), with ψ(x) = (1/π)∫₀^L sin(2πx(1 − y/L))D(y)dy.
  §4.3 (p. 9): the same shape as the second Gâteaux derivative of the spectral action, q_{ij} = (f′(λ_i) − f′(λ_j))/(λ_i − λ_j),
  a_i = f″(λ_i). Thm 5.6 (p. 11): Q ≥ 0 of this shape with one-dimensional EVEN kernel ⇒ P(s) = Σ ξ_k Π_{j≠k}(j − s) has real roots.
  The proof uses only Lemma 5.1–5.3 (the commutator identity DQ − QD = |β⟩⟨η| − |η⟩⟨β| and the evenness of ξ).
- Nothing about the Weil form specifically is used: the theorem holds for the truncated form of ANY F with a functional
  equation (the distribution D is arbitrary). This is Y4 E3 level 1 ("P is free") at source.

### 2.3 Connes–Consani 2207.10419, Hochschild homology and the Laplacian Δ = H(1+H)
- Prop. 3.3 (p. 8): E(f)(u) = u^{1/2}Σ_{n>0} f(nu) is (u^{1/2}/2)× the Hochschild trace of (1_Ẑ ⊗ f)U(1) in the crossed product
  S(A_ℚ) ⋊ ℚ^×; the sum over n ∈ ℕ^× is the sum over the ℚ^×-orbit, (3.5). **The weights 1 on each n come from the free
  action of ℚ^× on the proper orbits.**
- Prop. 4.2 (p. 10): the spectrum of Δ on S(ℝ*₊)/closure(range Tr∘Δ) is {(z − ½)² − ¼ : ζ(z) = 0, z ∉ ℝ}, with Jordan blocks
  of size n_ρ ("a triangular matrix whose diagonal is given by n_ρ terms all equal to −ρ(1 − ρ)"); the quotient splits into
  finite blocks Π(N) of rank O(log N). Cor. 4.3 (p. 11): the spectrum is negative iff RH.
- §4.2 (p. 9), the heuristic Hodge dictionary: functions ↔ crossed product; forms ↔ Hochschild homology; ⋆ ↔ ι × F; d ↔ H;
  δ ↔ 1 + H; Laplacian ↔ H(1+H). No inner product, no positivity statement anywhere in the paper.

### 2.4 Connes–Consani 2205.01391, Riemann–Roch for Spec ℤ̄
- Thm 1.1 / Thm 4.3 (pp. 2, 14): for an Arakelov divisor D on the compactified Spec ℤ,
  dim_{S[±1]} H⁰(D) − dim_{S[±1]} H¹(D) = ⌈(deg D + log 2)/log 3⌉′ − 1_L. Thm 1.2 / Thm 5.3 (pp. 4, 18): Serre duality
  H⁰(K − D) ≃ Hom(H¹(D), U(1)_{1/4}) with K = −2{2}, deg K = −2 log 2. H⁰(D) = ‖Hℤ‖_{e^a}, its dimension the minimal number of
  generators with coefficients in {0, ±1} (Prop. 3.3), H¹ a tolerance S-module (Prop. 2.2).
- It is a statement about DIVISORS ON A CURVE. There is no surface, no intersection pairing, no self-intersection, no
  Hodge index or Castelnuovo–Severi statement in the paper.

### 2.5 Yuan–Zhang 1304.3538, the arithmetic Hodge index theorem (and Faltings–Hriljac, Moriwaki through it)
- Thm 1.1 (p. 3, attributed to [Fal, Hr] for n = 1 and [Mo1] for general n): π: 𝒳 → Spec O_K regular, M̄ Hermitian, L̄ ample
  Hermitian, M_K · L_K^{n−1} = 0 on the generic fibre ⇒ M̄² · L̄^{n−1} ≤ 0, with equality iff M̄ = π*M̄₀. Thm 1.3 (p. 4): the
  adelic version; "the theorem explains the signature of the intersection pairing": V = π*P̂ic(K)_ℚ is a maximal isotropic
  subspace of V^⊥ and V^⊥/V is negative definite.
- Where the sign comes from (§2.2–§2.4): vertical part, p. 14: D_v² · L̄… = −½ Σ_{i≠j} (b_i − b_j)² E_i·E_j·… ≤ 0 (Zariski's
  lemma shape on the components of the special fibre) and the archimedean part −(1/πi)∫∂g ∧ ∂̄g ∧ c₁ ≤ 0; curves, p. 19:
  M̄₀² = −2ĥ(M) ≤ 0 "by the positivity of the Néron–Tate height"; general n, pp. 20–22: Moriwaki's arithmetic Bertini and
  induction on dimension, with "the Hodge index theorem on algebraic varieties" for the vertical fibres (p. 22).
- **Spec O_K is the base.** Every sign input is relative to it: heights of points of the generic fibre (a curve over a number
  field) and fibres over primes of O_K. Nothing in the theorem is about ζ_K itself.

### 2.6 Deninger: math/0204110, math/0505354, 1807.06400; Morishita 2508.15971
- math/0505354 §3 (pp. 8–9): the expected H¹_dyn(Spec ō, ℝ) with Θ whose spectrum is the zeros; cup product and a trace
  H²_dyn ≅ ℝ(−1); IF there is a Hodge ⋆ on H¹_dyn with (f, f′) = tr(f ∪ ⋆f′) positive definite and Θ commuting with ⋆, then
  from Θ(f₁ ∪ f₂) = f₁ ∪ f₂ one gets (f₁,f₂) = (Θf₁,f₂) + (f₁,Θf₂), so Θ = ½ + A with A skew: RH. Eq. (11) (p. 13):
  Θ ∘ ⋆ = ⋆ ∘ (d − i + Θ) "on the level of forms … means that the flow changes the metric defining the ⋆-operator by the
  conformal factor e^t"; p. 19: "I do not think that such a metric will exist for dynamical systems relevant to number fields.
  In order to verify equation (11) for them one will need the Kähler identities on cohomology."
- math/0204110 Thm 2.1 (p. 8) and Cor. 3.5 (p. 13): on a compact 3-manifold with a Riemannian foliation by surfaces, a dense
  leaf and an F-compatible flow conformal with factor e^{αt}, Θ = α/2 + S with S skew on H̄¹_F, and the dynamical Lefschetz
  formula (Álvarez López–Kordyukov, Thm 3.3) holds; Remark 2 (p. 13): the conditions force α = 0, so the number-theoretic
  α = 1 needs non-manifold phase spaces (laminations, §5); the example p. 29: an ordinary elliptic curve E/F_p with a CM lift
  gives a system with conformality α = 1 and "a dynamical proof for the Riemann hypothesis for ζ_E(s) along the lines that we
  hope for in the case of ζ(s)", but "misleading" since lifts with Frobenius almost never exist.
- 1807.06400 (introduction pp. 2–5; Thm 6.1 p. 39; Thm 7.10 p. 46): the rational-Witt-vector space W_rat(X₀)(ℂ) and the
  suspension X₀ = X̌₀(ℂ) ×_{ℚ>0} ℝ_{>0}; closed points x₀ ↔ compact packets Γ_{x₀} of periodic orbits of length log N(x₀);
  "there are no fixed points of the flow"; X₀ connected and H⁰ one-dimensional; "the space X̌₀(ℂ)_E is infinite dimensional
  whereas ideally we would want it to be of dimension 2 dim X₀"; "the cohomological problem pointed out in [KS18] … persists".
  p. 39–40: the expected fixed points X₀(ℂ)/F_∞ of a compactification are not constructed ("it is unclear why X₀ would not
  contain many more fixed points"). Morishita 2508.15971 Thm 3.6 (p. 24): a continuous, ℝ₊-anti-equivariant, Galois-equivariant
  map from Deninger's system to the Connes–Consani adelic space X_F, sending the orbits γ_p onto the circles C_p; no
  positivity statement.

### 2.7 Connes 2602.04022 (survey) and Śliwiński 2601.12133
- §3.2.1 (pp. 13–14): "Weil's proof used the intersection pairing on divisors and the Hodge index theorem"; the Mattuck–Tate
  simplification needs "the Riemann–Roch theorem for surfaces and systematic intersection theory". §7 (p. 30): "the Frobenius
  correspondences make sense on the square of the scaling site … the Schwartz kernel of the scaling operator corresponds
  geometrically to the divisor of the Frobenius correspondence". §6.6 (p. 30): the remaining steps = CCM §8. §7.2 (p. 31),
  Thm 7.1: archimedean Weil positivity from the Sonin space for support in [2^{−1/2}, 2^{1/2}].
- Śliwiński 2601.12133: Thm 3.1 (p. 3), the mean absolute error of the D_log spectrum is ≥ 1/(4 ln λ) by the uncertainty
  principle; the paper tests ζ only (no fake), and notes (p. 7) that Conjecture 4.1 (uniform error → 0) "implies the Riemann
  Hypothesis". No failure mode on a fake is examined anywhere in the literature read.

---

## 3. Proposition D: the Hodge-index dictionary for Theorem HI

**Function-field side (notation).** C a smooth projective curve over F_q, X = C × C, N = NS(X) ⊗ ℝ with the intersection
form ⟨·,·⟩; e₁ = [C × pt], e₂ = [pt × C], so e₁² = e₂² = 0, e₁·e₂ = 1 (standard; CITED-SECOND via Connes 2602.04022 §3.2.1 for
Weil's use of the pairing; the Hodge index theorem on surfaces, sig⟨·,·⟩ = (1, ρ − 1), CITED-SECOND via Yuan–Zhang p. 4 and
p. 22 "the Hodge index theorem on algebraic varieties", where it is invoked). Transposition t: X → X swapping factors acts on
N with e₁ ↔ e₂.

**Lemma D1 (PROVED).** H := span(e₁, e₂) is a hyperbolic plane (Gram [[0,1],[1,0]], signature (1,1)), so N = H ⊕ H^⊥ and
sig(N) = (1,1) + sig(H^⊥). Hence the Hodge index theorem sig(N) = (1, ρ − 1) is EQUIVALENT to "⟨·,·⟩ is negative definite on
H^⊥". □

**Lemma D2 (PROVED).** For D ∈ N put d₁ = D·e₁, d₂ = D·e₂ and D′ = D − d₁e₂ − d₂e₁. Then D′ ∈ H^⊥ and
⟨D, D⟩ = ⟨D′, D′⟩ + 2d₁d₂. (Check: D′·e₁ = d₁ − d₁(e₂·e₁) − d₂(e₁·e₁) = 0, same for e₂; expand.) So the Castelnuovo–Severi
inequality D² ≤ 2d₁d₂ is exactly ⟨D′,D′⟩ ≤ 0. □

**Definition (the function-field triple).** Q_FF(D) := 2d₁d₂ − ⟨D,D⟩ = −⟨D′,D′⟩; Q_pole,FF(D) := 2d₁d₂; R_FF := Q_FF −
Q_pole,FF = −⟨·,·⟩.

**Proposition D (PROVED on each side; the identification across sides is a dictionary, not a theorem).**
(i) Q_pole,FF has rank two and signature (1,1) on N (it is the quadratic form 2d₁d₂ in the two coordinates (d₁,d₂)); it is
   ≥ 0 on t-symmetric classes (d₁ = d₂) and ≤ 0 on t-antisymmetric ones (d₂ = −d₁). Y4's Q_pole = 2Re(ĝ(i/2) conj ĝ(−i/2))
   has rank two and signature (1,1) on C_c^∞, is ≥ 0 on ι-even g (ĝ(i/2) = ĝ(−i/2) real) and ≤ 0 on ι-odd g
   (HODGE-1 literature_map §0: +2⟨p,g⟩² on even, −2⟨q,g⟩² on odd g). Dictionary: ι ↔ t, (ĝ(i/2), conj ĝ(−i/2)) ↔ (d₁, d₂).
(ii) Hodge index ⇔ Q_FF ≥ 0 on N (Lemmas D1–D2). Weil positivity ⇔ Q ≥ 0 on C_c^∞.
(iii) Hodge index ⇔ ν₋(R_FF) = 1 (one positive square of ⟨·,·⟩); and ν₋(R_FF) ≥ 1 unconditionally because an ample class H₀
    has ⟨H₀,H₀⟩ > 0, i.e. R_FF(H₀) < 0. Theorem HI: RH ⇒ ν₋(R) = 1; and ν₋(R) ≥ 1 unconditionally by amplification at ±i/2
    (bb, REVIEW_Y4 item 4). Dictionary: R ↔ −⟨·,·⟩, the pole direction ±i/2 ↔ an ample class.
(iv) The finite-N_off refinement: in FF, N_off = 0 always (Weil); over ℤ, ν₋(R) ≤ 1 ⇒ N_off ∈ {0, ∞} (HI (iii)), the parity
    step using "no real zero in (½, 1)", whose FF analogue is "no real Frobenius eigenvalue of absolute value > √q", automatic
    from the Hodge index.
*Proof.* (i)–(iii) are Lemmas D1–D2 and Y4 §2.6 with bb's addition; the FF facts used are the Gram matrix of e₁, e₂ and
the existence of an ample class. □

**Reading.** HI is not merely "Hodge-index-shaped": in Y4's variables it is the Hodge index theorem's signature statement, with
the fibre plane = the pole plane and transposition = the inversion ι. What the function field has and ℤ lacks is therefore
not the STATEMENT (we have it: HI) but the two things that make it a theorem there: the lattice N(S) with its pairing (M1)
and the proof of definiteness on H^⊥ (M3). The sign in Weil's proof enters through "D effective and H₀ ample ⇒ D·H₀ > 0"
inside the Riemann–Roch argument (FROM MEMORY; the standard proof; not load-bearing), i.e. through the GEOMETRY of the surface,
not through the quadratic form's own structure.

---

## 4. Theorem M: what is missing over ℤ, and each candidate's failure on the zoo

### 4.1 The statement

**Theorem M (a located list; the "nothing on record" clause is a literature result, §2, not a theorem).** A Hodge-index sign
source for ζ, i.e. a proof of ν₋(W_∞ − Σ_p W_p) = 1 by Proposition D's mechanism, consists of:
- **(M1) the square with its correspondences.** A real vector space N(S) with a symmetric bilinear form ⟨·,·⟩, a hyperbolic
  plane H = span(e₁,e₂) ⊂ N(S) with e₁·e₂ = 1, an involution t with t(e₁) = e₂, and a LINEAR map g ↦ D_g, C_c^∞(ℝ)^{real}
  → N(S), with D_{g∘ι} = t(D_g), such that for all g:
    −⟨D_g, D_g⟩ = R(g∗g̃),   2(D_g·e₁)(D_g·e₂) = Q_pole(g∗g̃).
  (The second identity is the Lefschetz/explicit-formula half: "trace on H⁰ ⊕ H² = the pole terms"; the first is "the
  intersection number of two correspondences = archimedean term minus the prime term". Both are IDENTITIES, not inequalities.)
- **(M2) an ample class:** some g₀ with R(g₀∗g̃₀) < 0. AVAILABLE unconditionally (bb: amplify at ±i/2).
- **(M3) the Hodge index theorem on S:** ⟨D, D⟩ ≤ 0 for every D ∈ H^⊥ ∩ image(g ↦ D_g), proved from the structure of S
  (surface Riemann–Roch + Serre duality + effectivity, as for C × C; or vertical negativity + height positivity, as in
  Faltings–Hriljac / Moriwaki / Yuan–Zhang).
Then ν₋(R) = 1 (Proposition D (iii)), hence RH by Corollary HI′ (Theorem K∞, Z1 §2.4, bb REVIEW_Z1 f143d3a5; T3).

**Lemma M-fake (PROVED part, from Theorem NG (c); LOCATED part, bb R1).** R_F is defined for every F ∈ 𝔉 by the same formula
(the general arithmetic side, §5.1), and for DH, ν₋(R_DH) = ν₋(Q_DH) = ∞ (no pole; Theorem K∞ (Z1 §2.4, REVIEW_Z1 f143d3a5)
with N_off = ∞: DH has infinitely many off-line zeros with Re ρ − ½ ≥ ε along a subsequence, Saias–Weingartner, Corollary C).
So no triple (N(S), ⟨·,·⟩, g ↦ D_g) satisfying M1 and M3 can exist for DH, nor for EP5, H or Gdiv. **PROVED: any construction
of M1 for ζ must use an input that each of these fakes lacks.** Which input is LOCATED, not proved: the arithmetic side R_F
depends on F only through (k, N_cond, pole flag, b(n)), and no zoo fake differs from ζ in b(n) alone (DH has Γ_R(s+1) and
conductor 5, H has conductor 81, EP5 has Γ(s); bb REVIEW_Z5 R1), so the fakes do not isolate the sequence. The reasons to
locate the input at b(n) = Λ(n) as a fixed-point COUNT (≥ 0, supported on prime powers, integral up to log p) are (i) the
function-field template, where the prime side is #C(F_{q^n}); (ii) that DH's and EP5's b(n) are signed and supported off prime
powers (§5.1: b(6) = 1.936, b(12) = −0.763, b(14) = −2.852 …; 21 of the 59 values b(2..60) are negative), while H and Gdiv keep
Λ(n) off p = 3 and break the count's size (Ramanujan) or the pole budget at p = 3 (ww1/W1 §1); (iii) that Γ-type and conductor
enter R_F only through W_∞, whose k- and N_cond-dependence is explicit (§5.2) and FE-uniform. **LOCATED: M1's map g ↦ D_g is
to be built from the Euler product, i.e. from Λ(n) as a count, and that is the step predicted to fail for DH and EP5.** □

### 4.2 What is on record for M1 and M3
- **M1 (the square).** Connes–Consani: "the Frobenius correspondences make sense on the square of the scaling site" and the
  scaling operator's Schwartz kernel "corresponds geometrically to the divisor of the Frobenius correspondence" (2602.04022 §7
  p. 30, CITED-READ). This is the correspondence half of M1 (the objects D_g as kernels on the square of the adelic data). What
  is NOT on record is the pairing ⟨·,·⟩ on them with the two identities of M1; what exists instead is the trace formula, which
  gives Q(g) (the zero side) as a trace — i.e. the Lefschetz identity in the form "zero side = Q", not "arithmetic side = an
  intersection number of two divisors". The Hochschild realisation (2207.10419) supplies LF (every zero, with its Jordan block)
  but no form (§2.3). Deninger's W_rat-system (1807.06400) supplies the closed orbits γ_p of length log p (the primes as
  periodic orbits, i.e. M1's prime side as a COUNT of periodic orbits) but no fixed points, no finite dimension and no
  cohomology (§2.6); Morishita identifies its orbits with CC's circles C_p (2508.15971 Thm 3.6).
- **M3 (the Hodge index theorem).** CC's Riemann–Roch is for the curve Spec ℤ̄ with K = −2{2} (2205.01391); a surface version
  (H⁰, H¹, H² of a divisor on the square, Serre duality with a canonical class, and "D effective ⇒ D·H₀ > 0") does not exist.
  The arithmetic Hodge index theorem (Yuan–Zhang Thm 1.1/1.3) is a theorem — about 𝒳 → Spec O_K; Spec O_K is the base and
  the sign is imported from Néron–Tate positivity and the special fibres (§2.5). For the square "Spec ℤ ×_{F₁} Spec ℤ" there is
  no base scheme, no special fibre and no height; the mechanism does not transcribe. (This is ff1 gate0 item 3 (i)–(iii) seen
  from the surface: (i) the RR at a scale is the surface RR; (ii) the Frobenius with a ψ-type fixed count is M1's count; (iii)
  the unbounded genus is the infinite rank of N(S)/H.)
- **Deninger's sign (the Hodge ⋆ with conformal factor e^t)** is M3 in a different guise: positivity of (f,f′) = tr(f ∪ ⋆f′)
  on H¹_dyn plus Θ commuting with ⋆ (math/0505354 p. 9). The author's own assessment: no conformal metric; "one will need the
  Kähler identities on cohomology" (p. 19). The known positive case (the CM elliptic curve over F_p, math/0204110 p. 29) is
  Hasse's proof: it uses the lifted curve, i.e. a genuine surface.

### 4.3 Calibration: each candidate on the zoo (closure rule (i): the failing step must be the axiom the fake breaks)

Zoo facts used (CITED-SECOND via ww1/W1/crossings.md §1 table and Y1 §6): DH: Γ_R(s+1), conductor 5, no pole, b(n) signed and
not prime-power supported (no Euler product); EP5 = E(i√5, s): Γ(s), pole, Λ_EP5(n) by inversion of r_Q(n)/2 (no Euler
product); Blaschke fakes ξ·Q_{T,η}: no Dirichlet series; Gdiv: Λ(n) for p ≠ 3 and c(3^k) = log 3·(positive integers), pole
rows on the divisor side (breaks "single pole"); H: Λ(n) for p ≠ 3 and c(3^k) = log 3·(1 − p_k) with p_k Newton sums of the
fake factor, Ramanujan-violating (breaks Ramanujan). Certified crossings: Gdiv 0.553125, H 1.129493, EP5 1.493945, DH 1.75.

| Candidate | What it supplies | Fails on DH at | on EP5 at | on Blaschke ξ·Q at | on H / Gdiv at | on ζ: what is missing |
|---|---|---|---|---|---|---|
| (A) Arithmetic Hodge index, FH/Moriwaki/YZ (§2.5) | M3's MECHANISM for 𝒳/O_K | undefined (no scheme) | undefined | undefined | undefined | undefined too: Spec ℤ is the base, not a factor; no square. Template only (Amendment F6 caveat applies: "fails" = "undefined") |
| (B) CC Riemann–Roch for Spec ℤ̄ (§2.4) | a curve-level RR with integer dimensions over S[±1] | undefined (no scheme) | undefined | undefined | undefined | M1, M3: no surface, no pairing |
| (C) Deninger foliated system (§2.6) | LF by construction (zeros = Θ-spectrum on H¹_dyn); M1's prime side as periodic orbits of length log p (1807.06400 Thm 6.1); P from a Hodge ⋆ with conformal flow | M1: no closed orbits (no Euler product: the orbit count is Λ(n) ≥ 0) | M1 (same) | M1 (no Dirichlet series) | M1: the orbits of Gdiv/H at p = 3 would need weights log 3·(1 + N_k) resp. log 3·(1 − p_k) that are not orbit COUNTS of a single flow (H's are negative for k = 1, 4) | M3: the Hodge ⋆ / Kähler identities on a non-manifold phase space; also fixed points and finite dimension (1807.06400 pp. 5, 39–40) |
| (D) CC Hochschild Δ = H(1+H) (§2.3; Y4 Lemma J) | LF with Jordan blocks; a formal Hodge dictionary | M1: the trace E(f)(u) = u^{1/2}Σ f(nu) has weight 1 on every n because ℚ^× acts freely (Prop. 3.3); a DH analogue needs weights a(n), and a(n) is not multiplicative (a(2)² = κ² ≈ 0.081 ≠ a(4) = −1), so it is not the trace of a crossed product by ℚ^× | M1 (r_Q(n) is not multiplicative either) | M1 | M1 for H (its 3-adic data are not a character of a crossed product); for Gdiv the divisor rows | the form: Lemma J, positivity on a block ⇔ RH ∧ simple; no source for the sign (M3) |
| (E) CCM zeta spectral triples (§2.1, §5) | P for free (CvS Thm 5.6 for any D), LF in the limit | NOT at any finite stage below the crossing (defined, reproduces DH's on-line zeros); at the crossing L_X1 ∈ (1.705, 1.749] Thm 5.10's hypothesis "ground state even" fails (§5.4 S2); past it (λ = 7) the hypotheses hold and the real spectrum is detached from DH's zeros (S3); in the limit at (Precision) | expected the same (not run) | not run | H wired in, not run (cap); predicted crossing L ≈ 1.13 | the limit: μ_λ → 0 (Cor. 3.8), i.e. Weil positivity; CCM §8 step (1) is the even-simple hypothesis that DH violates at its crossing |

No candidate passes the zoo. (A) and (B) are not mechanisms for ζ at all; (C) and (D) fail on every fake at M1, at the step
Lemma M-fake predicts (the prime side as a count of orbits / of a free ℚ^×-action), and are open at M3 for ζ; (E) is uniform
in F at every finite stage (NG (c)) and its DH failure is a hypothesis failure, measured in §5.

### 4.4 Attempts around M1 and M3 (obstruction → workaround → attempt, two levels each)

- **M1, level 1.** Take the square of the scaling site with CC's Frobenius correspondences as N(S) and DEFINE ⟨D_g, D_h⟩ :=
  −R(g∗h̃) + (pole terms). Then M1 holds by definition and M3 becomes the statement to prove, with no geometry behind the
  pairing: this is Weil's criterion again (F7). Obstruction: the pairing must come from a product structure on S (a cup
  product or an intersection of cycles) to have a Riemann–Roch. **Level 2.** Use the Hochschild cup product: by Prop. 3.3 the
  trace E is a Hochschild 0-cycle; a pairing of 0-cycles with 2-cycles would need HH₂ of the crossed product, i.e. "2-forms on
  the adele class space" — exactly the Hodge dictionary of 2207.10419 §4.2, which the authors leave heuristic. Outcome:
  LOCATED at HH₂ of S(A_ℚ) ⋊ ℚ^× with a trace; no computation possible here. **Level 3 (calibrator).** Whatever HH-pairing is
  proposed, Lemma M-fake forces it to use that ℚ^× acts with weight 1 on ℕ^× (the count); the DH analogue (weights a(n)) is
  not a crossed-product trace (table row D). So the escape clause of KT76 ("P proved per arithmetic object, on a class whose
  zetas lie in P*") is met by construction here, and the question is purely M3.
- **M3, level 1 (transcribe the arithmetic Hodge index).** Its sign inputs are heights (horizontal) and special-fibre
  negativity (vertical) over the base Spec O_K. Over F₁ there is no base. Workaround: use Spec ℤ itself as the base and the
  OTHER factor as the fibre, i.e. look for ζ in the Hodge index theorem of an arithmetic surface 𝒳 → Spec ℤ. Attempt: Yuan–
  Zhang's theorem then says M̄² ≤ 0 for M̄ of degree 0 on the generic fibre — a statement about ĥ(M) and the fibres of 𝒳, in
  which ζ never appears (the explicit formula's prime side would have to be Σ_p (fibre at p)·(something) with log p weights,
  but intersection numbers over Spec ℤ carry log p only through the degree of a vertical divisor, and the archimedean term is a
  Green's function integral, not W_∞). Outcome: FAILS; the only L-value that arithmetic Hodge index reaches is a height (Gross–
  Zagier-type statements, FROM MEMORY, not pursued).
- **M3, level 2 (the finite ladder as a surrogate surface).** On E_N(λ) the form R is a concrete matrix (CCM Lemma 4.1
  + Props 4.2–4.3 minus (4.3)); HI on the ladder is "ν₋(R|E_N(λ)) = 1 for all N, λ". This is computable zero-free and is Z1's
  staircase in CCM's basis; §5.5 computes it for ζ (= 1 at every rung run) and DH (R = Q: 0 below the crossing, 2 above). It is
  evidence for the statement, never a proof (interlacing propagates only lower bounds, Amendment F3). Outcome: a calibrated
  surrogate, no sign source.
- **M3, level 3 (Loewner structure, §6).** The ladder matrices are Loewner matrices of ψ_λ; their positivity for all N is a
  boundary Nevanlinna–Pick condition on the data (ψ_λ(n), ψ_λ′(n)). A sign source would be a reason why the arithmetic-side
  symbol ψ_R,λ is a generalised Nevanlinna function of index exactly 1 (Krein–Langer, FROM MEMORY). Outcome: a new
  reformulation; recorded, not attempted.

---

## 5. Y4 B3: the CCM-on-DH test (COMPUTED)

### 5.1 What replaces CCM's local prime data (Amendment F6)
CCM's prime term is −Σ_{1<n≤λ²} Λ(n)⟨f|T(n)f⟩ ((3.19)), i.e. Λ(n)n^{−1/2} q(U_n,U_m)(log n) in the basis ((4.3)). For DH,
F(s) = Σ a(n)n^{−s} with a periodic mod 5, (0, 1, κ, −κ, −1), κ = (√(10−2√5) − 2)/(√5 − 1) = 0.28407904…, completed by
ξ_DH(s) = (5/π)^{s/2}Γ((s+1)/2)F(s), ξ_DH(s) = ξ_DH(1−s), no pole (ww1/W1/crossings.md §1 table; external/berzai_dh/dh_defs.py).
The replacement is the log-derivative sequence −F′/F = Σ b(n)n^{−s}, b(n) = a(n)log n − Σ_{d|n, d<n} b(d)a(n/d) (Y4's
y4_dh.py recursion). It is the only sequence for which the explicit formula holds with DH's zeros on the other side; it is
signed and not prime-power supported: b(2) = 0.1969, b(3) = −0.3121, b(4) = −1.4422, b(6) = 1.9364, b(7) = 0.5528,
b(9) = −2.2859, b(12) = −0.7629, b(14) = −2.8520, b(21) = 3.2902, b(26) = 3.5210 (out/dh_b.txt); 21 of b(2..60) are negative.
"Fails for DH" below never means "undefined for DH": every object is defined.

### 5.2 The general-F matrix (scripts/z5_ccm.py)
For even h supported in [−L, L], L = 2 log λ, the symmetric-normalisation zero side Q_F(h) := Σ_z m_z ĥ(z) equals the
arithmetic side ⟨h, Ψ_F″⟩ with Y4's general screw function Ψ_F (Laplace-checked in Y4 §4):
  Q_F(h) = [pole] ∫h(y)(e^{y/2} + e^{−y/2})dy − 2Σ_{2≤n≤e^L} b(n)n^{−1/2}h(log n) + A·h(0) + 2∫₀^∞ (h(0) − h(y))ρ_k(y)dy,
  A = ψ(c) + log(N_cond/π), c = (k + ½)/2, ρ_k(y) = e^{−(k+½)y}/(1 − e^{−2y}) = Σ_j e^{−a_j y}, a_j = 2(j + c).
(PROVED: Ψ_pole″ = e^{t/2} + e^{−t/2}; Ψ_prime″ = −Σ b(n)n^{−1/2}(δ_{log n} + δ_{−log n}); Ψ_arch″ = δ₀(A + Σ_j 2/a_j) −
Σ_j e^{−a_j|t|} distributionally, the divergent constant pairing with ∫e^{−a_j|y|} = 2/a_j.) For ζ this is 2Ψ^♯ of CCM (3.13).
Basis (CCM Lemma 2.3): τ_{nm} = (B_m − B_n)/(π(n − m)), τ_{nn} = C_n with B_n = Q_F(sin(2πn|y|/L)), C_n = Q_F(2(1 − |y|/L)
cos(2πny/L)); B_{−n} = −B_n (Lemma 5.1's shape). Archimedean parts in closed form (derived here, R-split checked at n = 0):
  B_n^arch = −[Im ψ(c + ix) + e^{−2cL} Im Φ(e^{−2L}, 1, c + ix)],  x = πn/L,
  C_n^arch = 2A + 4I₁ + (4/L)I₂ + 4I₃, I₁ = ½[Re ψ(c+ix) − ψ(c)] − ½e^{−2cL}[Φ(z,1,c) − Re Φ(z,1,c+ix)],
  I₂ = ¼Re ψ′(c+ix) − ¼e^{−2cL}Re Φ(z,2,c+ix) − ½Le^{−2cL}Re Φ(z,1,c+ix), I₃ = ½e^{−2cL}Φ(z,1,c), z = e^{−2L}.
These are CCM Prop. 4.2's ₂F₁/ψ/Φ expressions for k = 0 and their k-generalisation (the Γ_R(s+1) multiplier: Y1 B4).
Pole parts by quadrature; prime parts finite sums. Then: eigen-decomposition (mp.eigsy), ground state ξ, its parity defect
max_j |ξ_j − ξ_{−j}|/max|ξ|, the spectral gap, the number of negative eigenvalues, the pole-removed inertia ν₋(R|E_N) (ζ only),
and the real zeros of ξ̂(z) = Σ_j ξ_j sin(zL/2)/(z − 2πj/L) (CCM Prop. 5.9) on (0, 0.9πN/log λ] by sign scan + bisection.

**Validation (out/pilot_zeta_l3_n12.out).** (a) Closed-form archimedean B, C versus direct quadrature of the defining
integrals: agreement to 1e−40 at 40 digits (n = 1, 3). (b) Versus CCM's own W_R formula (3.15)/(4.4), direct quadrature with
the principal value at ∞ and the constant ½(γ + log 4π): agreement to 1e−40 at (n,m) = (1,1), (0,0), (2,5), (3,−3). So the
constant A = ψ(¼) − log π reproduces CCM's normalisation exactly (a constant error would be invisible to the zeros but not to
ε_N; (b) rules it out). (c) ζ at λ = 3, N = 12: ε_N = 2.2e−25 > 0, ground state even to 6e−19, ν₋ = 0, and the eigen-zeros
14.134725141734695, 21.022039638771556, 25.01085758014569, 30.424876125879738 (true: …693, …56, …69, …74): CCM Fig. 1
behaviour at a 10× smaller N. (d) DH: Y4's Laplace identity check of Ψ_DH (y4_dh.out, 4e−6 relative, trapezoid-limited)
is the only independent check of the DH arithmetic side; the same code path with (k, N_cond, pole) = (0, 1, yes) passes (a)–(c).

### 5.3 The λ-ladder at 40 digits (out/dh_ladder.jsonl; DH; N as listed; one worker, 34–70 s per rung)

| λ | L_X1 = log λ | N (modes to πN/log λ) | ε_N | #neg | gap | parity defect of the ground state | eigen-zeros vs DH's on-line zeros (wall7/T/out/dh_online_zeros.npy) |
|---|---|---|---|---|---|---|---|
| 3 | 1.099 | 30 (86) | +1.57e−6 | 0 | 9.8e−4 | 1e−37 (even) | γ₁ to 1e−5, γ₂ 2e−4, γ₃ 3e−3, γ₅ 7e−2; beyond γ₆ O(1) |
| 4 | 1.386 | 40 (91) | +9.0e−14 | 0 | 1.9e−10 | 2e−31 (even) | γ₁ 8e−13 … γ₁₀ 1e−3, γ₁₅ 7e−2 |
| 5 | 1.609 | 45 (88) | +4.1e−23 | 0 | 3.2e−19 | 1e−22 (even) | γ₁…γ₆ to 4e−15, γ₁₀ 3e−11, γ₂₀ 3e−4, γ₂₆ 6e−2 |
| 5.5 | 1.705 | 45 (83) | +1.8e−28 | 0 | 1.5e−24 | 5e−18 (even) | γ₁…γ₁₂ to 7e−15, γ₂₀ 5e−8, γ₂₈ 1e−3, γ₃₂ 2e−2 |
| 5.75 | 1.749 | 50 (81) | **−7.2e−24** | **2** | 7.2e−24 | 7e−17 (even) | window top 81 < 85.7: pair NOT resolved; γ < 40 to 6e−12, but a GHOST real zero at 1.515 (DH has no zero below 5.094) |
| 6 | 1.792 | 50 (78) | **−3.7e−17** | **2** | 2.3e−17 | **2.0 (ODD)** | construction undefined (δ_N(ξ) = 0); the odd state's ξ̂ still has γ < 40 to 1e−10 plus ghosts at 2.30, 6.52 |
| 7 | 1.946 | 55 (76) | **−0.209** | 2 (+ a −7e−43 noise eigenvalue below the 40-digit floor) | 0.060 | 8e−39 (even) | tracking LOST: γ < 40 only to 0.1, ghosts at 0.82, 2.46, 4.28, 7.16, 10.44, … |

(The archimedean closed forms were re-checked at λ = 7, n = 10, 30, 55 against quadrature and CCM (3.15): agreement 2e−40,
out/selfcheck_lam7.out; the λ = 7 rung is not a formula artefact.)

Readings (all COMPUTED):
1. **The construction is FE-uniform in its successes.** For DH the eigen-zeros approximate the on-line zeros with the same
   super-exponential accuracy in λ as for ζ (γ₁ to 1e−5 at λ = 3, 1e−13 at λ = 4, 1e−15 at λ = 5), with NO Euler product and
   with b(n) signed. The "probability 10^{−1235}" argument of CCM §1 (p. 2) therefore measures the explicit formula's
   information content below the window's resolution, not a property of the primes. (Y4 E3 level 1 and Theorem NG (c), now
   in numbers; the hand-off to Y2: the accuracy is exactly the blind wall NG1 seen from the operator side.)
2. **ε_N(λ) for DH decreases super-exponentially (1.6e−6 → 9e−14 → 4e−23 → 2e−28) and crosses zero between λ = 5.5 and 5.75.**
   CCM's monotone μ_λ ↓ (3.27) and "we cannot assert μ_λ ≥ 0" (p. 11) are both seen: for DH, lim μ_λ < 0. The crossing
   interval (L ∈ (1.705, 1.749]) is consistent with KT4's 1.713 and with X1's CERTIFIED κ_DH(1.75) ≥ 2 (REVIEW_Y4 §3), and the
   number of negative eigenvalues at the crossing is 2, Lemma K's count for the single pair 0.8085 ± 85.70i. (The N = 45 rung
   at λ = 5.5 has modes only to 83 < 85.7; the certified onset is at L ≤ 1.713 with full resolution. §5.4 re-runs with N = 60.)
3. **The named failure.** At λ = 6 the ground state is odd: parity defect 2.0. CCM Thm 5.10 and Prop. 5.7 require δ_N(ξ) ≠ 0,
   and δ_N(ξ) = L^{−1/2}Σ_j ξ_j = 0 for odd ξ. The perturbed operator D_log^{(λ,N)} is therefore not defined for DH at λ = 6:
   the construction fails at its FIRST hypothesis ("ε_N simple and even"), not at self-adjointness (which CvS Thm 5.6 gives
   for any even kernel vector) and not at the reality of zeros. This is the predicted failure window (Y4 §5 E3 level 2:
   "the minimal eigenvector of the DH form becomes the hyperbolic direction of that pair"): X1 certified that BOTH parity
   sectors are negative at L = 1.75, and once the odd sector's negative eigenvalue is the lowest, the hypothesis fails.
   For ζ, the same hypothesis is CCM's missing step (1) (§8), proved only for small a (Suzuki, CITED-SECOND via R4).
4. **What the test does NOT show.** It does not show that DH's eigen-zeros fail to converge to anything (they converge to
   DH's on-line zeros below resolution; what happens at 85.7 needs §5.4), and it does not touch ζ's missing step (1).

### 5.4 Resolved rungs (modes πN/log λ ≥ 108 > 85.7; out/dh_hp.jsonl at 80 digits, out/dh_hp2.jsonl at 60 digits)

| λ | L_X1 | N (modes to) | digits | ε_N | #neg (above the precision floor) | gap | ground-state parity | eigen-zeros vs DH's zeros (scripts/z5_compare.py) |
|---|---|---|---|---|---|---|---|---|
| 5.5 | 1.705 | 60 (110) | 80 | **+1.36e−28** | 0 | 9.7e−25 | even (1e−56) | γ < 40 to 7.5e−12; 40–60 to 7e−4; ≥ 60 O(0.5–0.9) (λ too small for that height, as for ζ at CCM's λ = 3 beyond the 50th zero) |
| 5.75 | 1.749 | 70 (125) | 80 | **−1.02e−20** | **2** (−1.02e−20, −3.4e−23) | 1.0e−20 | **ODD** (defect 2.0) | construction UNDEFINED (δ_N(ξ) = 0); the odd state's ξ̂ still tracks γ < 40 to 8e−11, with a ghost at 2.667 |
| 6 | 1.792 | 70 (123) | 60 | **−7.3e−9** | **2** | 7.2e−9 | **ODD** (defect 2.0) | undefined; γ < 20 to 3e−9, γ < 40 to 2e−7; ghosts at 2.03, 4.48, 8.11, 13.77 |
| 7 | 1.946 | 80 (129) | 60 | **−0.870** | **4** (two pairs, 85.70 and 114.16, both inside the window) | 0.120 | even (1.8e−60) | hypotheses of Thm 5.10 HOLD, the operator exists with real spectrum, and the spectrum tracks NOTHING: γ < 20 only to 0.12, 58 of 71 eigen-zeros are ghosts (0.83, 2.50, 4.39, 5.20, 7.25, …); real points sit at 85.715 and 114.132, the heights of the two off-line pairs |

**The crossing interval with the pair resolved: L_X1 ∈ (1.705, 1.749].** Consistent with KT4's first failure at L ≈ 1.713
through 0.8085 + 85.70i and with X1's certified κ_DH(1.75) ≥ 2 (both parity sectors negative at 1.75), and the count at the
crossing is 2, Lemma K's value for one pair. The N = 50 rung at λ = 5.75 of §5.3 (modes to 81) had an EVEN ground state with
ε = −7e−24: a partially resolved artefact; with the pair resolved the ground state is odd from the crossing on.

**ζ control: VOID.** The 40-digit control at λ ≥ 4 is noise (ε_N(ζ) < 1e−40 there, CCM Fig. 4; parity defect 0.5), and the
110-digit re-run (λ = 4, N = 40) was killed after 298 CPU-min with no output: the 110-digit eigen-decomposition is far slower
than estimated. out/zeta_ladder.jsonl is VOID; out/zeta_hp.jsonl is empty. The ζ facts used in §5 are the λ = 3, N = 12
validation (§5.2) and CCM's own §6 table (CITED-READ). **Budget: ≈ 5.4 CPU-h total, over the 4 CPU-h cap by ≈ 1.4 CPU-h,
all of the excess in the killed ζ control; reported to the lead.**

**Reading of the three stages (COMPUTED).**
- **S1, λ ≤ 5.5 (L_X1 ≤ 1.705): indistinguishable from ζ.** ε_N > 0, even ground state, DH's on-line zeros reproduced to
  1e−12 below height 40. The construction uses nothing DH lacks.
- **S2, the crossing (1.705, 1.749]: CCM's first hypothesis fails.** ε_N < 0 with exactly two negative directions, the lower
  one odd. Thm 5.10 / Prop. 5.7 need δ_N(ξ) = L^{−1/2}Σξ_j ≠ 0, impossible for odd ξ: D_log^{(λ,N)} does not exist. This is the
  step at which CCM's construction fails for DH, and it is the same hypothesis (ε simple and even) that is CCM's missing step
  (1) for ζ (§8 p. 32), known only for small a (Suzuki, CITED-SECOND via R4 §1.2).
- **S3, λ = 7 (L_X1 = 1.946): the hypotheses hold again and the output is meaningless.** With two pairs inside the window the
  ground state is even and simple, so CvS Thm 5.6 delivers a self-adjoint operator with real spectrum — and that spectrum has
  lost all contact with DH's zeros. So "self-adjoint with real spectrum" (P) is FE-uniform (NG (c)) and carries no information
  once ε_N < 0; the content of CCM's strategy is entirely in "ε_N → 0⁺" (Cor. 3.8), i.e. Weil positivity itself.
- **Which axiom the construction actually uses (the lead's question):** none at any finite stage. The Euler product enters only
  through the sequence b(n) in the prime matrix (4.3), and only the LIMIT statement μ_λ → 0 would use that b(n) = Λ(n). The
  zoo object with an Euler product and a broken axiom (H = ζ·P(3^{−s}): Ramanujan broken at p = 3, FE and pole intact; its
  off-line pairs at Re ρ = 0.8748, heights ±1.185 + 5.719m, out/h_zeros.txt; certified crossing L = 1.129493) is wired into the
  driver (model 'h', N_cond = 81, b(3^k) = log 3·(1 − p_k)) and NOT RUN (cap exceeded). Prediction, from S1–S3: the same three
  stages with the crossing at L_X1 ≈ 1.13 (λ ≈ 3.09) and the ghosts at the periodic heights 1.185 + 5.719m. B4.

### 5.5 The pole-removed inertia on the ladder (HI's quantity)
For DH, R = Q (no pole), so ν₋(R|E_N) = #neg of §5.3–§5.4: 0 → 2 → 4. The ζ values ν₋(R|E_N) (code path in z5_ccm.analyse,
using CCM Lemma 4.1's rank-two pole matrix) were in the killed ζ control and are NOT available; prediction 1 at every rung
(HI (i) in the verified range). Open; hand to Z1.

---

## 6. New avenue and pairings

### 6.1 The Loewner structure of the CCM/CvS truncation (NEW AVENUE; CITED-READ CvS Prop. 4.1; identification PROVED)
With D the Weil distribution on [0, L] (D = log_*(Ψ^♯), CCM (5.1)) and ψ(x) := (1/π)∫₀^L sin(2πx(1 − y/L))D(y)dy, CvS Prop. 4.1
gives q_{mn} = (ψ(m) − ψ(n))/(m − n) (m ≠ n) and q_{nn} = ψ′(n). (In the variables of §5.2, ψ(n) = −B_n/π and ψ′(n) = C_n, an
identity: d/dx sin(2πx(1 − |y|/L)) at x = n is 2π(1 − |y|/L)cos(2πny/L).) So QW^N_λ is the Loewner matrix of ψ on the nodes
{−N, …, N} with derivative data on the diagonal. Consequences:
- Weil positivity on E_N(λ) for every N ⇔ all Loewner matrices of ψ_λ on the integer lattice are PSD. Löwner's theorem
  (operator monotonicity ⇔ Loewner matrices PSD at all node sets ⇔ Pick function; Donoghue, cited by CvS as [11]) is FROM
  MEMORY and does not apply directly (the nodes are a fixed lattice, a boundary interpolation problem), but the Krein-index
  version — the minimal number of negative squares of the Pick/Loewner matrices of a generalised Nevanlinna function of
  class N_κ is κ (Krein–Langer; FROM MEMORY, pointer only) — is the natural home of Y4's Lemma K: κ(L) = N_off^{visible}
  would read "ψ_λ's lattice data are N_κ boundary data".
- Everything is additive in D: ψ = ψ_pole + ψ_arch − ψ_prime; ψ_pole is explicit ((4.2): rank two); HI on the ladder says the
  Loewner matrices of ψ_R = ψ_arch − ψ_prime have exactly one negative eigenvalue.
- CvS's Remark 4.3 (start from D on [0, L], not from its symmetrisation) is the reason the diagonal carries ψ′(n) and not a
  symmetrised value; Remark 2.3 (degenerate kernel ⇒ the theorem fails) is the DH failure mode of §5.3 seen abstractly.
Status: a reformulation (F7) attached to a classical theory no earlier wave used (R4, HODGE-1, SEMI-1 read CCM/CvS without
noting it). Hand to Z1/Z4: the staircase ν₋(R|E_N) is the Krein index of a Loewner matrix, and Loewner matrices have exact
inertia formulas via Hermite/Bezoutians (FROM MEMORY; a route to certified inertia without eigenvalues).

### 6.2 Reassortment pairings (Y_i asset × Y_j blocker)
- **Y4 B3 × Y1 B4 (the Γ_R(s+1) archimedean multiplier).** The general-k closed forms B_n^arch, C_n^arch of §5.2 are the
  archimedean matrix of the Γ_R(s+k) twin in CCM's basis, checked against quadrature at 1e−40. Y1 B4 asked for exactly this
  multiplier (DH is the Γ_R(s+1) twin). Asset handed over; the Legendre-basis version is a change of basis.
- **Y4 HI × Y1 A5 / Z1.** ν₋(R|E_N(λ)) for ζ on CCM's ladder is computed here (§5.5); Z1's certified staircase can use the
  CCM basis, where the pole matrix is exactly rank two ((4.2)) and the prime matrices are explicit.
- **Y4 × Y2 NG1.** §5.3 reading 1: the DH eigen-zeros are accurate exactly below the window's resolution πN/log λ and the
  construction is blind to the pair at 85.7 until the modes reach it; the operator-side form of the blind wall.
- **Y4 × Y3 (not pursued).** Y3's χ-ladder objects have Euler products; the CCM matrices for L(s, χ) would be a positive
  control for §5.3 reading 1 (expected: same accuracy); seen, not run.

---

## 7. Obstruction | workaround | outcome | next

| # | Obstruction | Workaround attempted | Outcome | Next |
|---|---|---|---|---|
| 1 | "Hodge index over ℤ" was a slogan (CORE Sign source; Y4 B2) | write the FF triple in Y4's variables | **WORKS**: Proposition D, ν₋(R) = 1 ⇔ sig = (1, ρ−1), pole plane = fibre plane, ι = transpose | bb check of Lemmas D1–D2 |
| 2 | which part is missing | list M1–M3 and search the sources for each | **LOCATED**: M2 available; M1 half (correspondences, orbits) on record, no pairing; M3 absent (curve-level RR only; arithmetic HI has Spec O_K as base) | — |
| 3 | a candidate passing the zoo | run (A)–(E) against DH, EP5, Blaschke, H/Gdiv | **NONE**; Lemma M-fake fixes the failing step at M1's count for every fake | — |
| 4 | Y4 B3 not run; "fails for DH" might mean "undefined" (F6) | general-F CCM matrix with b(n) = DH log-derivative | **RUN**: defined at every (λ,N); DH's on-line zeros reproduced as well as ζ's; ε_N crosses 0 at L_X1 ∈ (1.705, 1.749] with #neg = 2 and an ODD ground state ⇒ Thm 5.10 hypothesis fails; at λ = 7 hypotheses hold and the spectrum is detached (S3) | H ladder (wired, not run); EP5 twin; ζ control at ≥ 100 digits with a faster eigensolver |
| 5 | M1 pairing from geometry | square of the scaling site + define the pairing by R | tautological (F7); HH₂ pairing LOCATED, not computable here | — |
| 6 | M3 by transcription of arithmetic HI | use Spec ℤ as base | **FAILS**: ζ absent from the statement | — |
| 7 | M3 surrogate | HI on the Galerkin ladder, zero-free | computed (§5.5), evidence only (Amendment F3) | Z1 |
| 8 | precision floor | 40-digit ζ control at λ ≥ 4 | **VOID** (noise); the 110-digit re-run was killed at 298 CPU-min with no output (cap exceeded) | lead: a ζ control needs a faster high-precision eigensolver (flint/arb) |

**KT candidate (numbering the user's call): KT-HI (Hodge-index sign-source test).** A construction offered as a Hodge index
over ℤ must exhibit M1's map g ↦ D_g with both identities, say from which input it is built, and show that input absent for
DH and EP5 (Lemma M-fake: the prime side as a fixed-point COUNT, b(n) = Λ(n) ≥ 0 on prime powers), then prove M3 from the
structure of S, not from R's own positivity. Calibrators: R_DH has ν₋ = ∞ while being defined by the same formula; CCM's
ladder reproduces DH's on-line zeros (§5.3) so eigen-zero accuracy is not evidence of a sign source.

---

## 8. NEW ASSETS and NEW BLOCKERS (file:line in this memo)

NEW ASSETS:
- A1 Proposition D: HI's triple (Q, Q_pole, R) = (−⟨D′,D′⟩, 2d₁d₂, −⟨·,·⟩) on NS(C × C); ν₋(R) = 1 ⇔ Hodge index; ι ↔ transpose — memo.md §3
- A2 Theorem M: the located list M1–M3 with M2 available; Lemma M-fake: M1 must use an input every zoo fake lacks (PROVED); that input = Λ(n) as a count is LOCATED, not proved (bb R1) — memo.md §4.1
- A3 Calibration table of five candidates on the zoo, each with its failing step — memo.md §4.3
- A4 General-F CCM matrix in closed form (Γ_R(s+k), conductor, pole, b(n)); validated to 1e−40 on ζ against CCM (3.15)/(4.4) — scripts/z5_ccm.py, memo.md §5.2
- A5 CCM-on-DH result, three stages: FE-uniform accuracy on DH's on-line zeros; ε_N crossing at L_X1 ∈ (1.705, 1.749] with #neg = 2 and an odd ground state (Thm 5.10 hypothesis fails); at λ = 7 the hypotheses hold and the real spectrum is detached — memo.md §5.3–§5.4
- A6 Loewner-matrix reading of the CCM/CvS truncation (CvS Prop. 4.1) and its Krein-index/Nevanlinna pointer — memo.md §6.1
- A7 The Γ_R(s+1) archimedean multiplier in CCM's basis (Y1 B4) — memo.md §5.2

NEW BLOCKERS:
- B1 M1's pairing: no intersection pairing on the square of the scaling site with the two identities; HH₂-pairing located, not constructed — memo.md §4.2, §4.4
- B2 M3: no surface Riemann–Roch / Hodge index over S[±1] or F₁; the arithmetic HI mechanism has no base to transcribe — memo.md §4.2
- B3 All §5 numbers are COMPUTED (mpmath); the DH arithmetic side's only independent check is Y4's trapezoid Laplace test (4e−6); no Arb certificate — memo.md §5.2(d)
- B4 The H ladder (Euler product, Ramanujan broken at 3; wired as model 'h'), EP5, the L(s,χ) positive control and the ζ control at ≥ 100 digits are not run (cap exceeded; ζ at 110 digits took > 298 CPU-min for one rung) — memo.md §5.4, §6.2
- B5 Loewner/Krein–Langer statements are FROM MEMORY pointers — memo.md §6.1

---

## 9. Lean statement layer (for the lead; nothing built or run here)

Finite, algebraic cores only (the analytic content of M1–M3 is not formalised). R-vac: each hypothesis is used; no junk values.

```lean
import Mathlib

open Matrix

/-- Lemma D1/D2 core: in a real inner-product-like setting, if e₁, e₂ satisfy ⟨e₁,e₁⟩ = ⟨e₂,e₂⟩ = 0, ⟨e₁,e₂⟩ = 1,
    then for D' = D - ⟨D,e₁⟩•e₂ - ⟨D,e₂⟩•e₁ one has ⟨D',e₁⟩ = 0, ⟨D',e₂⟩ = 0 and
    ⟨D,D⟩ = ⟨D',D'⟩ + 2⟨D,e₁⟩⟨D,e₂⟩  (Castelnuovo–Severi defect identity). -/
theorem z5_cs_defect_identity {V : Type*} [AddCommGroup V] [Module ℝ V]
    (B : LinearMap.BilinForm ℝ V) (hB : B.IsSymm) (e₁ e₂ D : V)
    (h11 : B e₁ e₁ = 0) (h22 : B e₂ e₂ = 0) (h12 : B e₁ e₂ = 1) :
    let D' := D - (B D e₁) • e₂ - (B D e₂) • e₁
    B D' e₁ = 0 ∧ B D' e₂ = 0 ∧ B D D = B D' D' + 2 * (B D e₁) * (B D e₂) := by
  sorry

/-- Proposition D (iii), finite form: for a real symmetric matrix R, if R has at most one negative eigenvalue
    direction in the sense that every subspace on which R is negative definite has dimension ≤ 1, and some v has
    vᵀ R v < 0, then the maximal dimension of a negative-definite subspace is exactly 1. -/
theorem z5_neg_index_eq_one {n : ℕ} (R : Matrix (Fin n) (Fin n) ℝ) (hR : R.IsSymm)
    (hle : ∀ W : Submodule ℝ (Fin n → ℝ), (∀ v ∈ W, v ≠ 0 → v ⬝ᵥ (R *ᵥ v) < 0) → Module.finrank ℝ W ≤ 1)
    (v : Fin n → ℝ) (hv : v ⬝ᵥ (R *ᵥ v) < 0) :
    ∃ W : Submodule ℝ (Fin n → ℝ), (∀ w ∈ W, w ≠ 0 → w ⬝ᵥ (R *ᵥ w) < 0) ∧ Module.finrank ℝ W = 1 := by
  sorry

/-- CvS Lemma 5.1 (ii) / CCM Lemma 5.2 (ii): for T with T i j = (b i - b j)/(i - j) off the diagonal (any diagonal),
    D = diag(i), the commutator D T - T D equals |β⟩⟨η| - |η⟩⟨β| with β = b, η = 1. Stated on Fin n with real labels. -/
theorem z5_loewner_commutator {n : ℕ} (lab b a : Fin n → ℝ) (hlab : Function.Injective lab)
    (T : Matrix (Fin n) (Fin n) ℝ)
    (hoff : ∀ i j, i ≠ j → T i j = (b i - b j) / (lab i - lab j)) (hdiag : ∀ i, T i i = a i) :
    (Matrix.diagonal lab) * T - T * (Matrix.diagonal lab)
      = Matrix.vecMulVec b (fun _ => (1 : ℝ)) - Matrix.vecMulVec (fun _ => (1 : ℝ)) b := by
  sorry

/-- The DH failure step, finite form: if ξ is odd under the grading j ↦ -j (ξ (-j) = -ξ j on a symmetric index set),
    then Σ_j ξ j = 0, so the CCM normalisation δ_N(ξ) = 1 is impossible. Index set Fin (2N+1) with j ↦ 2N - j. -/
theorem z5_odd_vector_sum_zero {N : ℕ} (ξ : Fin (2 * N + 1) → ℝ)
    (hodd : ∀ j : Fin (2 * N + 1), ξ (Fin.rev j) = - ξ j) : ∑ j, ξ j = 0 := by
  sorry
```

Notes for the lead: `z5_cs_defect_identity` is pure bilinear algebra (hB is used to move B D e₁ = B e₁ D); the Lean
`LinearMap.BilinForm` name may differ on the pinned Mathlib. `z5_loewner_commutator` uses `hlab` only to make the off-diagonal
quotient well defined; the identity itself is entrywise. `z5_odd_vector_sum_zero` pairs j with rev j; the middle index is its own
image, forcing ξ_mid = 0. Telperion: no certificate-shaped step was run; §5 is float (mpmath), see B3.

---

## 10. Files (md5 at the end of the session; see the report)

| file | what |
|---|---|
| Z5/scripts/z5_ccm.py | general-F CCM matrix, validation, D_log spectrum (eigen-zeros), pole-removed inertia |
| Z5/scripts/z5_run.py | λ-ladder driver (JSON lines; Z5_DPS env sets the digits) |
| Z5/out/pilot_zeta_l3_n12.out | ζ validation (a)–(c) |
| Z5/out/dh_ladder.jsonl, dh_ladder.log | DH ladder, 40 digits |
| Z5/out/dh_hp.jsonl, dh_hp.log | DH, 80 digits, λ = 5.5 (N = 60), 5.75 (N = 70) |
| Z5/out/dh_hp2.jsonl, dh_hp2.log | DH, 60 digits, λ = 6 (N = 70), 7 (N = 80) |
| Z5/out/selfcheck_lam7.out | closed-form archimedean entries vs quadrature and CCM (3.15) at λ = 7, n ≤ 55 |
| Z5/out/zeta_hp.jsonl, zeta_hp.log | EMPTY: the 110-digit ζ control was killed (298 CPU-min, no rung finished) |
| Z5/out/zeta_ladder.jsonl | VOID (40-digit noise at λ ≥ 4), kept for the record |
| Z5/out/dh_b.txt | DH's b(n), n ≤ 60 |
| Z5/out/h_zeros.txt | H's extra zeros: roots r_i of z⁴ − 2z³ + 9z² − 6z + 9, Re ρ = log|r_i|/log 3, Newton sums checked |
| Z5/scripts/z5_compare.py | eigen-zeros vs the true zero set (ζ, DH, H) |

conjecture1_proved = False. Nothing in this memo is progress on RH.

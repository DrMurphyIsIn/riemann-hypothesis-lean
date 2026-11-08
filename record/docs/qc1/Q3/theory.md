# QC-1 track Q3: the theory read, the toric Lee–Yang mechanism written out, KT-QC1 run on paper

Date 2026-10-17. Round QC-1 (brief qc1/PLAN.md, md5 e8e37c1247a0bc44c28a3f863d18b742, read to EOF; kill test
KT-QC1 = PLAN :47–75 with KT-FF1 v2 = ff1/PLAN.md Addendum 5 as corrected by Addendum 6). Agent qc1-Q3. AI work,
not reviewed. **Revision 2 (same day):** reconciled with track Q4's memo qc1/Q4/density_product.md (md5 0895bc45,
unreviewed; §§2.1–2.2, 4.1, 4.4 read): Q4's Prop 1 is the density line of §1.1, Q4's Prop 2(a)–(b) is Lemma 1(b) by an
independent route, Q4's Prop 2(c) is Lemma 1(c) once Prop 1 pins x ≈ t/2π; the lead's two-polytope question is answered in
§3.2 (plainly: no). Pre-edit copy out/theory_pre_rev2.md (md5 2e423d39). Verdicts unchanged. **Revision 3 (same day):**
applies bb's REVIEW_Q3.md (md5 bb6b3c1d; AI review, not an operator read-back): B1–B6 and W1–W6. Scored against KT-QC1 v2
(PLAN.md Addendum 1, read in full), with new §4.4. Pre-edit copy out/theory_pre_rev3.md (md5 70665776). q3_witnesses.txt
regenerated from a single run (32 lines, md5 50581cab; script unchanged, dc3eb393). Verdicts unchanged. **conjecture1_proved = False. Nothing here is progress on RH.** Labels: PROVED (argument written here) /
COMPUTED (out/q3_witnesses.py → q3_witnesses.txt, md5 of the script dc3eb393; mpmath, single-threaded) / CITED-READ (the
source text read this session, line or page given) / CITED-SECOND / CITED-ABS / FROM MEMORY / CONJECTURED.

Read first: PLAN.md; CORE.md v2026-10-15.11; ff1/gates/gate0.md; ff1/A/anatomy.md (rev 2), ff1/B/ingredients.md (rev 4),
ff1/E/lemma_z.md (rev 3); wall6/gates/gate0.md, wall6/Q1/dictionary.md (§§2.3, 3.1, 5), wall6/Q2/literature.md (§§3, 4, 7,
8); ly1/gates/gate0.md, ly1/A/map.md (§9–10), ly1/B/torus.md (§§0–3); memory project_ly1_lee_yang_torus. Sources: Kurasov–
Sarnak 2004.05678 (wall6/Q2/refs, full text); Olevskii–Ulanovskii 2009.12810 (full text); Alon–Cohen–Vinzant 2303.03201
(§1, Lemma 2.4); Borcea–Brändén 0809.3087 (Introduction, §8, Thm 7.1 statement); Borger 0906.3146 (§§1–3, 6; ff1/B/out/txt);
Gonek–Hughes–Keating math/0511182 (fetched; Thm 1, Thm 2, pp. 2–4); Montgomery 1983 via Gonek–Ledoan 0807.0019 Thm 1
(ly1/A/refs; Montgomery's own text is paywalled: CITED-SECOND).

## 0. One-paragraph answer

The design's four theorem rows each lean on a real theorem, and each theorem, read, says something narrower than the row
(§2, corrections C1–C7). The decisive one is Kurasov–Sarnak's own hypothesis: a stable PAIR with a MONOMIAL functional
equation Q(z) = η z^ℓ P^ι(z) and P(0) = Q(0) = 1. Transcribed to ζ's Hardy form P + χP^ι in the variables w_p = p^{1/2−s},
this hypothesis holds only if the archimedean factor χ is replaced, on a window at height t, by a monomial w^β with
∏ p^{β_p} = Q ≈ t/2π a MULTIPLE of lcm(supp P) (Lemma 1, PROVED). For a Dirichlet polynomial containing every integer
n ≤ N this forces N ≲ log(t/2π); the approximate functional equation needs N ≈ √(t/2π) (W4: at t = 10⁴, log lcm(1..39) =
36.2 against log Q = 7.37). For the y-smooth truncation of the design, with y ≈ log x, it forces t ≥ x^{π(y)(1−o(1))}, while
the bet asks for t ≈ x (W4: x = 10³, log lcm = 19.3 against log(x/2π) = 5.07). **The Lee–Yang / quasicrystal shape and the
regime in which a primes-only polynomial approximates ζ are disjoint, by an exponential margin.** Inside the KS-admissible
range (prime content y ≲ log t) the model is Gonek–Hughes–Keating's prime factor P_X, and GHK's Theorem 1 says ζ =
P_X·Z_X·(1+o(1)) with Z_X the zero factor: the model's zeros are phase points of χ^{1/2}P_X, not ζ's zeros (an ARGUMENT
against QC-c, not a theorem: nothing cited bounds the model-to-ζ zero distance from below; bb B2). Also:
the KS zero density is (ξ·ℓ)/2π = log Q/2π, so the "density coincidence" is the conductor of the functional equation,
automatic for any Hardy form, and the plan's (Σ_p deg_p log p)/2π = log x/2π is wrong by a factor π(y) (C3). Borger's toric
Adams operations have honest finite fixed sets, but they count X(F_p) (a polynomial in p) and act on the ambient torus only:
the model hypersurface carries a Λ-structure iff its zero ordinates are closed under γ ↦ nγ, which ζ's exact ordinates
are not (W3: 2γ₁ = 28.27, nearest zeros 25.01, 30.42; this tests exact zeros, and refutes ψ₂-stability of a model only if
its matching error is below 0.72, bb B4); the Λ-stable hypersurfaces exhibited restrict to Dirac combs (C4). The best mechanism I can write
on the model (§3, mechanism A: product of one-variable stable factors ⇒ Hermite–Biehler near the line) is LY-1's Theorem C
in KS clothes; it PASSES QC-d (the product step fails on DH at a named step with a witness, W1–W2; the G control fails at
Ramanujan / the pole row, W5) and QC-e, and FAILS KT-FF1 item 0 (its conclusion is about the model's zeros; no zero-free
half-plane for ζ), QC-c (by Lemma 1 + GHK), and QC-f (nothing beyond LY-1 Thm C except the negative lemmas here). The
BS-shaped transcription (mechanism B) has no unknown to bound: the primes are the coordinate axes, π(y) is an input, and
the "Riemann–Roch" is the tautological count of smooth numbers (E's Prop E1′ in toric dress); it fails item 0 outright.
Q4's Prop 2 (the KS functional equation forces a divisor BOX with both corners; the design's simplex carries no KS pair for
x ≥ 6, y ≥ 3) is the same fact as Lemma 1(b)–(c), and it settles the lead's question: no BS-shaped mechanism can take its
Riemann–Roch and genus from the simplex and its positivity from the box (§3.2, four reasons).
**First failing item: KT-FF1 item 0, for both mechanisms. Stop rule: fires (no candidate passes QC-a + QC-b + QC-c on paper;
QC-b fails for the design's own RS-type truncation at Lehmer pairs, LY-1, and the KS-shaped variant cannot reach ζ).**
Recommendation to the gate: NO.

## 1. The sources, with exact statements and what each gives the design

### 1.1 Kurasov–Sarnak, "Stable polynomials and crystalline measures", JMP 61 (2020), arXiv 2004.05678 (CITED-READ, full)

- **Definitions (p. 2).** P ∈ ℂ[z_1..z_n] is D-stable if P(z) ≠ 0 whenever every |z_j| < 1. P^ι is P with z_j → 1/z_j.
  P, Q form a **stable pair** iff (1) both are D-stable; (2) there are ℓ ∈ ℕⁿ and a constant η with
  **Q(z) = η z^ℓ P^ι(z)** (their (3)); (3) **P(0) = Q(0) = 1**. "If such ℓ and η exist they are unique."
- Consequences of the definition (PROVED, two lines): z^ℓ P(1/z) is a polynomial iff ℓ_j ≥ deg_j P for every j; Q(0) = 1
  forces the monomial z^ℓ to occur in P with coefficient η^{−1}, so ℓ is the componentwise maximum exponent of P and the
  Newton polytope of P contains both corners 0 and ℓ as support points. Lee–Yang pairs (their example 2, p. 3, citing
  Ruelle [28, Thm 5.12]) are the self-dual case (z_1⋯z_n)P^ι = P with Aij ∈ [−1, 1].
- **Construction (pp. 3–5).** b_j > 1, ξ_j = ln b_j; F(s) = P(b_1^{−s}, …, b_n^{−s}), G(s) = Q(b^{−s}); (15) F(−s) =
  η^{−1} b^{ℓ s} G(s). "The stability conditions on P and Q ensure that all zeroes of F(s) and G(s) are on the imaginary axis
  ℜ(s) = 0" (p. 4). Summation formula (27): Σ_{γ: F(iγ)=0} ĥ(γ) = (ξ·ℓ) h(0) − Σ_k (ξ·k) c_P(k) h(ξ·k) − Σ_k (ξ·k) c_Q(k) h(−ξ·k),
  with c_P the coefficients of log P. Spectrum S_P ⊂ L_+ ∪ −L_+ ∪ {0}, L_+ the additive **semigroup** ℕ-generated by the ξ_j
  (their (13)), not the lattice.
- **Theorem 1 (p. 6).** For any stable pair, μ_P = Σ_{F(iγ)=0} δ_γ (multiplicities) is a positive crystalline measure, a
  Fourier quasicrystal, and almost periodic. **Theorem 2 (p. 12)**, for P = 1 − z_1/3 + z_2²/3 − z_1z_2² with ξ_1/ξ_2 ∉ ℚ:
  unit masses, dim_ℚ Λ = ∞, dim_ℚ S = 2, Λ Delone, |μ̂| not translation bounded (so not a generalized Dirac comb).
- p. 1: Guinand's explicit-formula example "does not give a Fourier quasicrystal, even assuming the Riemann hypothesis".
- **Density (PROVED from (27), one line).** The coefficient of h(0) is ξ·ℓ, so Λ_P has mean density (ξ·ℓ)/2π per unit γ.
  With the FE monomial b^ℓ =: Q_FE this is (log Q_FE)/2π, **independent of P**.
- **What it gives the design.** The forward direction only (stable ⇒ real zeros), for FINITELY many frequencies, with a
  MONOMIAL functional equation, zeros on ℜs = 0 in the variables b^{−s}, i.e. on the UNIT torus. It gives nothing for an
  infinite Euler product or a Γ-factor (WALL-6 Q2 :182–188, agreed). The twist invariance of the pair (WALL-6 Q2 :192–202,
  KT40) stands.

### 1.2 Olevskii–Ulanovskii, "Fourier quasicrystals with unit masses", C. R. 2020, arXiv 2009.12810 (CITED-READ, full)

- **Theorem 1.** If μ = Σ_{λ∈Λ} δ_λ, Λ ⊂ ℝ, is an FQ (μ̂ = Σ a_s δ_s with S locally finite and |μ̂| tempered), then Λ is the
  zero set of an exponential polynomial p(x) = Σ_{k≤n} b_k e^{iγ_k x}, γ_k ∈ ℝ, with real simple zeros. Remark 1 extends
  to c_λ ∈ ℕ (zeros not necessarily simple). The converse is [OU20].
- **Proposition 1.** A positive tempered μ with |μ̂| tempered has **bounded density**: μ(a, b) ≤ C(1 + b − a).
- **Corollary 1.** Λ is a finite union of uniformly discrete sets.
- Method: ψ'/ψ(w) = α − 2πi Σ_{s<0} a_s e^{−2πiws} on Im w > 0, Phragmén–Lindelöf, Paley–Wiener, finitely many frequencies.
- Together with Alon–Cohen–Vinzant Thm 1.1 / Cor. 1.4 (2303.03201 :43–50, :105–106, CITED-READ): an ℕ-valued FQ on ℝ is
  exactly μ_{p,ℓ} for a Lee–Yang polynomial p (no zeros in Dⁿ ∪ (ℂ∖D̄)ⁿ; ACV :23–30) and ℓ ∈ ℝ^n_+; Lemma 2.4: p(0) ≠ 0 is
  part of the characterisation (p Schur stable ⇔ ℝ^n_− ⊂ A(p)^c).
- **What it gives the design.** Two constraints. (i) Any single FQ model of ζ's zeros has bounded density (Prop. 1), so
  the model MUST change with the height: the design's scale filtration is forced, not optional, and its density at height T
  must be log(T/2π)/2π, which by §1.1 means the FE monomial must be Q_FE ≈ T/2π. (ii) The converse (OU + ACV) takes a
  measure ON ℝ as input, i.e. RH (WALL-6 Q2 §4d, KT39); it yields nothing for ζ.

### 1.3 Lee–Yang and real stability in several variables: Borcea–Brändén II, arXiv 0809.3087 (CITED-READ at the cited lines)

- **Stability (:170–185).** H_θ = {Im(e^{iθ}z) > 0}; a polynomial is H_0-stable ("stable") if it is non-vanishing when all
  Im z_j > 0; real stable if also real coefficients. For real polynomials with non-negative coefficients H_0-stable ⇒
  H_θ-stable for every θ ∈ [0, π] ([10, Thm 4.5]).
- **Theorem 8.1 (Lee–Yang [30]), :1158–1161.** For the Ising partition function Z(h) = Σ_σ μ(σ) e^{σ·h}, μ(σ) =
  e^{Σ J_ij σ_i σ_j}: if J_ij ≥ 0 then (a) Z ≠ 0 whenever Re h_i > 0 for all i; (b) all zeros of Z(h, …, h) lie on the
  imaginary axis. Proof via Lieb–Sokal: start from μ ≡ 1, Z = ∏(e^{h_i} + e^{−h_i}) (a PRODUCT of one-variable factors,
  :1192–1196), and apply the operators T = cosh J + sinh J ∂²/∂z_i∂z_j, which preserve weak Hurwitz stability by Theorem 7.1
  (:1076, symbol criterion: T preserves stability iff its symbol is stable). Theorem 8.3 (Lieb–Sokal), :1174–1183.
- Pólya's Hilfssatz II (:1165–1172): G real entire of genus ≤ 1 with only real zeros ⇒ G(z+ia)e^{ib} + G(z−ia)e^{−ib} has
  only real zeros — the one classical device that turns a SUM of two terms into a real-rooted function, and it needs G
  real-rooted as INPUT.
- **What it gives the design.** The only general machinery for PROVING multivariate stability starts from products of
  stable one-variable factors (or from already stable polynomials) and applies stability-preserving linear operators.
  That is the design's own intuition ("the Euler product is the statement that the polynomial is a product of one-variable
  factors"), made precise, and it locates the product step (§3, M2–M4). It also says what the Hardy symmetrisation
  P + χP^ι is: a sum of two terms, exactly the shape Hilfssatz II handles only with real-rootedness as input.

### 1.4 Borger, "Λ-rings and the field with one element", arXiv 0906.3146 (CITED-READ at the cited lines)

- Λ-structure on X flat over ℤ = commuting endomorphisms ψ_p for all primes p with ψ_p ≡ Frobenius on X ×_ℤ F_p (:76–79).
- **Toric Λ-structure (2.2, :396–404; 2.4, :425–431).** For a monoid M, ψ_p: m ↦ m^p on ℤ[M]; toric varieties are colimits
  of monoid spectra and so carry this "toric Λ-action"; on Pⁿ, ψ_p: [x_0 : … : x_n] ↦ [x_0^p : … : x_n^p].
- **Fixed points.** The ℤ-valued Λ-points of toric A¹ are {x : x^p = x ∀p} = {0, 1} (:605–609); the F₁-points of A^d are
  {0,1}^d; Cor. 3.9 (:647–649): the complemented F₁-points of a toric variety are the fixed points of the torus action, as
  many as the Euler characteristic. Cor. 3.5: a separated finite-type Λ-space has finitely many F₁-valued points. Prop. 3.2:
  infinitely many periodic primes ⇒ affine and quasi-finite over ℤ. Lemma 3.3: Frobenius of finite period on a finite-type
  F_p-space ⇒ finitely many points of bounded degree.
- **Point counts (§6).** Thm 6.1 / Cor. 6.2 (:987–1050): the Galois action on H^n_{ét,c}(X_Q̄) of a Λ-scheme is abelian and
  cyclotomic, with ψ_p^* = Fr_p^* (:1012–1016); Cor. 6.4–6.5: #X(F_q) = P(q) for q ≡ 1 mod N, P(t) = Σ(−1)^n r_{m,n} t^m from
  the Hodge numbers (:1048–1050, via the Lefschetz fixed-point formula).
- Non-example 2.9 (:514–538): a smooth proper curve of genus ≥ 1 over ℤ[1/M] has no Λ-structure (as B rev 4 read it).
- **Answer to the plan's question (does the Adams operation's fixed set carry a ψ-type count, as FF-1 item (ii) requires,
  given B rev 4's relative-vs-absolute point?).** For the split torus G_m^n(ℂ), Fix(ψ_p) = {z : z^p = z} = μ_{p−1}^n, of
  cardinality (p−1)^n = #G_m^n(F_p); on a toric variety each torus orbit O ≅ G_m^k contributes (p−1)^k, so #Fix(ψ_p on X(ℂ))
  = Σ_O (p−1)^{dim O} = #X(F_p) (PROVED, one line, for split toric X; consistent with Cor. 6.4). So the toric ψ_p IS a
  relative-Frobenius-type operator with an honest finite fixed set carrying a count — an ADDITION to B rev 4's Λ-ring cell
  (ingredients.md :97 reads "(ii) Pa", part (a) only; it does not say "no fixed set"; bb W2). But the count is #X(F_p), the
  value at p of a FIXED polynomial, one prime
  at a time. A ψ-type count Σ_{p^k≤x} log p is a sum over the INDEX set of the Λ-structure, which no fixed set of any one
  ψ_p, nor the simultaneous fixed set X(F₁) (finite, scale-free: Cor. 3.5), carries. The unknown of Bombieri–Stepanov
  (ν₁ = #Fix) is here known exactly and polynomial; the unknown of ζ (ψ(x)) is not a fixed-point count of anything in
  sight. **Item (ii) is not supplied.** Further (C4 below): ψ_p acts on the AMBIENT torus; it preserves the model
  hypersurface X_M = {M = 0} only if M(z) = 0 ⇒ M(z^p) = 0.

### 1.5 Gonek–Hughes–Keating, "A hybrid Euler–Hadamard product formula for the Riemann zeta function", math/0511182 (CITED-READ, Thm 1–2, pp. 2–4)

- **Theorem 1 (p. 3).** s = σ + it, σ ≥ 0, |t| ≥ 2, X ≥ 2, K ≥ 1 fixed; u ≥ 0 C^∞ of mass 1 supported on [e^{1−1/X}, e];
  U(z) = ∫ u(x) E_1(z log x) dx. Then ζ(s) = P_X(s) Z_X(s) (1 + O(X^{K+2}/(|s| log X)^K) + O(X^{−σ} log X)), with
  P_X(s) = exp(Σ_{n≤X} Λ(n)/(n^s log n)) and Z_X(s) = exp(−Σ_{ρ_n} U((s − ρ_n) log X)). Unconditional (p. 3).
- Heuristic reading (8), p. 3: ζ(1/2+it) ≈ ∏_{p≤X}(1 − p^{−1/2−it})^{−1} ∏_{|t−γ_n|<1/log X} i(t−γ_n) e^γ log X. "Near height
  T we are approximating part of the zeta function by a polynomial of degree about log T/log X. The rest of the zeta
  function, which comes from the zeros we have neglected, is approximated by the finite Euler product … in order for the
  error terms in (5) to be smaller than the main term, it is necessary to work in an intermediate regime, where both the
  zeros and the primes contribute" (p. 3).
- **Theorem 2 (p. 4)**, moments of P_X: for X = O((log T)^{1/(1−c+ε)}), (1/T)∫_T^{2T} |P_X(σ+it)|^{2k} dt = a(k,σ)F_X(k,σ)
  (1 + O_k(1/log X)) uniformly in c ≤ σ ≤ 1. Conjecture 2 (Splitting), p. 4: X = O((log T)^{2−ε}).
- **What it gives the design (measurement only, as the plan requires).** The quantity ζ/P_X = Z_X·(1+o(1)) is the zero
  factor: it VANISHES at ζ's zeros and is ≍ 1 off them. A primes-only model at scale X is P_X up to the archimedean
  normalisation; the distance from the model to ζ is therefore |Z_X − 1|-sized, which is not small near any zero. Theorem 2
  is the statement that, for X ≲ (log T)^{2−ε}, the prime factor behaves as a Steinhaus random model with no zero
  information. The admissible range of §1.1 (Lemma 1) is this X range.

### 1.6 Montgomery 1983, "Zeros of approximations to the zeta function" (Studies in Pure Math., Birkhäuser), via Gonek–Ledoan 0807.0019 Thm 1 (CITED-READ at :29–57; Montgomery CITED-SECOND)

- Gonek–Ledoan Theorem 1 (:29–45): the zeros of F_X(s) = Σ_{n≤X} n^{−s} lie in a strip α < σ < β with β < 1.72865; for X
  large F_X has no zeros in σ ≥ 1 + 2 log log X/log X (Turán); "for any constant c with c > 4/π − 1 there exists X_0(c)
  such that if X ≥ X_0(c), then F_X(s) has at most a finite number of zeros in the half-plane σ > 1 + c log log X/log X";
  "The last two assertions are due to Turán [9] and Montgomery [4]" (:57). The existence half — zeros with σ > 1, indeed up
  to σ ≈ 1 + (4/π − 1) log log X/log X, for X large — is Montgomery's as well (CITED-SECOND: Springer abstract as returned by
  search; LY-1 A/map.md :229; LY-1 B COMPUTED σ_max(19) ≥ 1.007, torus.md :4).
- **What it gives the design.** In the variables w_p = p^{1/2−s}, a zero with σ > 1 has |w_p| = p^{1/2−σ} < p^{−1/2} < 1
  for every p: the PARTIAL SUM Σ_{n≤X} n^{−s} has a lift with zeros inside the polydisc, so it is not D-stable. Scope (bb
  B1(c), W3): Montgomery's theorem (CITED-SECOND) is about the partial sums, not about the design's y-smooth truncation
  (PLAN :88); for the y-smooth truncation the slice-torus zeros come from LY-1 Thm B's Bohr-edge argument (map.md :224–231,
  PROVED there for N ≤ √(t/2π)), and v2's QL2 (bb's claim, unrefereed) covers reading (ii). For the partial sums the plan's
  "probably not Lee–Yang" is a theorem; for the smooth truncation it is LY-1 Thm B.

### 1.7 LY-1 and WALL-6, the lines the mechanism must beat (CITED-READ, team files)

- ly1/B/torus.md :88–93: twist theorem (PROVED): for completely multiplicative unimodular f, the lift is A_ζ(f(p)z_p), a
  torus rotation; every torus-wide quantity coincides with ζ's. ly1/A/map.md :224–251: Theorem B (Dirichlet truncation: slice
  zeros for every σ ∈ (1/2, σ_N)), Theorem C (holomorphic Euler truncation: the torus sup of the HB ratio FACTORISES over
  primes; near-line HB holds iff S_X < log(t/2π), S_X = 2Σ_{p≤X} log p/(√p − 1), so X ≲ (log t)²/16; as X → ∞ it fails at
  every height), Corollary D (twist invariance; "It can separate 'Euler product' from 'not' (DH has m_y = 0) … cannot see
  anything finer"). ly1/B/torus.md :25 (the archimedean variable v = χ·lcm^{ix} has frequency log(t/2π) − log lcm(1..N),
  negative for N ≥ 5: "no same-sign polynomial representation in prime coordinates"); :248 (DH's two-product combination has
  zeros on the slice tori, COMPUTED). ly1/gates/gate0.md :8–9 (regime off-line zero of ζ_33 at 0.576484 + 7005.084141i, a
  Lehmer-type close pair, lead-confirmed), :33 (uniform-in-N statements are RH-equivalent, Bagchi), :49–51 (positivity must
  be non-translation-invariant on the Bohr torus; KS/ACV are intrinsically translation-invariant).
- wall6/Q2/literature.md :164–206 (KS read; twist invariance of the pair, KT40), :210–262 (OU/ACV/Wei converse: circular,
  F0, LY-1), :647–649 (classification row: "stable pair / Lee–Yang, finite n: no (infinitely many generators, Γ-factor)";
  "torus-wide, n = ∞: fails for ζ's lifts, twist-invariant"). wall6/Q1/dictionary.md :296–332 (Prop 4, twists as complex
  translations), :576–603 (KT43), :371 and :457–502 (G and its local factor at 3).

## 2. Corrections to the design table (PLAN :12–37)

- **C1 (row 1, "Torus and line": KS hypothesis).** KS needs a stable PAIR with a monomial FE and P(0) = Q(0) = 1, finitely
  many variables, zeros on the unit torus. "Restricting a Lee–Yang polynomial to a Kronecker line gives a positive FQ whose
  spectrum lies in the lattice generated by the frequencies" is correct for ACV's Lee–Yang polynomials with ℓ ∈ ℝ^n_+ (KS
  self-dual case), with "semigroup" for "lattice". For ζ the natural variables are w_p = p^{1/2−s} (the line ℜs = 1/2 is the
  unit torus only after this rescaling), and the FE factor χ is not a monomial: §3 Lemma 1 says exactly when the Hardy
  form has KS shape.
- **C2 (row 1 of the table, Frobenius).** "Theorem for toric varieties" is true of the toric Λ-structure on the AMBIENT
  torus / toric variety. Its fixed sets count X(F_p), polynomial in p (§1.4); they carry no ψ-type count; and the operation
  does not act on the model hypersurface unless the latter's line zeros are dilation-closed (C4). Row 1's "fixed points
  count primes" is false as stated: the primes are the coordinate axes, their number π(y) is the dimension, an input.
- **C3 ("Density coincidence").** The KS zero density is (ξ·ℓ)/2π = (log Q_FE)/2π, where Q_FE is the FE monomial, whatever
  P is (§1.1). For a self-dual KS pair ℓ = deg vector, and for the y-smooth truncation up to x that is D_p = ⌊log x/log p⌋,
  so Σ_p D_p log p = log lcm(y-smooth ≤ x) ≈ π(y) log x, not log x (W4: x = 10⁶, y = 13: 77.66 against log(x/2π) = 11.98).
  The plan's "(Σ deg_p·log p)/2π = log x/2π on P_{x,y}" is off by a factor ≈ π(y). The coincidence that does hold is the
  trivial one: in the Hardy form the FE factor is χ ≈ η(t/2π)^{−it} with ξ·ℓ = log(t/2π), so the model's density equals
  N'(T) = (1/2π) log(T/2π) BY CONSTRUCTION, for every P. It carries no information about P_{x,y}. (Track Q4's question is
  thereby answered at the density level; the S(T) level is beyond any KS crystal, whose counting function is
  (ξ·ℓ)T/2π + almost-periodic bounded.)
- **C4 (Frobenius on the model, new).** ψ_n(z) = z^n restricted to the Kronecker line z_p(t) = p^{−it} is the dilation
  t ↦ nt (PROVED: (p^{−it})^n = p^{−int}); its only fixed point on the line is t = 0. X_M = {M = 0} is ψ_n-stable iff M(z) =
  0 ⇒ M(z^n) = 0, which on the line says nΛ ⊆ Λ for the zero set Λ. ζ's exact ordinates are not dilation-closed (W3: 2γ₁ =
  28.2695, nearest zeros 25.0109 and 30.4249, distance 2.155, COMPUTED). Quantitatively (corrected per bb B4): if every
  model zero lies within ε of a ζ zero and |λ₁ − γ₁| < ε, then ψ₂-stability of the model needs |2γ₁ − γ_k| < 3ε for some k,
  so the dilation test refutes ψ₂-stability only for ε < 2.155/3 ≈ 0.72; at v2's QC-c threshold (half the mean spacing,
  ≈ 3.9 at γ₁ and ≈ 2.1 near 28) every point lies within half a spacing of a zero and a single-zero dilation test refutes
  nothing. Revision 2's "error < 2" was wrong. What stands: ψ_p acts on the ambient torus, on the line it is t ↦ pt, and
  ψ_p-stability of X_M is a property of M's EXACT zero set, which the design does not control. The Λ-stable hypersurfaces I
  can exhibit are subtori and their torsion translates (z^a = ζ z^b with ζ^{n−1} = 1 for the admissible n), whose line
  restrictions are generalized Dirac combs — the degree-0 / FF-type objects of WALL-6 (gate :27–28); the classification of
  all Λ-stable hypersurfaces is NOT proved here (§6). So "the model curve carries no Frobenius" is PROVED only for models
  whose zero set is exactly known and not dilation-closed, and for the exhibited Λ-stable family it is "the model is a Dirac
  comb"; for a general model it is the statement that the design supplies no Frobenius on X_M, not that none can exist.
- **C5 (row 2, toric RR).** P_{x,y} = {k ≥ 0 : Σ k_p log p ≤ log x} is not a lattice polytope and its normal fan is
  irrational (the facet normal (log p)_p), so there is no toric variety "of P_{x,log x}"; toric Riemann–Roch (h⁰(X_P, O(D_P))
  = #(P ∩ ℤⁿ), Fulton §3.5 / Cox–Little–Schenck Prop. 4.3.3, CITED-ABS) does not apply. What is true is the tautology
  #(P_{x,y} ∩ ℕ^{π(y)}) = Ψ(x, y) by unique factorisation. Dilation by m sends x to x^m, which under KT-FF1's definition of
  "scale" (the x at which ψ is bounded) IS a change of scale; "degree m free at fixed scale y" renames y as the scale. The
  Newton polytope of an actual model polynomial is conv(supp), a lattice polytope ⊂ P_{x,y}; Khovanskii's genus formula
  (geometric genus of a NONDEGENERATE hypersurface in the torus = # interior lattice points of its Newton polytope,
  Khovanskii 1978, FROM MEMORY; Q2 owns the statement) needs nondegeneracy, not automatic for arithmetic coefficients, and
  gives the genus of an (n−1)-fold, which enters no inequality about the LINE restriction (whose zero count is fixed by
  C3). Also: the polytope row describes the hyperbolic-cross truncation (all smooth n ≤ x), which is NOT a product of
  one-variable factors (LY-1 B :27), while the Lee–Yang row needs the product, i.e. the box truncation ∏_p Σ_{k≤D_p}; the
  two rows refer to different polynomials.
- **C6 (row 3, genus window; scoped per bb B3, agreeing with Q2).** An interior lattice point of P_{x,y} has every k_p ≥ 1,
  so it is n = P(y)·m with P(y) = ∏_{p≤y} p the primorial and m y-smooth, m < x/P(y): the interior count is Ψ(⌊(x−1)/P(y)⌋, y)
  (PROVED, one line; the lattice hull has no more interior points). It is 0 whenever θ(y) ≥ log x: identically 0 for y =
  c·log x with c > 1, and 0 infinitely often at c = 1 — the plan's y ≈ log x. For c < 1 it is unbounded and e^{o(log x)}
  (growth law Q2's to pin; de Bruijn FROM MEMORY). So g(x) := # interior lattice points is a zero-free NUMBER in FF-1's window
  (gate0.md :127–129 asked for one) only for c < 1, and the design's own choice y ≈ log x sits at the edge where it vanishes
  infinitely often. But FF-1's
  window came from the inequality |ψ(x) − x| ≤ (2g+1)√x, and nothing in the toric model produces that or any inequality in
  which g appears (§3.2). A genus with no Riemann–Roch using it is a number.
- **C7 ("Analytic backbone").** GHK Thm 1 is correctly placed (measurement only). Read as a measurement it is the
  ARGUMENT against QC-c in the KS-admissible range (§3.3): the model is P_X and ζ/P_X = Z_X carries the zeros. It is not a
  proof that the model's zeros are far from ζ's (bb B2); under v2 the Gram-point control and bb's QL4 risk are to be RUN (Q1).
- Confirmed as stated: Montgomery's obstruction (§1.6, now a theorem rather than "probably"); the LY-1 twist obstruction; the
  positions filter (C3, C5: the counts here are counts and no sign appears anywhere).

## 3. The candidate mechanisms on the model, and the lemma that governs both

### 3.1 Lemma 1 (KS shape of the Hardy form; PROVED)

Setting. Variables w_p = p^{1/2−s} for p ≤ y (|w_p| = 1 on ℜs = 1/2; the polydisc |w_p| < 1 is σ > 1/2). A Dirichlet
polynomial A(s) = Σ_{n∈S} a_n n^{−s} with S a finite set of y-smooth integers lifts to P(w) = Σ a_n n^{−1/2} w^{α(n)},
α(n) the exponent vector; A(1−s) lifts to P^ι(w) (same coefficients), PROVED one line. The Hardy form Z = A(s) + χ(s)A(1−s)
lifts to P + χ P^ι. On a window about height t, χ(1/2+it) = e^{−2iθ(t)} = η(t)·(t/2π)^{−it}(1 + O(1/t)) with |η| = 1 (LY-1 B
:26, COMPUTED to 1e−8 there). Let L := lcm(S) = ∏ p^{D_p}, D_p = max_{n∈S} α(n)_p.

**Lemma 1.** (a) If χ is adjoined as an independent variable u, every polynomial representative w^a u^b (P + u P^ι) has
F(0) = 0; none is D-stable or KS-normalised. (b) If χ is replaced by a monomial η w^β (so Q_FE := ∏ p^{β_p} is y-smooth and
plays t/2π), then P + η w^β P^ι is a polynomial iff L | Q_FE; in that case F := P + ηw^βP^ι has F(0) = 1, top monomial ηw^β,
and (F, η̄w^βF^ι) = (P + ηw^βP^ι, P + η̄w^βP^ι) satisfies KS (3) with ℓ = β and the normalisation, so it is a KS stable pair
iff both are D-stable. Its KS density is (log Q_FE)/2π. (c) If S contains every n ≤ N then L = lcm(1..N) = e^{ψ(N)}, and (b)
needs log(t/2π) ≥ ψ(N) ≈ N; the approximate functional equation needs N ≈ √(t/2π). If S is the y-smooth integers ≤ x then
log L = Σ_{p≤y} ⌊log x/log p⌋ log p ≥ π(y) log x − θ(y), so t/2π ≥ x^{π(y)}·e^{−θ(y)}.
*Proof.* (a) Every monomial of P + uP^ι either comes from P (exponent α(n) ≥ 0, zero only for n = 1, coefficient 1) or carries
u. A shift by w^a u^b that makes all exponents non-negative must have a ≥ max_n α(n) = D ≠ 0 if S ∋ some n > 1 (to clear
u·w^{−α(n)}) — then the monomial 1 of P becomes w^a ≠ 1 — or keep a = 0, leaving negative exponents. So no representative has
a constant term, F(0) = 0, and the origin is an interior point of the polydisc. (b) P^ι has exponents −α(n); w^β P^ι is a
polynomial iff β ≥ α(n) for all n ∈ S iff β ≥ D iff L | Q_FE. Then F(0) = a_1 = 1 (n = 1 in P) provided Q_FE ∉ S; if Q_FE ∈ S
(a box truncation with β = D) then F(0) = 1 + η a_{Q_FE} Q_FE^{−1/2} and the top coefficient is a_{Q_FE}Q_FE^{−1/2} + η, and one
renormalises by F(0), nonzero when |a_{Q_FE}| < √Q_FE (bb W1; conclusion unchanged). The only monomial of degree β is
η w^β·a_1 (n = 1 in w^βP^ι), and w^β F^ι = w^β P^ι + η P = η(P + η̄ w^β P^ι): KS (3) with constant η̄⁻¹ = η and the second
polynomial normalised to 1 at 0. Density from §1.1. (c) Arithmetic. ∎
Numbers (W4, COMPUTED): t = 10⁴: N_AFE = 39, log lcm(1..39) = 36.21 vs log Q = 7.37; t = 10⁶: 397.8 vs 11.98; t = 10⁸: 3989.7
vs 16.58. Smooth: x = 10³, y = 6: 19.27 vs 5.07; x = 10⁴, y = 9: 33.63 vs 7.37; x = 10⁶, y = 13: 77.66 vs 11.98.

**Agreement with Q4 (density_product.md, read after the first version of this memo).** Q4's Prop 2(a) — a KS pair has
supp P ⊆ [0, ℓ] with both corners present, i.e. in integers every supported n divides n_top := ∏p^{ℓ_p} ∈ supp — is Lemma
1(b)'s "L | Q_FE" seen from the support side (there the FE exponent is the top of P; here, for the Hardy form, it is the
archimedean monomial, and the two coincide: n_top(F) = Q_FE). Q4's Prop 2(c) — the design's simplex P_{x,y} (ALL y-smooth
n ≤ x) carries no KS pair for x ≥ 6, y ≥ 3, because lcm{y-smooth n ≤ x} > x ≥ n_top — is Lemma 1(c) with Q4's Prop 1
(density log n_top/2π, so n_top ≈ t/2π ≈ x) substituted. Both derivations are elementary and agree; Q4's form is the
cleaner statement for the gate: **on the design's own polytope, QC-b in v2's reading (i) (multivariate Lee–Yang in prime
coordinates) is refuted structurally, not numerically.** Scope (bb B1(b), = REVIEW_Q4 B4): reading (i) only; reading (ii),
real-rootedness on the whole line, is not touched by Prop 2 or by Lemma 1(a), because ACV Thm 1.1 carries a real-rooted
exponential polynomial by a Lee–Yang polynomial after a monomial change of variables that is in general not the prime-
coordinate one (LY-1 A/map.md :28–29); for reading (ii) the relevant negative is LY-1 Thm B (slice-torus zeros for N ≤
√(t/2π)) together with ACV Cor. 3.3 (real-rooted on the whole line ⇔ no zeros on any slice torus, for ℚ-independent
frequencies). Q4's
LY1–LY5 are M1–M5 below without the Hermite–Biehler step; its verdict that the product step carries only the ℜs > 1
information agrees with M4 and §3.3 (M5 extracts, for the MODEL only, the near-line strip of LY-1 Thm C; it extracts
nothing about ζ). Q4's §4.4(2) (the Euler factor rescaled to the critical line has a non-stable KS partner) is why M3's
stability is one-sided and the Hardy form, with the archimedean monomial, is needed for any pair at all.

Consequence. Lemma 1(a) is LY-1 B :25 made exact (the "wrong sign" there is the F(0) = 0 here). Lemma 1(b)–(c) is new as a
quantitative statement: **the KS/quasicrystal shape is available only for truncations whose lcm divides the conductor
t/2π, i.e. with prime content ≲ log t, exponentially below the approximation regime.** Three bounds point the same way but
are not the same boundary (bb B5): Lemma 1 gives θ(y) ≤ log(t/2π), i.e. y ≲ log t; LY-1 Thm C gives X ≲ (log t)²/16; GHK Thm 2
gives X = O((log T)^{1/(1−c+ε)}), Conjecture 2 X = O((log T)^{2−ε}). They agree only up to a power of log t; what they share is
log X = O(log log t), which is the regime of bb's QL4 risk (Selberg CLT: if log y = o(log T), |N − N_M| ≥ 1 on most of
[T, 2T]).

### 3.2 Mechanism B: the Bombieri–Stepanov transcription to the toric hypersurface (what plays what)

| BS (A/anatomy.md S1–S11) | toric transcription (the design's objects) | status |
|---|---|---|
| the curve C | the hypersurface X_M = {M_x = 0} ⊂ T^{π(y)} (or its compactification in a toric variety whose fan is that of conv(supp M_x)) | defined; X_M is an (n−1)-fold, n = π(y) |
| the rational points C(F_q) = Fix(Frob) | ? — the only fixed sets available are Fix(ψ_p) on the ambient torus (= X(F_p), §1.4) and the F₁-points {0,1}^n; X_M is not ψ_p-stable (C4) | **no object**: the primes are the coordinates, π(y) is an input |
| Frobenius φ, (f∘φ) = q·(f), s∘φ = s^q | ψ_p: w ↦ w^p; on the line t ↦ pt; M∘ψ_p ≠ M | acts on the ambient torus only |
| R_m = L(mP₀) and Riemann's inequality | polynomials with support in a dilate of the Newton polytope; dim = lattice-point count (Ψ(x^m, y) for the m-th dilate of P_{x,y}) | exact count; the "degree" m changes the scale x ↦ x^m (C5); no −g: no H¹ |
| the twin δ (semilinear, c ↦ c^r) | no additive r-th power on ℂ[w]; the only candidate is ψ_p itself, which is not semilinear on coefficients | **absent** (as E rev 3 :107, :172) |
| Lemma Z: zeros ≤ poles on C | for the LINE restriction: Jensen / the argument principle for the exponential polynomial F(s) = M(b^{−s}): zero count in [0,T] = (ξ·ℓ)T/2π + O(1) (KS (27)) | present, and already saturated: it is C3's density, with no unknown in it |
| S8: r(ν₁ − 1) ≤ ℓr + mq | a polynomial of multidegree ≤ D vanishing on Fix(ψ_p) = μ_{p−1}^n needs D_q ≥ p − 1 for some q (Combinatorial Nullstellensatz, CITED-ABS) | an inequality between p and ⌊log x/log q⌋, all known; **no ψ(x), no zero of ζ** |
| genus g | # interior lattice points of conv(supp M_x) (Khovanskii, if nondegenerate; C5–C6) | a number; enters no inequality |
| S10 covers, S11 amplification | — | nothing to amplify |

Verdict on B: the transcription has no unknown. Every quantity on the right is exhibited and known (item 4 passes
vacuously); no step produces an inequality about ψ(x) or about a zero of ζ (item 0 fails). It is E's Prop E1′ (existence by
counting IS the bound) in several variables: the count of smooth numbers is the dimension, and nothing is bounded by it.

**The two-polytope question (the lead, after Q4).** Can a BS-shaped mechanism use the simplex P_{x,y} for Riemann–Roch and
genus and the divisor box D(n_top) for positivity? **No.** Four reasons, each sufficient.
1. In Bombieri–Stepanov the Riemann–Roch space, the Frobenius and Lemma Z live on ONE curve: the auxiliary function f is
   produced by the dimension count (S6) INSIDE the RR space and Lemma Z (S8) is applied to THAT f. A polynomial has one
   support. If f is drawn from the simplex space, its support is generically the simplex and Prop 2(a) denies it any KS
   functional equation, so no Lee–Yang / stability statement about f exists; if the vanishing conditions are rigged to force
   supp f ⊆ D(n_top), the RR space was the box all along, with dimension τ(n_top) and interior count ∏(ℓ_p − 1), and the
   simplex count Ψ(x, y) never entered.
2. The only "zeros ≤ poles" available on the model is the KS count of the line restriction, (log n_top)T/2π + bounded
   (Q4 Prop 1; §1.1). It is an identity, saturated, and depends on n_top alone — not on the genus of either polytope, not on
   the dimension of either lattice-point space, not on ψ(x). There is nothing for a positivity statement on the box to
   bound that a count on the simplex could have set up.
3. The genus is attached to the hypersurface X_f of the actual f (Khovanskii: interior points of conv(supp f), if
   nondegenerate). Reading the genus off P_{x,y} while f lives in D(n_top) assigns to X_f the genus of a different variety.
   And neither genus appears in any inequality the model produces (C6).
4. BS's "degree separate from scale" (5a) would need the box to dilate while the simplex (the scale) stays fixed; but the box
   is pinned by Q4's Prop 1 to n_top ≈ t/2π ≈ x, i.e. to the scale, and dilating it (n_top ↦ n_top^m) changes the KS density
   to m log n_top/2π, which no longer matches ζ. The positivity polytope cannot move at fixed scale.
So the design's two rows (RR / genus on the simplex; Lee–Yang on the box) are not two aspects of one object; they are two
objects, and no mechanism of BS shape can be built across them. This sharpens C5.

### 3.3 Mechanism A: product stability ⇒ Hermite–Biehler near the line (the best I can write)

Steps, for an L-function F with coefficients a_n, box truncation at (x, y) with D_p = ⌊log x/log p⌋:
- **M1.** Lift Σ_{n: p|n ⇒ p ≤ y, α(n) ≤ D} a_n n^{−s} to the torus as P(w) = Σ a_n n^{−1/2} w^{α(n)}. Defined for every
  Dirichlet series.
- **M2 (uses the Euler product).** If a_n is multiplicative, P(w) = ∏_{p≤y} P_p(w_p) with P_p(w) = Σ_{k≤D_p} a_{p^k} p^{−k/2} w^k.
  Statement, true iff a is multiplicative on the box. **First step using the product structure.**
- **M3 (uses Ramanujan / the pole-free half-plane of the local factor).** Each P_p is D-stable. For ζ and for completely
  multiplicative unimodular a: P_p(w) = Σ_{k≤D}(a_p w/√p)^k has its roots exactly on |w| = √p > 1 (PROVED: roots of the
  geometric partial sum are the (D+1)-th roots of unity ≠ 1 in a_p w/√p; W2 COMPUTED for p = 2, 3, 7, 13, 17). The inference
  uses a_{p^k} = a_p^k with |a_p| = 1, i.e. local degree 1 and |α(p)| = 1 — a d = 1 feature in KT53(a)'s list (Λ_F = Λ,
  m_{p,k} ≡ 1).
- **M4.** A product of D-stable polynomials is D-stable; hence P ≠ 0 on the polydisc: the box truncation of ζ is zero-free
  for σ > 1/2 on the whole torus (true, and twist-invariant: LY-1 Cor. D). Note (Q4 §4.4, agreed): M2–M4 together are the
  torus form of "ζ ≠ 0 for ℜs > 1" and no more; the box truncation of the Euler product has no zeros at all, and the zeros
  of any truncation that has them are cancellation zeros, appearing exactly where the product structure has been destroyed
  (the hyperbolic cross is not a product). The product step is RH-blind. M5 is the one step below that goes beyond this,
  and it does so only for the model Z.
- **M5 (Hermite–Biehler, LY-1 Thm C).** For the Hardy form Z = P + χP^ι, a zero with σ = 1/2 + δ > 1/2 needs |χ|·|P^ι/P| ≥ 1;
  the torus sup of |P^ι/P| on the slice |w_p| = p^{−δ} factorises over primes (uses M2), so Z is zero-free in 1/2 < σ <
  1/2 + y_c above the height where (t/2π)^δ > 1/m_δ, i.e. S_X < log(t/2π) + O(δ) (LY-1 A Thm C, B :148–198; the Euler-model
  version is kernel-checked, memory LY-1 :22–27). For the KS-shaped variant (Lemma 1(b), χ ↦ ηw^β, L | Q_FE) the same
  argument runs with Q_FE in place of t/2π; full D-stability of P + ηw^βP^ι (QC-b globally) is not proved here (CONJECTURED
  for L ≪ Q_FE; the stage-0 screen, track Q1, decides).
- **M6 (conclusion).** The MODEL Z has no zeros in a near-line strip above an explicit height; in the KS-shaped variant its
  line zeros form a positive FQ of density (log Q_FE)/2π.

What A says about ζ: nothing. M6 is about Z. The step that would connect Z to ζ is QC-c, and Lemma 1(c) plus GHK Thm 1 say it
cannot hold in A's range: with log L ≤ log(t/2π), A's P is (up to the archimedean normalisation and the weights
v(e^{log n/log X})) GHK's P_X with X ≤ y ≲ log t, and ζ(1/2+it) = P_X·Z_X·(1+o(1)) with Z_X vanishing at ζ's zeros; Z's
zeros are the points where arg(χ^{1/2}P_X) ≡ π/2 (mod π) — Gram-type points of the Euler model (Gonek 2012 Thm 6.2, CITED-
SECOND via LY-1 memory), which coincide with ζ's zeros only in mean density (C3) and not at Lehmer pairs. Any uniform
closeness statement is RH-equivalent (LY-1 gate :33). This paragraph is an ARGUMENT, not a proof (bb B2): GHK Thm 1 locates
the zeros in Z_X; the identification of the model's zeros with Gonek's phase points is CITED-SECOND; no theorem cited bounds
the model-to-ζ zero distance from below, and v2 requires the Gram-point control and the QL4 test to be run (Q1). Outside A's
range (the AFE regime N ≈ √(t/2π)) the Hardy form is not KS-shaped (Lemma 1), M2 fails (the hyperbolic cross is not a
product, LY-1 B :27; C5), M4 fails (partial sums: Montgomery, §1.6; y-smooth truncations: LY-1 Thm B), and QC-b fails at
Lehmer pairs (LY-1 gate :8–9, COMPUTED there, lead-verified). **A's QC-b reading under v2:** M5 is a near-line slice-torus
strip statement, 1/2 < σ < 1/2 + y_c above Q_X(y_c) — none of v2's (i), (ii), (iii) in full (not torus-wide Lee–Yang, not
real-rootedness on the whole line, not a stated window of the line). Scored "not met under any v2 reading; strip form only".

## 4. KT-QC1 on paper

### 4.1 KT-FF1 v2 items 0–6 (Addendum 5 as corrected by Addendum 6)

| item | mechanism A (product ⇒ HB) | mechanism B (BS transcription) |
|---|---|---|
| **0** conclusion for ζ | **FAIL.** The conclusion is "the model Z is zero-free in 1/2 < σ < 1/2 + y_c above Q_X(y_c)" — about Z, not ζ. No ψ-inequality, no zero-free half-plane for ζ: "no RH content, cannot PASS". Its only ζ-statement would be via QC-c, which fails by theorem in A's range (§3.3). | **FAIL.** The only inequality derivable (S8 row of §3.2) relates p to ⌊log x/log q⌋. The template inequality \|ψ(x) − x\| ≤ (2g+1)√x with g = # interior lattice points can be WRITTEN (RH-strength, consistent with Littlewood and Büthe since g → ∞ and g = e^{o(log x)}) but no step produces it: "PASS as a stated target" in B rev 4's sense (ingredients.md :443, Deninger row), scored FAIL because the item asks for M's conclusion, and M has none. |
| **1** curves + FF control | FAIL. For C/F_q there is one variable u = q^{1/2−s}; M3 ("the one-variable factor is stable") is RH for C restated (WALL-6 Q2 :203–206; LY-1 B :254–268) — asserted, not derived; no Stepanov bound, no cover, no amplification appear. FF control: defined (P_FF(T) with T = u/√3), fails at M3 (roots at \|u\| = √3/2.6145 = 0.6625 < 1, PROVED from \|α\| = 2.6145), which is the CONCLUSION, not a step using the curve. Fails at the wrong place. | FAIL. Over F_q the transcription reverts to nothing (no fixed set, no δ); it does not reproduce S1–S9. |
| **2** DH, EP5, EPQ2 + G control | **PASS as to naming (DH): QC-d below.** DH: M1 defined; M2 FALSE — a_6 = 1 ≠ a_2a_3 = −κ² = −0.0807 (W1, exact); the inference of M2 is the Euler product (completely multiplicative coefficients); witness that the conclusion of M2–M4 is false too: the two-product lift c∏P_p^χ + c̄∏P_p^χ̄ (DH = 2Re(cχ(n)), c = (1 − iκ)/2, W1) vanishes at the real point w_p = ρ·sign_p, ρ = 0.9124…, inside the polydisc, with both products ≠ 0 there (W2). EP5, EPQ2: no Euler product (dictionary :355–356): M2 FALSE at the first non-multiplicative coefficient; same axiom. **G control: DEFINED and fails at M3 at the right axiom** — G's coefficients are multiplicative (dictionary :371), M2 holds; at p = 3 the local factor P_FF(T)/((1−T)²(1−3T)), T = 3^{−s}, has a pole at T = 1/3, \|w\| = 1/√3 < 1 (G's pole row on ℜs = 1), its Taylor coefficients a_{3^k} = 1, 3, 17, 61, 204, 644, 1975, 5979, 18002 grow like 3^k (Ramanujan fails), and the box factor P_3 has a root at \|w\| = 0.420–0.472 < 1 for D = 2, 4, 6, 8 (W5), against \|w\| = √3 for ζ's factor. M3's inference uses the local factor's pole-free closed unit disc, i.e. the single pole / Ramanujan — G's axiom (Addendum 6 E1 respected: Ramanujan is named as G's axiom, not as an Euler-product consequence). "On a ψ-bound route DH must fail at the Stepanov step": not applicable (A is not a ψ-bound route) — which is item 0's failure, not item 2's. | FAIL: the transcription takes no L-function as input beyond the support of its coefficients; on DH, EP5, EPQ2 and G the smooth-number count and the fixed sets are identical to ζ's (they depend on x, y only); no step is false or undefined. Blind (KT54). |
| **3** same-count pairs | PASS. (genus-2 curve over F_3, FF fake): M3's truth value differs (roots on \|u\| = 1 for the curve by Weil; 0.6625 for the fake). (L(s,χ), DH) with χ DH's own character, the odd character mod 5 with χ(2) = i (v2 QC-e; bb W4): M2's truth value differs (χ completely multiplicative, so the lift factorises trivially; DH not, W1). The real even χ_5 is the second control, same outcome. | FAIL: no step depends on the object. |
| **4** non-circular parameters | PASS. x, y, D_p, Q_FE (the y-smooth integer nearest t/2π), η(t): all exhibited from primes and archimedean data. | PASS (vacuous): x, y, lattice-point counts, interior counts; no zero anywhere. |
| **5a** RR at every degree at each fixed scale | FAIL: A has no Riemann–Roch. | FAIL: the count Ψ(x^m, y) under dilation m is at scale x^m (C5); at fixed x there is no free degree; a count is not an inequality (E Prop E1′). |
| **5b** genus unbounded and e^{o(log x)} without the zeros | FAIL: no genus. | PASS as a number only for y = c·log x with c < 1 (C6, bb B3: the interior count is Ψ(⌊(x−1)/P(y)⌋, y), identically 0 for c > 1 and 0 infinitely often at the plan's c = 1); FAIL at the design's own y ≈ log x; vacuous in any case, since it enters no inequality; and under v2 QK10 the genus must be the one in M's own dimension count on the polytope M uses, which B has not got (B's "RR" is a count on the simplex with no inequality). |
| **6** Dedekind / Siegel routing | Declaration (KT60 vocabulary): fed ζ_K = ζ·L(s,χ_D), A's M3 breaks at a named d = 1 step — the geometric-series root locus \|w\| = √p uses a(p^k) = a_p^k with \|a_p\| = 1 (Λ_F = Λ, m_{p,k} ≡ 1: KT53(a)); for a split prime the degree-2 local factor's box truncation Σ(k+1)(w/√p)^k has roots INSIDE the unit disc for small D (W6: p = 2, D = 3: 0.857; D = 6: 0.985; D = 13: 1.120), so M3 is not a P*-consequence. Outcome (α): A concludes NOTHING about a real zero β₁ of L(s,χ_D). KT53(a) named ⇒ a ζ-only shape, calibration set EMPTY by theorem (CORE :19–20), never "passed". Consistency with the verified ζ_K zeros: vacuous. Formally PASS (names its d = 1 step); substantively dead for RH via P* (KT60 (α)). | FAIL: no statement about any zero. |

Stop rules (KT-FF1): the user's condition (items 1 and 2) FIRES for both (A fails 1; B fails 1 and 2). The lead's screen
(items 4 and 5) FIRES (5a fails for both). Independent kill: item 0 fails for both.

### 4.2 QC-a … QC-f

- **QC-a (non-circular model).** PASS for A and B: M_x is built from primes, D_p, and the archimedean phase (η(t), Q_FE);
  no zero list, no GHK zero factor, no RH-strength input enters the construction. What IS RH-strength is the target "QC-b
  uniformly in x with QC-c error below the Lehmer scale" (LY-1 gate :33, Bagchi) — a target, not an input; recorded.
- **QC-b (Lee–Yang / real-rooted, PROVED or CERTIFIED; v2 readings (i)–(iii)).** Reading (i), multivariate Lee–Yang in
  prime coordinates: on the design's own polytope P_{x,y} (all y-smooth n ≤ x) there is no KS pair for x ≥ 6, y ≥ 3 (Q4 Prop
  2(c) = Lemma 1(c)) — **refuted structurally for reading (i)**; any form with χ adjoined as a variable has F(0) = 0 (Lemma
  1(a)) — also reading (i) only (bb B1(a)). Reading (ii), real-rootedness on the whole line (⇔ no slice-torus zeros, ACV Cor.
  3.3): for the partial sums FAIL by Montgomery's theorem (§1.6, CITED-SECOND); for the y-smooth truncation FAIL by LY-1 Thm B
  (Bohr-edge slice zeros for N ≤ √(t/2π), PROVED there) and, per bb, QL2 (unrefereed); for the RS-type Hardy form in the AFE
  regime FAIL by the off-line zeros at Lehmer pairs (LY-1 gate :8–9, COMPUTED, lead-verified). Reading (iii), a window of the
  line: not declared by A or B. Mechanism A's M5 is a near-line strip statement, none of (i)–(iii) in full: **not met under
  any v2 reading; strip form only** (LY-1 Thm C, PROVED above Q_X(y_c), for truncations with prime content ≲ log t). Global
  D-stability of the KS-shaped variant P + ηw^βP^ι for L | Q_FE: CONJECTURED, for Q1 to screen.
- **QC-c (it is ζ; v2: on a window, below half the spacing, Gram-point control).** FAIL, as an ARGUMENT (bb B2; not "by
  theorem"): by Lemma 1(c) + GHK Thm 1 (§3.3), in the only range where any form of QC-b can hold the model is P_X and
  ζ/P_X = Z_X carries all near-t zero information; the model's zeros are Gonek phase points (CITED-SECOND), matching ζ's zeros
  in density only (C3). Nothing cited bounds the model-to-ζ distance from below; the quantitative risk form is bb's QL4
  (Selberg CLT, log y = o(log T) ⇒ |N − N_M| ≥ 1 on most of [T, 2T]); v2's Gram-point negative control and the QL4 test must
  be RUN (Q1), not assumed. Outside that range QC-b fails. The verdict does not rest on this cell: QC-0 and item 0 fail
  independently.
- **QC-d (the product step; v2: non-vacuous and in the same regime as QC-c).** The step: M2, "the archimedean-free lift is
  ∏_p P_p(w_p)", true iff a is multiplicative (v2's property, not complete multiplicativity, so G is defined). DH FAILS it,
  witness a_6 = 1 ≠ a_2a_3 = −κ² (W1), premises (M1) true; consequence witnessed by a polydisc zero of the two-product lift
  (W2, ρ = 0.912437…, |f| = 1.4e−31). EP5: a(2) = a(3) = 0, a(6) = 2 (v2's witness; dictionary :355 "no EP"). EPQ2: a(1) = 0,
  so A normalised by a(1) is undefined; counts only with the G control. TW: multiplicative by construction; M2 holds; A is
  undefined at M5 (no χ): "undefined at the FE step counts for the FE-less fakes" (v2). G: multiplicative, M2 holds, FAILS at
  M3 at p = 3 at the pole row / Ramanujan (W5): the right axiom. Non-vacuity: M5 uses M2 (the HB sup factorises only for a
  product), so the step is used. **Same-regime clause: FAIL.** M2 + M5 give their near-line statement only for prime content
  ≲ log t (Lemma 1, Thm C), and QC-c fails in that regime (above). v2 names exactly this: "LY-1's Thm C already meets the
  letter of a product step … QC-d must not be passed that way." **QC-d FAILS under v2** (it passed v1's letter). Not run:
  the hybrid control (ζ's archimedean coordinate with the fake's coefficients) — M2 depends on the coefficients only, so
  its outcome is as above, but the M5 strip for the hybrid was not computed; recorded as not run. FAIL for B (blind).
- **QC-e (pair test with DH's character; bb W4).** The control is L(s,χ) with χ the odd character mod 5, χ(2) = i (DH's
  character, DH = 2Re(cχ(n)), W1), sharing DH's Γ_R(s+1) and conductor 5. χ is completely multiplicative, so M2 holds and
  P_p = Σ(χ(p)w/√p)^k has roots on |w| = √p (M3, W2's loci); for DH M2 is false (W1). Named step with differing truth value:
  M2. PASS. The real even χ_5 is the second control, same outcome, and by LY-1's twist theorem (torus.md :88–93) every torus
  quantity for L(s,χ), L(s,χ̄), L(s,χ_5) equals ζ's: A is committed to the same output for every unimodular completely
  multiplicative twist with the same Γ factor, real χ_D included — hence item 6 is run explicitly for A (§4.1 item 6: outcome
  (α), a d = 1 step named).
- **QC-f (what is new beyond LY-1 and WALL-6).** Beyond LY-1 (ly1/A/map.md :224–251, ly1/B/torus.md :25, :88–93, :148, :248;
  ly1/gates/gate0.md :8–9, :33, :49–51) and WALL-6 (wall6/Q2/literature.md :164–206, :242–262, :647–649, :670–677;
  wall6/Q1/dictionary.md :296–332, :576–603; wall6/gates/gate0.md :23–33): (1) Lemma 1 — the KS pair shape for the Hardy form
  requires lcm(supp) | Q_FE, so the Lee–Yang shape and the AFE regime are disjoint by exp(N)/N² (LY-1 B :25 had the sign,
  not the divisibility or the regime comparison); (2) C3 — the KS density is the FE conductor, so the design's density
  coincidence is tautological and its polytope computation is off by π(y); (3) C4 — the toric ψ_p dilates the Kronecker
  parameter, fixes only t = 0 on the line, counts X(F_p) on the ambient space, and preserves the model hypersurface only if
  its zero ordinates are dilation-closed (W3 refutes for ζ), so a Λ-stable model is a Dirac comb; (4) the G-control cell for
  the product mechanism, failing at the right axiom with a witness (W5), and the DH witness inside the polydisc (W2) — a
  calibration result LY-1 had only on slice tori; (5) the ζ_K observation (W6) that one-variable stability of the box factor
  is a local-degree-1 (d = 1) feature, which routes A to KT53(a). Mechanism A's positive content is LY-1 Thm C; mechanism B
  has none. Nothing here is a lever on RH.
  **v2's QC-f runs (bb B6).** KT39 (real-support circularity): A takes no measure on ℝ as input — its inputs are coefficients,
  D_p and the archimedean phase; the OU/ACV converse is never invoked: PASS. KT40 (joint (P, Q) twist test): A's M3–M5 are
  torus-wide statements about the pair (P + ηw^βP^ι, P + η̄w^βP^ι) and are invariant under w_p ↦ e^{iθ_p}w_p applied jointly
  with η ↦ ηe^{−iθ·β}: A is ζ-blind, as §4.2 QC-e already says; the GM ζ₃ zero 0.762805 + 1020.288158i is outside A's regime
  (N = 3 at t ≈ 1020 has lcm 6 ∤ t/2π ≈ 162.4) and refutes A's reading (ii) there as LY-1 found. KT43 (restatement test):
  A's property P = "D-stability of the archimedean-free lift" is a property of the prime measure alone and is stable under
  Π_F ↦ Π_F(1 + O(e^{−δx})) with finitely many changes at small x only if the changed weights keep |a_p| ≤ 1 — TW_fix has
  weights 1 for p < 101.6 and Λ(1 − 2Re p^{k(ρ₀−1)}) beyond, local degree 3, so M3's d = 1 inference fails on TW_fix: P is NOT
  shared with TW_fix, and KT43(c) does not kill it; KT43(d): P is implied by rows 10 + 13 of dictionary §4.1 (one-signed atoms
  + Γ-FE) only together with "local degree 1", which G violates at p = 3 — A's escape names "single pole / Ramanujan"
  (M3, W5) as KT43's escape clause requires; but P delivers nothing about zeros of ζ, so KT43 has nothing to kill. LY-1 gate
  :49–51 answered directly: A's positivity (M2–M5) is translation-invariant on the Bohr torus; A has NO step that sees the
  line's position relative to the archimedean coordinate; A records itself ζ-blind. KT38: no quasicrystal theorem is applied
  to ζ (KS is applied to the model; OU Prop 1 is used only to force the scale filtration).

### 4.3 Calibration set (CORE :40–44), on paper, for mechanism A

| object | axiom it breaks | A defined? | failing step | right axiom? |
|---|---|---|---|---|
| DH | no Euler product | yes | M2 (a_6 ≠ a_2a_3, W1); polydisc witness W2 | yes |
| EP5 / EPQ2 | no Euler product | yes | M2 at the first non-multiplicative coefficient | yes |
| TW_raw / TW_fix | FE + continuation | yes (Λ-weights given, multiplicative by construction of ζ·ζ_{1−ρ₀}^{−1}·ζ_{1−ρ̄₀}^{−1}) | M3 at p = 23, 53 for TW_raw (negative Λ-weight: a_p = 1 − 2Re p^{ρ₀−1} < 0 does not break the root locus by itself; the local factor (1−p^{−s})^{−1}(1−p^{ρ₀−1−s})(1−p^{ρ̄₀−1−s}) has local degree 3 with |α| = p^{β₀−1} ≠ 1 — M3's d = 1 inference fails); for TW_fix the same at every p ≥ 103. M5 (the FE step) is UNDEFINED: TW has no χ. First failing step is M3 (local-degree / Ramanujan-type), not the FE: **wrong axiom** (as for E rev 3 §6, K7) | **no** |
| G | single pole + Ramanujan | yes | M3 at p = 3 (W5) | yes |
| N8 / ζ_A | real weights (no arithmetic support) | no: no Dirichlet coefficients to lift (support not in log ℕ) | M1 undefined | yes |
| BDR-deletion | support ⊊ ℙ | yes (a_n = 1 on the generated monoid) | none in M1–M4 (a product over the surviving primes is still a product); M5 undefined (no FE). Fails at M5 = FE/support: acceptable reading | yes (support) |
| PT2 | support ⊄ ℕ (irrational prime positions) | yes as a Beurling lift (variables w_g for generalised primes g) | M1–M4 run; M5 undefined (no FE) | yes |
| quadratic ζ_K | — | yes | M3 at split primes for small D (W6); no zero statement either way | consistent (vacuously) |

**NOT PASSED**: TW fails at the wrong axiom (M3 before the FE step), and the set is EMPTY by theorem for a mechanism that
names a d = 1 step (CORE :19–20). Mechanism B: undefined on nothing, fails on nothing, blind: NOT PASSED.

### 4.4 KT-QC1 v2 (PLAN Addendum 1): the lines v1 did not have

- **QC-0 (conclusion and reach).** FAIL for both mechanisms, for item 0's reason. A's theorem statement is about the model Z
  (zero-free in a near-line strip above Q_X(y_c); LY-1 Thm C, kernel-checked for the Euler model), with NOTHING proved about
  M_x → ζ in any topology, domain or rate, and no stated open target short of "the uniform-in-scale form", which is RH
  (Bagchi; LY-1 gate :33). B states no theorem. Neither needs or claims a locally uniform real-rooted limit, so the
  Laguerre–Pólya clause is not triggered; KT43 applies as in §4.2.
- **QC-a (v2: not fitted).** PASS for A and B as in §4.2, with the v2 additions: no parameter is selected by QC-c's
  measurement (none is measured); x(T) is fixed by Q4's Prop 1 rule n_top ≈ T/2π before any zero is looked at; the Γ-factor
  terms −T/2π and 7/8 are NOT derived from the archimedean data by either mechanism (Q4 Prop 1: a KS count has no T log T and
  no −T/2π term) — recorded as not derived, which is a failure of the design, not a fit.
- **QC-b reading declared.** A: strip form only, none of (i)–(iii) (§3.3, §4.2). B: none (no Lee–Yang step).
- **QC-d under v2.** FAIL (same-regime clause; §4.2).
- **QC-e under v2.** PASS with DH's χ (§4.2); item 6 run explicitly (§4.1): outcome (α).
- **Item 5b under QK10.** B's genus is not the one in a dimension count B actually performs; FAIL (§4.1).
- **Calibration, "kills no theorem" (QK7).** FAIL. Over F_q the prime torus is one variable u = q^{1/2−s}; A's M3 ("the
  one-variable factor is stable", i.e. Schur–Cohn on P_C(u)) IS Weil's RH for C: A asserts it, derives nothing, and fails the
  FF fake at that assertion (|u| = 0.6625), the conclusion rather than a step using the curve — matching item 1's FAIL. On a
  KS stable pair, where real-rootedness is a theorem: A is defined only on Dirichlet series normalised by a(1) = 1 whose
  coefficients are indexed by integers; KS's lasso polynomial P = 1 − z_1/3 + z_2²/3 − z_1z_2² with arbitrary b_1, b_2 > 1 is
  not an L-function, so M1 is UNDEFINED on it (a(1) = 1 exists, but the frequencies log b_j are not log of integers unless
  b_j are chosen so; even then the coefficients are not multiplicative — P is not a product (KS Thm 2(ii)) — so M2 is FALSE
  on the lasso while real-rootedness holds): **A fails its Lee–Yang step on a KS stable pair where the theorem holds.** That
  is QK7's second clause failed, and it says what §3.3 said: A's stability comes from the product, KS's from irreducible
  mixing (Q4 §4.4(4)).
- **Stop rule (QK9), v2.** Clause 1 (stage-0 screen): for the naive and smoothed families decided by theorem (Montgomery for
  partial sums; LY-1 Thm B / QL2 for smooth truncations), the screen a reproduction. Clause 2: no candidate passes QC-0, QC-a,
  QC-b and QC-c on paper — **it fires robustly through QC-0 alone**, because neither A nor B has a conclusion for ζ, whatever
  the status of the QC-c argument (B2) or the QC-b reading (B1).

## 5. First failing item, and the stop rule

- **First failing item of KT-QC1, in the plan's order: KT-FF1 item 0**, for both mechanisms; under v2 also QC-0, for the
  same reason. A concludes nothing about ζ; B derives nothing. (For A, QC-c's failure is an argument — Lemma 1 + GHK — and
  item 0 / QC-0 is independent of it.)
- **Stop rule (PLAN :72–75; v2 QK9 in §4.4).** "no candidate passes QC-a and QC-b on paper": QC-a passes; QC-b is PROVED only in a near-line
  strip for KS-admissible truncations (LY-1 Thm C) and FAILS by theorem or by lead-verified computation for every truncation
  in the regime where the model approximates ζ. Read strictly ("Lee–Yang, PROVED, at the scales tested"), no candidate passes
  QC-b in the regime QC-c needs; read loosely, A passes QC-a and a strip form of QC-b and then fails QC-c and item 0. Either
  way the round has no live candidate. **The stop rule fires.** Q1's stage-0 screen remains worth running once as the
  COMPUTED confirmation of Lemma 1(a)–(c) and of the Lehmer-pair failure, not as a search.
- **Verdict recommended to the gate: NO**, with Lemma 1, C3 and C4 as the written negative. Proposed kill-test (for the lead
  to number): *any Lee–Yang / Kurasov–Sarnak / Fourier-quasicrystal model of ζ at height t must state the lcm of its
  Dirichlet support and the conductor of its functional-equation monomial; if lcm ∤ Q_FE it is not a KS pair (Lemma 1(b)), if
  log lcm ≪ log(t/2π) it is GHK's P_X and its zeros are phase points, not ζ's (QC-c), and if its Frobenius is the Adams
  operation it must show its hypersurface is Λ-stable, which forces dilation-closed zeros (C4).*

## 6. Labels, what was read, what was not

- PROVED here: Lemma 1(a)–(c); the KS density line (§1.1); #Fix(ψ_p on toric X(ℂ)) = #X(F_p) for split toric X (§1.4);
  C4's dilation statement and the restriction of Λ-stable subtori to Dirac combs (the classification of ALL Λ-stable
  hypersurfaces is NOT proved here; only the examples); the root locus of geometric partial sums (M3); the FF fake's root
  modulus 0.6625.
- COMPUTED (out/q3_witnesses.py, md5 dc3eb393; output q3_witnesses.txt): W1 DH non-multiplicativity and DH = 2Re(cχ);
  W2 polydisc zero of DH's two-product lift (ρ = 0.912437172158604, |f| = 1.36e−31) and the one-variable root loci; W3 2γ₁
  against γ₃, γ₄ (mpmath zetazero); W4 lcm-vs-conductor numbers; W5 G's local factor at 3 (coefficients exact integers,
  roots inside the disc); W6 ζ_K split-prime factors.
- CITED-READ: KS 2004.05678 (pp. 1–13), OU 2009.12810 (all), ACV 2303.03201 §1 and Lemma 2.4, Borcea–Brändén 0809.3087
  Introduction, :170–200, §8 (:1149–1260), Thm 7.1 statement; Borger 0906.3146 :60–110, :380–660, :940–1180; GHK math/0511182
  pp. 2–4 (Thm 1, Thm 2, Conjecture 2; the PDF fetched from arXiv and converted locally); Gonek–Ledoan 0807.0019 :1–60;
  the team files listed at the top at the lines cited.
- CITED-SECOND: Montgomery 1983's existence half (via the Springer abstract as summarised by search, LY-1 A :229, LY-1 B
  COMPUTED σ_max); Gonek 2012 Thm 6.2 and Gonek–Montgomery 2013 (via LY-1 memory and A/map.md :316); Khovanskii 1978 and de
  Bruijn's Ψ(x, log x) (FROM MEMORY; Q2 owns); toric RR (Fulton §3.5, CITED-ABS); Combinatorial Nullstellensatz (CITED-ABS).
- Not done: the global D-stability of P + ηw^βP^ι for L | Q_FE (CONJECTURED; Q1); the classification of Λ-stable
  hypersurfaces beyond subtori (not needed for the verdict: C4's refutation uses only that ζ's zeros are not dilation-closed);
  Montgomery's paper itself (paywalled).
- Revision 2: pre-edit copy out/theory_pre_rev2.md (md5 2e423d39); Q4's density_product.md (0895bc45) read at §§2.1–2.2,
  4.1, 4.4 only; Q4's COMPUTED items were not re-run here.
- Revision 3: pre-edit copy out/theory_pre_rev3.md (md5 70665776); bb's REVIEW_Q3.md (bb6b3c1d) read to EOF; KT-QC1 v2
  (PLAN Addendum 1) read in full. Withdrawn in rev 3: "QC-c FAIL by theorem" (now an argument), C4's "error < 2" (now
  ε < 0.72, and no refutation at v2's threshold), C6's unscoped "unbounded" (now c < 1 only), "three measurements of the same
  boundary" (now: same direction, agree up to a power of log t), "Montgomery … a theorem" for the smooth truncation (now
  partial sums only), "a correction to B rev 4" (now an addition). q3_witnesses.txt regenerated from one run (32 lines, md5
  50581cab); the script is unchanged (dc3eb393). Not re-verified here: bb's QL2 and QL4 (bb's claims, unrefereed, cited as such).
- No Lean, no pushes, nothing edited outside qc1/Q3/. The harness note against writing report files was
  overridden by the lead's explicit deliverable instruction (PLAN :106–107); this file is that deliverable.

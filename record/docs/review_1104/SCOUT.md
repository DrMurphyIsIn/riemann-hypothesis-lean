# SCOUT (2026-11-04): literature 2023–2026 against the six requirements and the surviving escape

Scout agent, read-only (alphaXiv at source; the internal tree and [Arda checkout] grepped before every proposal). AI work, not
reviewed by bb. conjecture1_proved = False. Nothing here is progress on RH.

Labels: CITED-READ (read at source this session, location given), CITED-ABS (abstract/first page only), CITED-SECOND
(stated in a source read this session, attributed there), CITED-RECORD (read in the internal tree this session, file:§ given),
FROM MEMORY (not load-bearing), PROVED (elementary argument written here, unaudited).

## 0. What is being scored against

CITED-RECORD: CORE.md v2026-11-01.16.2 (the (Sign source over Z) line, :66–68); dq1/M1/memo.md §29 (escapes (1) and (2)),
§30 (toric closure of theta-type sections; verdict: escape (1) survives only for a NON-toric theta-type arithmetic surface with
section modules of growing rank and a height pairing FORCED at infinitely many places); §27 (the six requirements, scored as
"requirement 4 (global coupling)" there); nip1/SCOPE.md §0 (escape (2) in state form = window positivity, Theorem N1);
har1/PLAN.md (HAR-1 tracks H0–H2, Haran's ℤ ⊗_F ℤ); twoleg/A/landscape.md §4–§5 (the global candidate table) and
twoleg/W2/witt_surface.md §1–§2 (Witt graphs: ambient surface is ruled, embedding dimension k+1, "embeds in no regular
surface", PROVED there); dq1/Z5/memo.md §2.5, §4.2–§4.3 (arithmetic Hodge index: Spec O_K is the base, not a factor).

The six requirements, as the brief states them: (1) a construction, not a definition; (2) a sign independent of Weil; (3) the
Euler product used beyond the pole; (4) global coupling of all primes; (5) integrality, not only log p; (6) sensitivity to
phase, not only modulus.

## 1. Ranked candidates

### 1. Bost–Charles formal-analytic arithmetic surfaces (Bost 1512.08946 ch. 10; Bost–Charles 2206.14242) — NOT on record

**Object and claims (CITED-READ, 2206.14242).** A smooth formal-analytic arithmetic surface over Spec ℤ is Ṽ = (Spf ℤ[[X]],
(V, O), ι): the formal line over ℤ glued at infinity, along the section P = {X = 0} ≅ Spec ℤ, to a compact Riemann surface
with boundary V at a point O by ι: V̂_ℂ ≅ V̂_O (§0.2.1, p. vi). Sections of a Hermitian line bundle M̄ form a pro-Hermitian
vector bundle over Spec ℤ of INFINITE rank, with Bost's θ-invariant h⁰_θ (0.3.12, p. xiv). Main estimate (Thm 0.3.1 = Thm
8.2.2, pp. xiv, 127): if Ṽ is pseudoconcave, i.e. d̂eg N̄_P Ṽ > 0 (0.3.10), then h⁰_θ(Ṽ, μ; M̄^{⊗D}) = O(D²) and

  limsup_D D^{−2} h⁰_θ(M̄^{⊗D}) ≤ ½ (M̄ · (P, g_{V,O}))² / d̂eg N̄_P Ṽ   (0.3.15 = 8.2.3).

This is a Hodge-index-shaped inequality ((M·P)² ≥ M²·P² in the classical reading, with P² = d̂eg N̄_P by (0.3.9)), with an n²
term coming from RANK GROWTH of the section modules: the two things M1 §30 said no construction supplies. The sign is
NOT Weil's: it is Andreotti pseudoconcavity, d̂eg N̄_P = −log|ψ′(0)| for the disc model Ṽ(D̄(0;1), ψ) (p. xiii), a capacity.
Intersection theory (§6.2, pp. 89–91): compact Arakelov divisors Z¹_c(Ṽ) = ℤ·(P, g_{Ṽ_ℂ}) ⊕ C^{b∆}(V_ℂ)_{ℝ,Dir}
(Prop 6.2.1), and the pairing is

  (n₁P + φ₁)·(n₂P + φ₂) = n₁n₂ d̂eg N̄_P Ṽ − π^{−1}⟨φ₁, φ₂⟩_Dir   (Cor 6.2.3, (6.2.11)).

So the pairing has exactly one positive square (under pseudoconcavity) and is negative definite on the orthogonal complement:
signature (1, ∞), a DERIVED Hodge index with "unbounded genus" (ff1 gate0 piece (iii), CITED-RECORD CORE :67). The
authors state the extension to regular formal-analytic surfaces whose scheme of definition is a proper 1-dimensional scheme
over Spec ℤ with several components (§0.2.3, p. viii–ix: "we defer them to some future work"). No ζ, L-function, Euler
product, Frobenius or Witt vector appears anywhere in the memoir (CITED-READ: TOC and §0; the arithmetic applications are
holonomicity à la Calegari–Dimitrov–Tang and Lefschetz–Nori, abstract p. ii).

**Against the six requirements.** (1) MET: a construction. (2) MET: pseudoconcavity, no Weil input. (5) MET in the formal
direction: sections are ℤ[[X]]-modules, integrality is built in. (3) FAILED: no Euler product, no Frobenius. (4) FAILED, and
located: by Prop 6.2.1 the only compact class with finite-place content is P itself; the whole negative cone is the archimedean
Dirichlet energy on V, independent of every prime. This is M1 §30(b) ("archimedean-only, ζ-blind") in a non-toric setting.
(6) n/a (no Gram with prime entries).

**Record status.** Bost's FINITE-rank θ-theory is on record (ff1/B/ingredients.md: "Bost's filter", h⁰_θ > 0 in negative
degree; scale1/J C2 "Bost theta gives genus 0", CITED-RECORD via grep). The infinite-rank theory, the formal-analytic
surfaces and (0.3.15)/(6.2.11) are NOT on record. The Witt-graph scheme of definition that would be the natural multi-
component extension is ALREADY CLOSED: twoleg/W2 §2.2 PROVED that Spec W_S(ℤ) with a chain {1, p, p²} embeds in no regular
2-dimensional scheme (embedding dimension k+1), so the §0.2.3 class cannot host Borger's graphs; the cyclotomic configuration
it can host lives on A¹_ℤ, which W2 §5–§6 closed (ruled, NS rank 2, archimedean fibre on the torsion circle, not the radial
ℝ*₊).

**Decidable first test (half a day, no code beyond mpmath; fails on DH at the predicted step).**
- T1a (closure, PROVED-shape from the cited formulas): suppose g ↦ D_g = n(g)P + φ_g ∈ Z¹_c(Ṽ) is ℝ-linear with
  −⟨D_g, D_g⟩ = R(g) = W_∞(g) − Σ_p W_p(g) (Z5's M1 identity). Then Σ_p W_p(g) = W_∞(g) + n(g)² d̂eg N̄_P − π^{−1}⟨φ_g, φ_g⟩_Dir.
  The right side depends on the primes only through the single scalar n(g)² d̂eg N̄_P; the left side has, for every prime q,
  point masses at log q that vary independently with g (take g supported near log q). So no such map exists: requirement 4
  fails at Prop 6.2.1. Calibration: the argument never uses an L-function, so it is "undefined" for DH and for ζ alike in Z5
  Amendment F6's sense (CITED-RECORD Z5 §4.3 table, row (A)); the only L-dependent datum, the gluing ψ, is FREE, i.e. posited
  (§30(c)). Expected verdict: escape (1)'s "no such construction is known" becomes "the one published construction with rank
  growth and a derived sign (Bost–Charles) is ζ-blind on its negative cone".
- T1b (constructive, only if T1a is wanted sharper): list the horizontal configurations C₁ ∪ … ∪ C_r on a regular arithmetic
  surface over Spec ℤ that can serve as scheme of definition in §0.2.3 and whose pairwise lengths at p are forced (resultants);
  W2 §2.2 shows these are exactly the cyclotomic-type ones, with C_a·C_b = φ(min)·log p and Δ-row Λ(n) (CITED-RECORD W2 §1.1,
  §2.2), already failing the harness on ζ at every window (W2 §4, λ_min ∈ [−1.8, −0.22]). Prediction: nothing new; record it as
  the reason the §0.2.3 extension does not help.

**Why rank 1 anyway.** It is the only published object meeting (1)+(2)+(5) with an infinite-rank h⁰_θ and a derived
signature-(1, ∞) pairing over Spec ℤ, so it is the right thing to name in the gate that closes escape (1), and the closure is
cheap. It is not a sign source for ζ.

### 2. He, "Numerical cohomology for arithmetic surfaces", 2512.01811 (Dec 2025) — NOT on record

**Object and claims (CITED-READ).** For f: 𝒳 → Spec O (O = ring of integers of a number field) and a Hermitian line bundle
L̄, theta-type h⁰_𝒳(L̄) := h⁰_O(f_*L̄), h²_𝒳(L̄) := h⁰_𝒳(ω̄_𝒳 ⊗ L̄^∨), and an h¹_𝒳 defined from the Leray spectral sequence and
relative Serre duality (Def 2.5, p. 7), with χ_𝒳 = h⁰ − h¹ + h². Theorem 1.1 (= 2.8, pp. 2, 9), an "absolute" arithmetic
Riemann–Roch: χ_𝒳(L̄) + ½ log det Δ_{L_∞} = ½ (L̄, L̄ ⊗ ω̄_𝒳^∨) + χ_𝒳(O_𝒳) + ½ log det Δ_{O_{𝒳∞}}, deduced from Faltings/Deligne/
Gillet–Soulé. Noether formula Prop 3.1 (p. 9); Theorem 1.3: (ω_{𝒳/O}, ω_{𝒳/O}) ≤ −12[F:Q] Σ_{i≤2g−2} log λ_i + C via
Minkowski's second theorem and Wilms's δ-bound. No ζ, no Hodge index, no square (CITED-READ, §1–§3).

**Against the requirements.** (1) MET (a surface-level RR with theta h^i and a Serre duality h¹(L) = h⁰(ω ⊗ L^∨), Rem 2.6).
(2) NOT SUPPLIED: the paper imports no Hodge index and derives none. (3)–(6): n/a, Spec O is the base (Z5 §2.5/§4.2, CITED-
RECORD: "Spec ℤ is the base, not a factor"). This is Z5's M3 TEMPLATE made concrete: Z5 §4.2 says "a surface version (H⁰, H¹,
H² of a divisor on the square, Serre duality with a canonical class …) does not exist" — for the square that stands; for
𝒳/O_K He supplies exactly those pieces.

**Decidable first test (one or two days of theory, no code).** Run the Mattuck–Tate/Grothendieck proof of the Hodge index
theorem (RR + Serre duality + "D effective ⇒ D·H > 0") on He's χ_𝒳, h², with Bost's Riemann inequality h⁰_θ ≥ d̂eg (1512.08946
(2.3.2), CITED-READ) in place of the geometric vanishing lemma, WITHOUT Néron–Tate heights or Zariski's lemma on fibres. Either
(i) Hodge index for 𝒳/O_K follows: then the mechanism "theta-RR ⇒ Hodge index" transfers to any object with an RR of He's
shape, and M3 for the square reduces to building its RR; or (ii) it fails at a named step. Prediction (ff1/B/ingredients.md
already flags it, CITED-RECORD): it fails at effectivity, because h⁰_θ > 0 for EVERY bundle of positive rank (Bost Prop
2.3.1, CITED-READ), so "h⁰ = 0 for negative classes" has no theta analogue; the sign in Faltings–Hriljac genuinely comes from
heights and fibres. DH calibration: undefined (no scheme), Amendment F6 sense; the test is about the mechanism, not about ζ.

### 3. Lorscheid, "Blueprints — towards absolute arithmetic?", 1204.3129 — record status upgraded

**Object and claims (CITED-READ).** S̄pec ℤ as a locally blueprinted space over F_{1²} = {0, ±1}⟨1 + (−1) ≡ 0⟩ (§4, pp. 6–7):
stalks O_{X,p} = (A_p, ⟨1 + (−1) ≡ 0⟩), with the archimedean stalk a DVR-like blueprint (prime ideals (0) and m_∞). Theorem
3.1 (p. 6): fibre products in LocBlprSp exist, X ×_{F_{1²}} Y = {(x, y) : κ(x), κ(y) map to a common field}. Proposition 4.1
(p. 7): "The 'arithmetic surface' X ×_{F_{1²}} X is a topological space of dimension 2", with points over every pair (p, q)
because each κ(p) embeds in fields of every characteristic. §5: line bundles ↔ Arakelov divisors, Pic X ↪ Cl X, and
ζ*(s) = ∫_{Cl X} N(D)^{−s} dμ_eff (van der Geer–Schoof, a Tate integral). §6: a speculative étale cohomology; Gal(F_{1^∞}/F_{1²})
≅ Ẑ^× "might play the role of the absolute Frobenius". Intro p. 2: in all earlier F₁ theories "the self-product Spec ℤ ×_{F₁}
Spec ℤ is either isomorphic to Spec ℤ itself or infinite-dimensional over ℤ". No intersection theory, no pairing, no sign.

**Against the requirements.** (1) MET as an object (2-dimensional, points over (p, q)). (2)–(6) NOT MET: ζ enters only as the
Tate integral (a definition), there is no divisor pairing on the square. **Record:** twoleg/A/landscape.md §4.3 recorded
Lorscheid as "no computation of ℤ ⊗_{F₁} ℤ as a surface (UNVERIFIED negative)"; this is now CITED-READ positive for the
dimension (Prop 4.1), negative for everything else. It is the cheap sibling of HAR-1 (Haran's ℤ ⊗_F ℤ, har1/PLAN.md T1–T3).

**Decidable first test (the HAR-1 T1/T2 analogue; a few hours, exact arithmetic).** Compute the local blueprint of X ×_{F_{1²}} X
at (p, q), p ≠ q, and at (p, p); decide whether the diagonal Δ and the dilation graphs Γ_λ (λ ∈ ℚ^×_+ acting on the second
factor's monoid) are locally principal, and whether O(Δ)|_Δ is defined. DH calibration: the construction's only arithmetic
input is the MONOID structure of ℚ^× (multiplicativity); a DH coefficient sequence is not multiplicative, so no blueprint
model exists for it: the failing step is "no monoid", i.e. the Euler-product axiom, as the closure rule requires. Prediction
(by analogy with HAR-1 bb K1/K2 and landscape §4.3): no Cartier graph classes; verdict NO.

### 4. Hedenmalm, "Spectral interpretation of Riemann zeta zeros", 2606.17494 (Jun 2026) — NOT on record; a NIP-1 type (B)

**Claims (CITED-READ).** Θ₀₀(it²) = t^{1/2} E h₀₀(t) with E f(t) = Σ_n f(nt) (2.1.2); Ξ(x) = ∫ Θ₀₀(it²) t^{ix} dt/t (2.2.1);
Theorem 3.3.1 (p. 5): the boundary value problem L_{φ₀₀} D^× u + α L_{φ₀₀} u = 0, u(0⁺) = u(+∞) = 0, with φ₀₀ = −log Θ₀₀(it²),
has a non-zero solution iff Ξ(α) = 0, namely u_α(t) = t^{−iα} ∫₀^t y^{iα} Θ₀₀(iy²) dy/y. Self-adjointness is NOT proved: Def
4.2.1 posits a pair of sesquilinear forms; Cor 4.2.3: IF ⟨·,·⟩₂ comes from a Hilbert space and the pair is self-adjoint THEN all
roots of Ξ are real. Remark (2.1.4): E = Π_p E_⟨p⟩, an "Euler product" for the dilation-sum operator, stated and not used.

**Against the requirements.** (1) half: the eigenvalue problem is a construction, the inner product is posited. (2) FAILED:
the sign (a Hilbert inner product on H_finite) is the hypothesis, and by NIP-1 Theorem N1's shape it is equivalent to RH.
(3)–(6) FAILED: u_α(+∞) = Ξ(α) is the ONLY place ζ enters, through its completed FE. **Decidable test (an afternoon):** replace
Θ₀₀ by the theta-type Mellin kernel of DH (DH has Γ_ℝ(s+1), conductor 5, CITED-RECORD Z5 §4.3); Theorem 3.3.1 goes through
verbatim with Ξ_DH, so the "eigenvalue" statement is FE-uniform, and Cor 4.2.3's hypothesis must fail for DH exactly because
DH has off-line zeros: the construction fails at the posited inner product, not at an axiom DH breaks. Closed by NIP-1 (nip1/
SCOPE.md §0, class (B)/(C)); worth one line in the NIP-1 candidate table.

### 5. Bagarello–Kużel, "On the Berry–Keating operator", 2606.24405 (Jun 2026) — NOT on record; the defect list, CITED-READ

Prop 1 (p. 4): H_BK = ½(x̂p̂ + p̂x̂) on L²(ℝ) has Lebesgue spectrum of multiplicity 2 (via the modified Mellin transforms M_±);
restricted to L²(ℝ_+) it is unitarily equivalent to the momentum operator (p. 5). Theorem 3 (p. 7): every proper extension of
the defect-(2,2) restriction S has spectrum ℂ, a closed half-plane ∪ ℝ, or ℝ, and self-adjoint extensions are unitarily
equivalent to H_BK itself — so no discrete spectrum arises by extension theory in L². p. 6 cites Endres–Steiner's no-go
Theorem 15.6: self-adjoint realisations on compact quantum graphs have discrete spectrum but cannot reproduce the zeros
(CITED-SECOND). Bender–Brody–Müller 2017 and Bellissard's comment are listed ([9], [10]) as the metric-operator route
(CITED-SECOND, not read). No prime, no Euler product anywhere: fails (3)–(6) by construction; the "primes" would have to enter
as a perturbation, which is Connes's absorption picture (CITED-RECORD hodge1/A, gate 9). Nothing to test; cite as the
current defect record for the brief's Hilbert–Pólya item. Sierra–Rodríguez-Laguna type spectra: 2609.23353 (Sep 2026,
CITED-ABS only) compares a self-adjoint extension's discrete spectrum with the zeros eigenvalue by eigenvalue; numerical
only, same defect class.

### 6. Hajli, "Arithmetic theta invariants and arithmetic equilibrium measures", 2608.25450 (Aug 2026) — NOT on record

CITED-READ: arithmetic distortion function Θ(μ, kφ) on an arithmetic variety 𝒳/ℤ (§5), μ̂^sup_eq = limsup k^{−n} Θ μ; Thm 1.1
(weakly nef + ample ⇒ μ̂_eq = equilibrium measure μ_φ); Thm 7.2 (bigness ⇔ uniform lower bound on μ̂^inf_eq); Thm 5.7 / [21]:
the arithmetic volume is recovered from h⁰_θ asymptotics; toric case fully explicit (Thm 6.7: the measure concentrates on
U = {Legendre–Fenchel transform ≥ 0}). Base Spec ℤ, toric skeleton: this is M1 §30's setting restated in measure language
(§30(a): canonical p-adic metrics carry zero prime content; Thm 6.7's U is the roof-function support). Nothing beyond §30;
listed because the brief asked for theta-type h⁰ over Spec ℤ, and this is the 2026 state of that art. No test.

## 2. Checked and set aside (already on record, or no requirement met)

- **Liu 2610.12234 v2 (Oct 2026), CITED-READ pp. 1–3, 35, 54, 73, 77.** B_new = 0.874957019… via b, ℓ, κ variation of the
  OpenAI 7/8 argument; Lean 4 formalisation [Liu26] (propext, Classical.choice, Quot.sound). NEW relative to the record's
  pointer (synthesis/SYNTHESIS.md :42, Λ ≤ 0.2811857): **Theorem 34.4 proves B_new is OPTIMAL within the full exponent-
  comparison system**, so no further half-plane gain comes from parameter tuning; a new analytic input is needed. No newer
  half-plane than 0.874957 found in two searches; Xu–Sang not found by name (no search hit; not read).
- **Hakimoglu-Brown 2610.12803 (Λ ≤ 0.13963 under 7/8)**: on record (pub_lambda_chi/V210_REPORT.md, dq1/R3). CITED-READ
  p. 2: the 7/8 hypothesis enters ONLY as M(0) ≤ 9/16; Remark 5 gives the general σ-formula; Gomila's unconditional
  0.1787854 and Gordon's bound are on record (dq1/R3, wall7/W).
- **Lamzouri 2610.26841**: on record (dq1/P1). CITED-READ Thm 1.5: ≥ 31% of the zeros of b₁e^{iθ₁}L(s,χ₁) + b₂e^{iθ₂}L(s,χ₂)
  (same conductor and parity, a DH-class object) are on the line, unconditionally, via ≥ 0.6552 c-isolated zeros of each
  L(s,χ_j) and an unconditional Bombieri–Hejhal step. Calibration fact: on-line-proportion mechanisms are FE-uniform and do
  not use the Euler product beyond the mollifier (requirement 3 fails by design).
- **Wei 2610.10652** (integer-mass FQ measures = sections of effective Lee–Yang cycles): on record, CITED-READ in dq1/R2 §.
- **Gonçalves–Kerr–Klurman–Vedana 2610.26705 (Oct 2026), NOT on record, CITED-READ §1–§2, §6.** Thm 1: for a real-rooted
  trigonometric polynomial P, at most 2/3 of its zeros in [T, 2T] are ordinates of zeta zeros; Thm 2: a resonance lower bound
  exp((1+o(1))√(log T/(6 log log T))) along the zeros of P. Method: Kurasov–Sarnak summation formula (Thm 4) in place of Poisson,
  plus BCHB's mollified second moment; the "bad set" is where crystalline frequencies ℓ·a lie within T^{−1+ε} of (1/2π) log(mk/nh)
  — a Diophantine coupling of the quasicrystal spectrum to logarithms of rationals, the same species of information as Zhu's
  comb-alignment threshold (2608.24827 §14, on record in dq1/X1). Modulus-based; negative for "zeros as a Lee–Yang section"
  (QC-1 NO stands); no sign. Not a candidate.
- **Dong–Wang–Wang–Zhang 2608.31060**: on record (dq1/P4, "read and not used", σ ≈ 1). CITED-READ Thm 1.1: a large zeta sum
  |S(x,t)| = x/N forces ≥ L/360 zeros in a disc of radius L log T/(log x)² about 1 + iφ, |φ − t| ≪ N (Granville–Soundararajan
  zero-forcing, pretentious distance to p^{iφ}). It is phase-sensitive (through D(n^{it}, n^{iφ}; x)) but runs in the
  zero-EXISTENCE direction near Re s = 1; nothing for the window.
- **de Faveri–Pandey 2610.01035 (sixth moment ≪ T^{5/4 − 1/60 + ε})**: on record (dq1/P4, X4). CITED-READ: large values of
  exponential sums with square-root phases via Atkinson's formula; ℓ^∞ coefficients, energy E₄ bound as in Guth–Maynard §11.
  Modulus-only; the (Phase) obstruction (CORE :69–70) applies unchanged.
- **Zhu 2608.24827**: on record (dq1/X1, P2; hodge1/A). Certified full-class positivity to support 1.6 (L = 0.8); the
  programme's own record is further (dq1/Y1: full class to L = 1.495, CITED-RECORD memory index). Zhu's Landau–Widom law and
  "arithmetic of {log p}" wall (§14, §16) restate (Precision).
- **Connes–Consani 2609.00299 (Aug 31 2026), 2606.06604**: on record (twoleg/A/landscape.md §3.2). Nothing newer found.
  Deninger after 1807.06400 v4 (2024): nothing found. Kucharczyk–Scholze: nothing after 1609.04717. Scholze/Clausen–Scholze:
  no "Weil cohomology for Spec ℤ" claim found; Habiro cohomology items (Wagner 2510.04782, 2510.06057 on record; 2505.19885
  "explicit classes in Habiro cohomology", CITED-ABS, one-leg, not on record) are closed by TWOLEG W2 §1.2 (Habiro = completion
  of A¹_ℤ along μ_∞, ruled).
- **Yuan–Zhang quasi-projective adelic line bundles** (2105.13587 book 2024; 2606.27116 expository Jun 2026; Burgos–Kramer
  2409.00611; 2507.10410): CITED-ABS. Base is a finitely generated field / quasi-projective arithmetic variety; Z5 §2.5's
  objection (base, not factor) is unchanged. Not on record by ID; no test.
- **dBN for Dirichlet L with real characters, 2610.27343**: on record (wed1/STATUS). Hecke correspondences, de Branges, BC KMS
  states, sphere spectrum, Borger/Witt/Habiro, toric BPS heights: all CLOSED on record (M1 §27–§30, TWOLEG, ABS-1), nothing
  newer found that reopens them.

## 3. Negative searches (search-level, UNVERIFIED as negatives)

Two alphaXiv searches each: (a) Bost theta / adelic Hodge index; (b) CC–Deninger–Habiro–Spec ℤ square; (c) Guth–Maynard
successors, dBN, quasicrystals; (d) QRH Lean, Hilbert–Pólya; (e) F₁ (blueprints, Durov, Haran, Kucharczyk–Scholze); (f) Weil-
style / Bombieri–Stepanov strategies 2024–26. No paper constructs a product Spec ℤ ×_{F₁} Spec ℤ with a divisor pairing; no
paper claims a sign source for Weil positivity from a geometric construction; the (f) search returns only window-positivity
numerics (Zhu, Groskin 2607.02828 on record, "Three Gates" and "Chebyshev trace" on record in hodge1/A) and AI-lab preprints.

## 4. Bottom line

- Every 2023–2026 item found either sits on the record already, or fails requirement 3 (Euler product beyond the pole) and
  requirement 4 (global coupling) at a step that can be named from the source.
- The one genuinely new object for escape (1), Bost–Charles's formal-analytic arithmetic surfaces, supplies rank growth and a
  derived signature-(1, ∞) pairing over Spec ℤ but is ζ-blind on its negative cone (Cor 6.2.3) and cannot host the Witt graphs
  (W2 §2.2); test T1a closes escape (1) with a named published construction instead of "none is known".
- He's theta-RR for arithmetic surfaces gives a cheap theory test of the M3 mechanism (predicted to fail at effectivity).
- Lorscheid's blueprinted square is 2-dimensional (Prop 4.1) and is the cheap sibling of HAR-1's T1–T2.
- Liu's optimality theorem (34.4) says the OpenAI half-plane method is exhausted at 0.874957.
- conjecture1_proved = False. Not progress on RH.

## 5. Telperion applicability (added 2026-11-04 on the user's instruction)

Vocabulary as in ehc1/telperion/TELPERION_MAP.md §0 (CITED-RECORD): COVERED / PARTLY / NEW / NOT AN EMITTER TARGET.
Emitter kinds CITED-READ from [local path] "Certificate shapes" and docs/NEW_EMITTERS_SUMMARY.md
(:55–61, :159–175), docs/SECOND_PASS_EMITTER_CATALOG.md :121–152 (`weil_form_enclosure`); the emitter files exist under
src/telperion/emitters/ (emit_padic.py, emit_finite_decide.py, emit_interval_gram_inertia.py, emit_enclosure_tree.py,
emit_rational_identity.py, emit_rational_sos.py, emit_sturm_positive.py, emit_rect_argument_principle.py, emit_disjoint_discs.py,
emit_lee_yang.py, emit_window_form_floor.py, emit_psd_form.py; listing checked this session). Prior record uses: Z1 §6–§7
(`interval_gram_inertia` boxes emitted at n = 16, 32, CITED-RECORD dq1/Z1/memo.md :41, :417–432); P4 (exact exponent claims
asserted, six Telperion `prove` runs, CITED-RECORD dq1/P4/memo.md :40–43).

| # | Test | Verdict | Emitter kinds that apply | What is missing |
|---|---|---|---|---|
| 1 | T1a: no linear g ↦ D_g ∈ Z¹_c(Ṽ) with −⟨D_g, D_g⟩ = R(g) | NOT AN EMITTER TARGET for the decisive step | `interval_gram_inertia` certifies the (1, n−1) signature of −R on a window (already EMITTED, Z1 §6); `psd_form` the definite part | The decisive step is prime-dependence of the negative cone across ALL windows, a statement about an infinite family. Caution: by Z5 Prop D the window signature of −R is (1, n−1), which MATCHES Bost–Charles's (1, ∞) (Cor 6.2.3); a finite Gram certificate is a Sylvester tautology and decides nothing (a "green build ≠ proved" case for `audit`). |
| 1 | T1a auxiliaries: finite-place content of P^*O(X−n), d̂eg N̄_P = −log\|ψ′(0)\|, the (0.3.15) right side | COVERED | `padic` (v_p(n) = k), `finite_decide` (tables over n ≤ N), `enclosure_tree` (log, rationals) | Nothing; these prove facts about the construction, not about ζ. |
| 1 | T1b: W2 §2.2's obstruction (embedding dimension k+1 of W_S(ℤ) at p on {1, p, …, p^k}; Witt lengths not additive) | PARTLY → NEW (small) | `finite_decide` for the length tables ℓ(I_n/I_n²) = Σ log N(m,n) (W2 §2.2, COMPUTED there); `padic` for N(m,n) = p^{1+min v_p} | A mod-p rank certificate, "dim m/m² = k+1": exhibit PAQ = D over ZMod p (the `interval_gram_inertia` congruence trick with ZMod p pivots). Not in the catalogue; a one-face addition. Would turn W2's PROVED+COMPUTED into kernel-checked. |
| 2 | Mattuck–Tate on He's theta-RR without heights | NOT AN EMITTER TARGET (derivation) | Instances of the predicted failing step are COVERED: Bost (2.3.2) h⁰_θ ≥ d̂eg and He Prop 2.1(ii) h⁰_θ(L̄) ≤ 3^{[K:ℚ]}(1−1/2π)e^{−π e^{−2 d̂eg/[F:ℚ]}} at rational d̂eg via `enclosure_tree` (exp, log atoms) and `exp_threshold` / `eventual_threshold` for "deg ≤ −c ⇒ h⁰_θ < ε" | A theta-sum tail face (rank-1 lattice: geometric tail; `poly_geom_closure` / `monotone_tail` nearly do it) is NEW but tiny. The structural question (does RR + duality + θ-effectivity give Hodge index) is not certificate-shaped. |
| 3 | Lorscheid: local blueprints of X ×_{F_{1²}} X at (p, q), (p, p); Cartier-ness of Δ, Γ_λ | PARTLY | `finite_decide` / `range_completeness_decide` over truncated-monoid ideal lattices once the track reduces "locally principal at level N" to a decidable predicate on an explicit finite table (the HAR-1 H1 style, har1/PLAN.md T1–T2) | No blueprint / monoid-ideal shape exists; the reduction to a finite table is the track's job, then COVERED. The DH calibration ("no monoid") is definition-level, not an emitter target. |
| 4 | Hedenmalm on DH: Thm 3.3.1 goes through for Ξ_DH; Cor 4.2.3's hypothesis fails | PARTLY | The calibration leaf "DH has an off-line zero in an explicit box" is COVERED: `rect_argument_principle`, `winding_box_zero`, `disjoint_discs` (the record's DH zero inventory, ARB-certified per memory index; kernel status per that record) | The operator statement (self-adjointness of a pair w.r.t. a posited form) is not certificate-shaped; DH's theta kernel is not in Mathlib (NEW if ever wanted; not worth it). |
| 5 | Berry–Keating defects | NOT AN EMITTER TARGET | — | Spectral theory of unbounded operators; nothing finite to certify. |
| 6 | Hajli toric distortion limits | NOT AN EMITTER TARGET (k → ∞ limit) | finite-k instances of Θ(μ, kφ)(x) on ℙ¹_ℤ with FS metric: `enclosure_tree` + the theta-tail face above | Proves nothing about ζ (§30(a)); do not run. |

Set-aside items with Telperion content:
- **Liu 2610.12234 Thm 34.4 / Part IV certificates** (CITED-READ p. 73): the exact rational system C_cp (A_j > 1/4, d_j > 10⁻⁷,
  33 rational checkpoints) and the identity 4A(y)Q = (2A(y)δ + B_q(y))² + Σ d_j y^j on [0, 5/6] × [0, 1/2] are `rational_sos` +
  `finite_decide` instances exactly; the cubic root bracket ξ_new ∈ (0.38858, 0.38859) and its uniqueness are `sturm_positive` +
  `finite_decide` (sign change at rational endpoints); irreducibility mod 7 is `finite_decide`. COVERED. Liu ships his own Lean
  (replayed by the record, synthesis/SYNTHESIS.md :42); Telperion's role would be the independent second opinion (Comparator
  stance, README "Independent verification").
- **Zhu 2608.24827 Thm 1.2** (support 1.6, 200 even Legendre modes, verified Cholesky residual): the PSD block is `psd_form` /
  `interval_gram_inertia` with entries from `weil_form_enclosure`-type enclosures; the one-stroke reduction (Thm 1.1, the
  frequency split with β* and the envelope Lemma 3.2) is a named-hypothesis seam, PARTLY. The record is already past it
  (KWin2 2L ≤ 1 kernel-checked; Y1 full class to L = 1.495): no reason to replay.
- **de Faveri–Pandey exponents** (Thm 9.1 E_k(σ), ranges σ_±(k)): `rational_identity` + `finite_decide`, COVERED, as P4 did for
  Guth–Maynard; the analytic core is NOT AN EMITTER TARGET.
- **GKKV Theorem 4** (Kurasov–Sarnak coefficients c_a = −(a·ℓ)[z^a] log(L(z)/L(0)) for an explicit Lee–Yang L): `lee_yang` +
  `rational_identity`, COVERED for instances; the ≤ 2/3 theorem (BCHB mollified moment) is NOT AN EMITTER TARGET.

Net: no candidate's DECISIVE step is certificate-shaped; what Telperion can kernel-check are the finite leaves (p-adic lengths,
signatures, enclosures, exponent tables, DH zero boxes) plus one small NEW face (mod-p rank) that would promote W2's
embedding-dimension obstruction from COMPUTED to kernel-checked. The one trap to avoid is certifying matching (1, n−1)
signatures as if they decided T1a.

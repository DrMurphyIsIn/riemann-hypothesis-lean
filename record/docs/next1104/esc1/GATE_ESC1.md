# GATE_ESC1 — closing M1 §30's escape (1) against named published constructions (next1104, ranked step 2, theory half)

2026-11-04. Track esc1. AI work, not reviewed by bb. conjecture1_proved = False. Nothing here is progress on RH.
Governing documents: CORE.md (closure rule :40–44; (Sign source over ℤ) :66–68), KT_INDEX v.12.2, RULES.md e5d14598.
PREREG.md 6aad2c6d (unchanged), PREREG_AMEND.md e2bd26e6 (a count convention, §4.4).

Labels: PROVED (argument written here, unaudited); CITED-READ (read at source this session, location given); CITED-RECORD
(file:§ in the internal tree); COMPUTED (exact integer enumeration, script + output + md5); OBSERVATION (not load-bearing);
FROM MEMORY (never load-bearing); OPEN.

The escape being closed (CITED-RECORD M1 §30 verdict, SCOUT §0): "escape (1) survives only for a NON-toric theta-type
ARITHMETIC SURFACE, a genuine Spec ℤ ×_{F₁} Spec ℤ whose section modules grow in rank with n, and whose height pairing is
FORCED by the construction at INFINITELY many places (not chosen, not finitely supported). No such construction is known."
What a construction must supply, in Z5's variables (CITED-RECORD Z5 §4.1 Theorem M): (M1) a lattice N(S) with a pairing
⟨·,·⟩, a hyperbolic plane H, and an ℝ-linear g ↦ D_g from real test functions with −⟨D_g, D_g⟩ = R(g) := W_∞(g) − Σ_p W_p(g);
(M3) the Hodge index theorem on N(S) proved from the geometry of S. Then ν₋(R) = 1, hence RH by Corollary HI′ (T3).

## 0. Verdicts in one screen

| Construction | What it supplies | Verdict | Named step where it fails |
|---|---|---|---|
| Bost–Charles 2206.14242, smooth f.-a. surface Ṽ over Spec ℤ (§0.2.1) | rank growth (h⁰_θ = O(D²)), a derived Hodge-index inequality (8.2.3), a pairing of signature (1, ∞) on Z¹_c(Ṽ) | **NO** (closed) | **Prop 6.2.1 + Cor 6.2.3 + d̂eg over ℤ**: the pairing is a function of (V, O, \|ψ′(0)\|) only; no prime of ℤ enters (Thm A1, PROVED). An ℝ-linear isometric g ↦ D_g exists **iff ν₋(R) ≤ 1 iff RH** (Thm A2, PROVED): posited, KT1 collapse. SCOUT's T1a ("no such map, PROVED") is withdrawn as a claim (§1.3). |
| Bost–Charles §0.2.3 class (regular noetherian scheme of definition, r components; "deferred to future work" at source) | would add a finite Gram G of horizontal components with genuine finite-place content | **NO** (closed under its own definition) | **noetherianity**: finitely many components, each pair meeting at finitely many primes ⇒ finitely many primes per object (Thm A3, PROVED); M1 §30(e)/(f) transported. T1b: the only configurations with Λ(n) on the Δ-row are cyclotomic (W2 §2.1) and live on a RULED surface (W2 §6); the Witt pattern embeds in no regular surface (W2 §2.2). |
| Lorscheid 1204.3129, X ×_{F_{1²}} X | a 2-dimensional space with points over every (p, q) (Prop 4.1) | **NO** (closed) | **the base F_{1²} keeps only the sign**: the local blueprint at (p, q) is F_{1²}[ℕ²] ⊗ (an infinite-rank torus) — the toric skeleton with sign (Lemma L1, PROVED); its spectrum has 4 points, all products; every graph (Δ, Frobenius powers; "dilations" are not morphisms) is set-theoretically the dense, NON-closed diagonal (Lemmas L2–L3, PROVED; COMPUTED at levels N ≤ 5): no ideal sheaf, no O(Δ), no O(Δ)\|_Δ, no Cartier class. M1 §28/§30 toric closure applies. |
| Haran 2402.04456, ℤ ⊗_F ℤ (HAR-1, by citation) | a non-diagonal categorical sum | **CLOSED at KT1** (CITED-RECORD har1/H1 8d4ef2a9 §5.3; REVIEW_HAR1_H1) | **C1 + C4**: no divisor/intersection theory on any Haran surface at source; the only pairing is the postulated (8.7.7) = Weil's form by definition; fibre over (2, q) EMPTY (T1.2); (p, q) odd NOT FOUND, irrelevant to the stop. |

**Bottom line.** Escape (1)'s "no such construction is known" becomes: every published candidate fails at a named step, and
the three on record span the three possible bases — no addition (Lorscheid: toric, only fibre curves), one shared addition
(Durov / Haran's tot-com quotient: the diagonal; H1 Theorem A), two additions (Haran: no pairing). Bost–Charles is the only
object with rank growth and a derived sign, and its lattice has exactly one formal direction (ℤ·P) with no finite content.
What would still escape is stated in §6. Not progress on RH.

## 1. Part A: Bost–Charles

### 1.1 The object and the formulas used (CITED-READ, 2206.14242 v2)
- §0.2.1 (p. vi–vii): a smooth formal-analytic arithmetic surface over Spec ℤ is Ṽ = (V̂, (V, O), ι), V̂ ≅ Spf ℤ[[X]], V a
  connected compact Riemann surface with non-empty boundary and a real structure, O a real point of V̊, ι: V̂_ℂ ≅ V̂_O. The
  gluing is a formal series ψ ∈ ℝ[[X]] with ψ(0) = 0, ψ′(0) ≠ 0 (0.2.1); when V = D̄(0;1) every such ψ gives a surface
  Ṽ(D̄(0;1), ψ) (0.3.4). The isomorphism class of Ṽ(D̄(0,1), ψ) depends on ψ only through G^for(ℝ)/D(ℤ), D(ℤ) = X + X²ℤ[[X]]
  (Ch. 6 intro, p. 84). P: Spec ℤ → V̂ is the unique section, = the scheme of definition |V̂| (0.3.1).
- §0.3.2 (p. xi): for a Hermitian line bundle L̄ over Ṽ, ht_L̄(P) := d̂eg P*L̄ = log‖s‖_O^{−1} for a generator s of the free
  rank-one ℤ-module P*L̂; L̄·(P, g) := d̂eg P*L̄ + ∫_V g c₁(L̄) (0.3.6)–(0.3.7).
- §0.3.3–0.3.4 (p. xii–xiii): N̄_P Ṽ := (P*N_P V̂, ‖·‖^cap_{V,O}); d̂eg N̄_P Ṽ = (P, g_{V,O})·(P, g_{V,O}) (0.3.9);
  pseudoconcave :⇔ d̂eg N̄_P Ṽ > 0 (0.3.10); for Ṽ(D̄(0;1), ψ): d̂eg N̄_P = log|ψ′(0)|^{−1}, pseudoconcave iff |ψ′(0)| < 1;
  for the Borel surface B̃(r) = Ṽ(D̄(0;r), X): d̂eg N̄_P = log r (6.4.2).
- §6.2.1 (p. 89): an Arakelov divisor with compact support is (D, g), D a 1-cycle on |V̂| — "this simply means D = nP for
  some n ∈ ℤ" — and g a C^{bΔ} Green function for D_ℂ with supp g ⊆ V_ℂ (Dirichlet condition g|∂V = 0). Prop 6.2.1 (p. 90):
  ℤ ⊕ C^{bΔ}(V_ℂ)_{ℝ,Dir} → Z¹_c(Ṽ), (n, φ) ↦ n(P, g_{Ṽ_ℂ}) + (0, φ) is an isomorphism.
- §6.2.3 (p. 90–91): (6.2.7) (0, φ₁)·(0, φ₂) = −π^{−1}⟨φ₁, φ₂⟩_Dir; Prop 6.2.2 (6.2.8)–(6.2.10): (P, g_Ṽ)·(nP, g) =
  n d̂eg P*N̄_P Ṽ, (0, φ)·(P, g_Ṽ) = 0 (the measure ω(g_Ṽ) is supported on ∂V_ℂ where φ vanishes); Cor 6.2.3 (6.2.11):
    (n₁P, n₁g_Ṽ + φ₁)·(n₂P, n₂g_Ṽ + φ₂) = n₁n₂ d̂eg P*N̄_P Ṽ − π^{−1}⟨φ₁, φ₂⟩_Dir,
  the pairing is symmetric; (6.2.13) (P, h)·(P, h) ≥ (P, g_Ṽ)·(P, g_Ṽ) with equality iff h = g_Ṽ.
- Thm 8.2.2 (p. 127), Ṽ pseudoconcave, μ a C^∞ positive volume form on V_ℂ: (1) π_{L²(Ṽ,μ)*}Ē is θ-finite for every
  Hermitian vector bundle Ē; (2) h⁰_{θ,L²}(Ṽ, μ; M̄^{⊗D}) = O(D²), = o(1) when d̂eg P*M̄ < 0 (8.2.2), and
    limsup_D D^{−2} h⁰_{θ,L²}(Ṽ, μ; M̄^{⊗D}) ≤ ½ (M̄·(P, g_Ṽ))² / d̂eg N̄_P Ṽ   (8.2.3).
- §0.2.3 (p. viii–ix): the wider class, regular formal-analytic surfaces: V̂ a REGULAR NOETHERIAN formal scheme of pure
  dimension 2 whose scheme of definition |V̂| is proper over Spec ℤ of pure dimension 1; V a compact Riemann surface with
  boundary; ι: V̂_ℂ ↪ V̊ an embedding; conditions: every component of V has non-empty boundary, and for every p every
  connected component of V̂_{F_p} is not a scheme. "These extensions require further foundational developments concerning
  formal schemes and their intersection theory, and we defer them to some future work."
- Bost 1512.08946 (CITED-READ): h⁰_θ(Ē) = log Σ_{v∈E} e^{−π‖v‖²} (2.2.1), h¹_θ := h⁰_θ(Ē^∨); Poisson–RR h⁰_θ − h¹_θ = d̂eg
  (2.2.3); Prop 2.3.1: h⁰_θ, h¹_θ ≥ 0, > 0 in positive rank; (2.3.2) h⁰_θ ≥ d̂eg; h⁰_θ(Ō(t)) = t⁺ + η(t), η(t) ≤ c e^{−πe^{2|t|}}
  (2.4.4), (2.4.6). The infinite-rank h⁰_θ(Ê) := log Σ_{v∈Ê∩E^Hilb} e^{−π‖v‖²} (0.1.4).
- Neither memoir mentions ζ, L-functions, Euler products, Frobenius or the Riemann hypothesis in connection with
  formal-analytic surfaces (CITED-READ: 2206.14242 TOC and §0 in full; 1512.08946 §0.1 mentions Hecke/Schmidt's functional
  equations as the origin of the h⁰_θ analogy only).

### 1.2 Theorem A1 (the pairing on Z¹_c(Ṽ) is archimedean; PROVED from the cited formulas)
**Statement.** Let Ṽ be a smooth f.-a. arithmetic surface over Spec ℤ and d := d̂eg N̄_P Ṽ ∈ ℝ. Under Prop 6.2.1, the
intersection pairing on Z¹_c(Ṽ) ≅ ℤ ⊕ C^{bΔ}(V_ℂ)_{ℝ,Dir} is
  ⟨(n₁, φ₁), (n₂, φ₂)⟩ = n₁n₂ d − π^{−1}⟨φ₁, φ₂⟩_Dir,
and d = −log‖s‖^cap_{V,O} for the generator s = P*(∂/∂X) of P*N_P V̂ ≅ ℤ. Consequently: (i) the pairing depends on Ṽ only
through the pointed Riemann surface (V, O) (through its Dirichlet space and capacitary norm) and the real number d; for the
disc model, only through d = −log|ψ′(0)|; (ii) no prime of ℤ enters: replacing ℤ by any ring with the same free rank-one
module P*N_P V̂ leaves (6.2.11) unchanged; (iii) the gluing ψ, the only datum in which the integers beyond ℤ·P appear (through
D(ℤ)-equivalence and the algebra O(Ṽ)), is invisible to the pairing beyond ψ′(0).
*Proof.* (6.2.11) is Cor 6.2.3. d̂eg of a Hermitian line bundle over Spec ℤ is −log‖s‖ of a ℤ-generator (p. xi, (0.3.6) and
the sentence following it): since ℤ is a PID and P*N_P V̂ is free of rank one, there is no finite-place term (over O_K it would
be log #(L/O_K s), the index of a sub-module; for ℤ a generator has index 1). The Dirichlet pairing is defined on functions on
the Riemann surface V (6.2.7). Hence (i)–(iii). □
**Signature.** ⟨φ, φ⟩_Dir ≥ 0 with equality only for φ = 0 on a connected V with ∂V ≠ ∅ (Dirichlet energy of a function
vanishing on the boundary), so −⟨·,·⟩ = −d n² + π^{−1}‖φ‖²_Dir has ν₋(−⟨·,·⟩) = 1 if d > 0 (pseudoconcave) and 0 if d ≤ 0.
This is the "(1, ∞) derived Hodge index" SCOUT §1 rank 1 records; it is derived from (6.2.7)–(6.2.10), i.e. from the Dirichlet
energy being positive and the equilibrium measure being boundary-supported: an archimedean fact.

### 1.3 Theorem A2 (T1a, the honest form: existence of an isometric g ↦ D_g is equivalent to RH; PROVED)
**Setting.** W := C_c^∞(ℝ, ℝ) with Y4's variables (CITED-RECORD dq1/Y4/memo.md §2.5): ĝ(z) = ∫ g(u)e^{izu}du, Q(g) =
Σ_z m_z ĝ(z)·conj ĝ(z̄) the zero side, Q = Q_pole + R, Q_pole = 2Re(ĝ(i/2)·conj ĝ(−i/2)), R = W_∞ − Σ_p W_p. For real g
these are real quadratic forms on W; let B be the symmetric bilinear form of R. Facts used from the record: (F1) R is a
continuous quadratic form on W in its inductive-limit topology (each term of the explicit formula is a distribution paired
with f = g∗g̃, which is continuous bilinear in g; PROVED, standard); (F2) ν₋(R) ≥ 1 unconditionally (CITED-RECORD Z5 §3
Prop D (iii), bb REVIEW_Y4 item 4); (F3) RH ⇔ ν₋(R) = 1 (Corollary HI′ = Theorem K∞, CITED-RECORD Z1 §2.4, Z5 §1; trust
class T3). Let H be the completion of C^{bΔ}(V_ℂ)_{ℝ,Dir} under ‖·‖_Dir: an infinite-dimensional separable real Hilbert
space (it is the Dirichlet space H¹_0 of the interior of V with the real structure). Let Z¹_c(Ṽ)_ℝ^ := ℝ ⊕ H with the
ℝ-bilinear extension Q_Ṽ(n, φ) := −d n² + π^{−1}‖φ‖²_Dir of −⟨·,·⟩.
**Statement.**
(a) (Integral form, trivial.) There is NO ℝ-linear map W → Z¹_c(Ṽ) = ℤ ⊕ C^{bΔ}(V_ℂ)_{ℝ,Dir} with −⟨D_g, D_g⟩ = R(g):
  an ℝ-linear map into ℤ is zero, so D_g = (0, φ_g) and R(g) = π^{−1}‖φ_g‖² ≥ 0, contradicting (F2). This is a statement
  about the discreteness of ℤ·P, not about primes.
(b) (Real form, d ≤ 0.) If Ṽ is not pseudoconcave, there is no ℝ-linear L: W → Z¹_c(Ṽ)_ℝ^ with Q_Ṽ∘L = R: Q_Ṽ ≥ 0 and (F2).
(c) (Real form, d > 0: the dichotomy.) If Ṽ is pseudoconcave, an ℝ-linear L: W → Z¹_c(Ṽ)_ℝ^ with Q_Ṽ(L g) = R(g) for all
  g ∈ W exists **if and only if ν₋(R) ≤ 1, i.e. if and only if RH**. When it exists it is built from R alone: L = (n, φ)
  with n(g) = B(g, g₀)/√(d|R(g₀)|) for any g₀ with R(g₀) < 0, and φ = √π·ι∘T where T is the canonical isometry of
  (W, P), P(g) := R(g) − B(g, g₀)²/R(g₀) ≥ 0, into its Hilbert completion and ι any isometric embedding of that completion
  into H. No datum of Ṽ other than the number d enters.
(d) (Regularity, OPEN, not load-bearing.) Whether L in (c) can be chosen with values in C^{bΔ}(V_ℂ)_{ℝ,Dir} itself rather
  than its completion is a regularity question about the image; either way the map is posited.
*Proof of (c).* (⇒) Q_Ṽ has ν₋(Q_Ṽ) = 1 (§1.2). If N ⊆ W is a negative-definite subspace for R and L is linear with
Q_Ṽ∘L = R, then for w ∈ N \ {0}, Q_Ṽ(Lw) = R(w) < 0, so L|_N is injective and L(N) is negative definite for Q_Ṽ; hence
dim N ≤ 1. So ν₋(R) ≤ 1, and by (F3) RH. (⇐) Suppose ν₋(R) ≤ 1; by (F2), ν₋(R) = 1. Pick g₀ with R(g₀) < 0 and set
P(g) := R(g) − B(g, g₀)²/R(g₀). Claim P ≥ 0: for g ∈ W let g′ := g − (B(g, g₀)/R(g₀))g₀; then B(g′, g₀) = 0 and
R(g′) = P(g). If P(g) < 0 then g′ ∉ ℝg₀ (else B(g′, g₀) = cR(g₀) = 0 forces c = 0, g′ = 0, P(g) = 0) and
R(ag₀ + bg′) = a²R(g₀) + b²R(g′) < 0 for (a, b) ≠ 0, a two-dimensional negative-definite subspace, contradicting
ν₋(R) = 1. So P is a positive semidefinite quadratic form on W, continuous by (F1). W is separable in its topology, so
the pre-Hilbert space (W/ker P, P) is separable and its completion Ĥ_P is a separable Hilbert space; T: W → Ĥ_P the
canonical map, ‖Tg‖² = P(g). Any separable real Hilbert space embeds isometrically into H (infinite-dimensional separable);
let ι be such an embedding and φ_g := √π·ι(Tg), n(g) := B(g, g₀)/√(d|R(g₀)|). Then −d n(g)² = −B(g, g₀)²/|R(g₀)| =
B(g, g₀)²/R(g₀) and π^{−1}‖φ_g‖² = P(g), so Q_Ṽ(n(g), φ_g) = B(g, g₀)²/R(g₀) + P(g) = R(g). L is ℝ-linear. □
**Reading.** SCOUT's T1a argument ("the right side depends on the primes only through n(g)² d̂eg N̄_P, the left side has point
masses at log q varying independently with g, so no such map exists") is not valid: φ_g is a free linear function of g, and
π^{−1}‖φ_g‖²_Dir can be any continuous positive semidefinite form on W, so the identity imposes nothing beyond ν₋(R) ≤ 1.
An unconditional non-existence theorem for pseudoconcave Ṽ would be a proof of ¬RH. What IS proved: (b) for d ≤ 0, (a)
for the integral lattice, and the dichotomy (c), which says the question "is there an isometric g ↦ D_g into Z¹_c(Ṽ)" is a
restatement of Theorem HI′ — the KT1 collapse (posited sign), in the form of M1 §26.2 / §29(d): the map is data chosen to
match R. The construction supplies nothing that could FORCE a map, because by Theorem A1 the only datum of Ṽ seen by the
pairing is d.
**On M1's remaining clauses (OBSERVATION).** A hyperbolic plane H ⊂ Z¹_c(Ṽ)_ℝ^ exists when d > 0 (e.g. e₁ = (1, φ₀),
e₂ = (1, −φ₀) with π^{−1}‖φ₀‖² = d, rescaled), and an involution t swapping them; the second M1 identity
2(D_g·e₁)(D_g·e₂) = Q_pole(g) would again be imposed by choice. Nothing changes.

### 1.4 The θ-side (what rank growth does and does not supply; OBSERVATION, with the one PROVED point)
- (8.2.3) is a Hodge-index inequality in the classical shape (M̄·P)² ≥ P²·M̄², with P² = d > 0 and M̄² replaced by
  M̄²_θ := 2 limsup_D D^{−2} h⁰_θ(M̄^{⊗D}) — an "n² term from rank growth of integer section modules", exactly the shape M1
  §30 asked for (CITED-READ Thm 8.2.2; the classical shape is 2206.14242 Prop 1.4.1/2.1.1 per §8.2.1.2). Its proof mechanism
  (CITED-READ §8.2.1.2, "basically established in [Bos20, 10.5 and 10.7]"): restriction to P and the filtration by order of
  vanishing along P, whose graded pieces are the rank-one Hermitian bundles P*M̄^{⊗D} ⊗ N̄_P^{∨⊗k} over Spec ℤ, with
  h⁰_θ(Ō(t)) = t⁺ + η(t) and η doubly-exponentially small (Bost (2.4.4), (2.4.6)): Σ_k (Dm − kd)⁺ ≈ D²m²/(2d). So the derived
  sign in Bost–Charles is the RANK-ONE θ-Riemann–Roch over ℤ plus the asymptotic vanishing of h⁰_θ in negative degree — the
  θ-analogue of "h⁰ = 0 in negative degree" DOES exist asymptotically (relevant to SCOUT rank 2's prediction for He 2512.01811,
  which expected failure at effectivity because h⁰_θ > 0 pointwise; track he should see this remark). Not load-bearing here.
- PROVED point: M̄²_θ is not a bilinear form on a lattice. It is a limsup of lattice-point counts, defined on Pic_{C^{bΔ}}(Ṽ),
  bounded ABOVE by the archimedean quantity (M̄·(P, g_Ṽ))²/d; Bost–Charles prove no Hilbert–Samuel equality and define no
  M̄·N̄ for two bundles. So it is not an M1 lattice, and Theorem A2's dichotomy is the only pairing statement available.
- Where ℤ's arithmetic does sit (OBSERVATION): h⁰_θ counts integer power series α̂ ∈ ℤ[[X]] with ‖α̂∘ψ^{−1}·(gluing)^D‖_{L²(V,μ)}
  small; its leading D² asymptotics are covolume-driven (archimedean); its lower-order structure is that of theta functions
  of the lattices (ℤ^N, Gram_{ψ,μ}), whose Mellin transforms are Epstein zeta functions of REAL Gram matrices. The classical
  h⁰_θ-Riemann–Roch for Spec ℤ̄ (van der Geer–Schoof; Bost §0.1.2) is Hecke's functional equation, i.e. ζ enters the θ-side
  through the functional equation, not through a positivity. This is consistent with Z5 §4.3 row (B) (CC's curve-level RR)
  and is the reason "ζ-blind" in Theorem A1 is a statement about the PAIRING, not about θ-invariants.

### 1.5 Theorem A3 (the §0.2.3 class: finitely many primes per object; PROVED under the class's own definition)
**Statement.** Let Ṽ be in the §0.2.3 class: V̂ regular noetherian of pure dimension 2 with scheme of definition |V̂| proper
over Spec ℤ of pure dimension 1, and suppose the finite part of any extension of Arakelov intersection theory to Ṽ agrees,
on compact divisors supported on |V̂|, with the finite part of Arakelov intersection on arithmetic surfaces (Ch. 3.3, 4.5):
for distinct irreducible C, C′ the finite part is Σ_{x ∈ C ∩ C′} ℓ_x·log N(x), and the self-intersection's finite part is
the index term of d̂eg of the normal bundle over Spec O_C. Then: (i) |V̂| = C₁ ∪ … ∪ C_r with r < ∞, each C_i finite over
Spec ℤ (proper + pure dimension 1 + no vertical component, the latter because V̂_{F_p}'s components are not schemes); (ii)
Z¹_c(Ṽ) ≅ ℤ^r ⊕ (Dirichlet functions on V_ℂ for the divisors ι(C_i)_ℂ); (iii) the set of primes at which any element of the
pairing has finite-place content is contained in S(Ṽ) := ∪_{i≠j} {p : C_i ∩ C_j ∩ V̂_{F_p} ≠ ∅} ∪ ∪_i {p : p divides the index
of N_{C_i}'s generator}, a FINITE set (finitely many pairs; C_i ∩ C_j is a proper closed subset of the one-dimensional C_i,
hence finite; one index per i). (iv) With Green functions whose ω is boundary-supported (equilibrium potentials of the finite
sets ι(C_i)_ℂ ∩ V̊), the formal and archimedean parts are orthogonal, and −⟨·,·⟩ = (−G) ⊕ π^{−1}‖·‖²_Dir with G the r × r
Gram of the (C_i, g_i); ν₋(−⟨·,·⟩) = ν₊(G) ≤ r. If ν₊(G) = 1 Theorem A2(c) holds verbatim (existence ⇔ RH); if ν₊(G) ≥ 2
existence of an isometric L only gives ν₋(R) ≤ ν₊(G), which is not RH.
*Proof.* (i) noetherian ⇒ finitely many irreducible components; proper of pure dimension 1 over Spec ℤ with every component
dominating Spec ℤ ⇒ quasi-finite and proper ⇒ finite. (ii) as in Prop 6.2.1 with ℤ·P replaced by ⊕ℤC_i. (iii) as stated.
(iv) the cross term (C_i, g_i)·(0, φ) = ∫ φ ω(g_i) vanishes when supp ω(g_i) ⊆ ∂V_ℂ and φ|∂V = 0, as in (6.2.10). □
**Consequence for the escape.** Weil's R(g) on a window supp f ⊆ [−2a, 2a] contains W_p for every p ≤ e^{2a}. One object
of the §0.2.3 class carries finite content at the finite set S(Ṽ) only. Matching all windows needs a family of surfaces
indexed by the window, chosen so that S(Ṽ_a) ⊇ {p ≤ e^{2a}}: this is M1 §30(e) ("finitely many primes per bundle … a family
chosen window by window: posited") and §30(f) (fan finiteness), now PROVED for the §0.2.3 class from noetherianity alone,
without any assumption on what the (deferred) intersection theory does beyond agreeing with Arakelov's finite part.
**T1b (the cyclotomic configurations; CITED-RECORD, nothing new).** Configurations of horizontal curves on a regular
arithmetic surface whose Δ-row is Λ(n) are the cyclotomic curves C_n = Spec ℤ[ζ_n] ⊂ A¹_ℤ: C₁·C_n = log|Φ_n(1)| = Λ(n) and
C_a·C_b = φ(min)·log p if b/a = p^{±k}, else 0 (W2 §2.1, PROVED there; 1770 pairs checked). Their ambient surface is
Spec ℤ ×_{F₁} ℙ¹_{F₁}, RULED, NS rank 2 (W2 §1.1, §6), with the archimedean fibre on the torsion circle |q| = 1 and not on the
radial ℝ*₊ (W2 §5); grafting the derived prime sides onto Weil's archimedean term makes ζ fail positivity on every window,
λ_min ∈ [−1.8, −0.22] (W2 §4, COMPUTED there). The Witt/ghost pattern (the Frobenius-graph Gram with the Δ-row Λ(n) and
(1 + v_p m)/m lengths) embeds in no regular 2-dimensional scheme: union lengths non-additive, embedding dimension k + 1 on
{1, p, …, p^k} (W2 §2.2, PROVED there). So a §0.2.3 surface whose scheme of definition is a finite cyclotomic configuration
is a finite truncation of W2's closed object, and the Witt configuration is not available at all.

### 1.6 Calibration (CORE closure rule; Z5 Amendment F6)
- The construction takes a formal scheme over Spec ℤ and an archimedean gluing; no Dirichlet series, comb or local factor is
  ever fed in. For DH, EP5, EPQ2, TW, G, N8, ζ_A, BDR, PT2 the construction is "undefined" in the sense of Z5 §4.3 row (A)
  (Amendment F6: "fails" = "undefined"). The quadratic-space statement (Theorem A2) is uniform in F: for any completed F in
  the zoo with its R_F, an isometric L exists iff ν₋(R_F) ≤ 1; for DH, ν₋(R_DH) = ∞ (CITED-RECORD Z5 Lemma M-fake, Theorem K∞
  with N_off = ∞), so no L exists for DH — but the step at which this "fails" is the signature count on the TARGET, which is
  the same for ζ; it is not the Euler-product axiom DH breaks. The calibration set is therefore EMPTY for Bost–Charles. Per
  CORE :43 an empty calibration set is never "passed"; the verdict here is NO, so no pass is claimed.
- Quadratic ζ_K: Theorem A1's finite-content statement changes over Spec O_K (d̂eg acquires log of an index), but Prop 6.2.1
  still gives ℤ·P as the only formal class and the index of one generator is supported at finitely many primes; Theorem A3's
  finiteness holds verbatim. No consistency check with Platt/Watkins/LZZ zeros is reachable, as nothing in the construction
  computes a zero.

## 2. Part B: Lorscheid's blueprinted square X ×_{F_{1²}} X (1204.3129; CITED-READ in full)

### 2.1 The object at source
- Blueprint B = A//R (Def 2.1): a monoid A with 0 and a pre-addition R on ℕ[A] satisfying (i)–(iii); morphisms are
  multiplicative maps preserving relations. F_{1²} = {0, ±1}//⟨1 + (−1) ≡ 0⟩ = Γ(X, O_X) (§2.3).
- Ideals: I with IB ⊆ I and (Σa_i + c ≡ Σb_j, a_i, b_j ∈ I ⇒ c ∈ I); prime iff complement multiplicative; Spec B = primes with
  the Zariski topology, structure sheaf by localisation; LocBlprSp; residue "field" κ(x) = O_{X,x}/m_x (§3).
- Stalks of X = Spec̄ ℤ (§4, p. 6–7): at p < ∞, O_{X,p} = A_p//⟨1 + (−1) ≡ 0⟩ with A_p = {a/b ∈ ℚ : |a/b|_p ≤ 1} = ℤ_(p) as a
  MONOID; its ideals are (p^i), i ∈ ℕ ∪ {∞}, primes (0) and m_p. At ∞, O_{X,∞} = ([−1, 1] ∩ ℚ)//⟨1 + (−1) ≡ 0⟩ with primes (0)
  and m_∞ (the stronger pre-addition ℝ_∞ would give a one-point spectrum, which is why Lorscheid weakens it). X is Noetherian of
  dimension 1 and comes with X → Spec F_{1²}. Rem 4.2: the finite part is the generic point and the codimension-1 points of the
  infinite-dimensional blue scheme V = Spec((ℤ, ·)//⟨1 + (−1) ≡ 0⟩).
- Thm 3.1: fibre products exist in LocBlprSp, X ×_S Y ⊆ X ×_top Y with the subspace topology, and for S = Spec F_{1²}:
  X ×_{F_{1²}} Y = {(x, y) : ∃ field k and blueprint morphisms κ(x) → k, κ(y) → k}. Prop 4.1: X ×_{F_{1²}} X is a topological
  space of dimension 2, "since for every prime p the residue field κ(p) can be embedded into fields of any characteristic".
- §5: ζ_p(s) = ∫_{I_p} dμ_{p,s} over the ideal lattice I_p of the stalk (Prop 5.1), ζ*(s) = ∫_I dμ_s and the van der
  Geer–Schoof/Tate integral over Cl X (p. 8–9); line bundles ↔ Arakelov divisors, Pic X ↪ Cl X. §6: a speculative étale
  cohomology; Gal(F_{1^∞}/F_{1²}) ≅ Ẑ^× "might play the role of the absolute Frobenius". No intersection theory, no pairing,
  no divisor on the surface, no Hodge index, no scaling/dilation action is defined anywhere in the note (CITED-READ, whole note).

### 2.2 Lemma L1 (the local blueprint at (p, q); PROVED)
Let p, q be finite primes (equal or not). The stalk of the fibre product at the point (p, q) is
  L_{p,q} := O_{X,p} ⊗_{F_{1²}} O_{X,q} = ({0} ∪ {±1} × M_p × M_q) // ⟨x + (−x) ≡ 0⟩,
where M_p := the multiplicative monoid of positive elements of ℤ_(p) ≅ ℕ × ℤ^{(primes ≠ p)} (exponent of p ≥ 0, all other
exponents in ℤ), and the sign is shared. It is local with maximal ideal 𝔪 = {v_p(first) ≥ 1 or v_q(second) ≥ 1} ∪ {0}, so
the localisation at (p, q) is L_{p,q} itself.
*Proof.* The structure sheaf of X ×_{F_{1²}} X is the sheafification of U × U′ ↦ O_X(U) ⊗_{F_{1²}} O_X(U′) (the fibre product
of blueprinted spaces is constructed from tensor products of blueprints, Thm 3.1 and 1103.1745 as cited there; Lorscheid
does not spell the sheaf out in this note, so this step is the standard construction, PROVED given it). Stalks commute with
the filtered colimits, so the stalk at (p, q) is O_{X,p} ⊗_{F_{1²}} O_{X,q}. The tensor product of blueprints over
F_{1²} is the monoid tensor product over the monoid {0, ±1} — pairs (a, b) modulo (−a, b) ~ (a, −b) and 0 absorbing — with
the pre-addition generated by the images of the two pre-additions, each of which is ⟨1 + (−1) ≡ 0⟩. Writing ℤ_(p) \ {0} =
{±1} × M_p gives the displayed monoid. The relations generated by x + (−x) ≡ 0 are "cancel pairs {y, −y}", so an ideal is a
sign-closed monoid ideal; since −1 and all of ℤ^{(primes ≠ p)} × ℤ^{(primes ≠ q)} are units, an ideal is G × J ∪ {0} with
G the unit group and J an up-set of ℕ² (the (v_p(first), v_q(second)) exponents). The unique maximal proper ideal is
J = ℕ² \ {(0, 0)}. □
**Reading.** L_{p,q} is F_{1²}[x, y] (the toric local model of a point of A²_{F_{1²}}, x = p ⊗ 1, y = 1 ⊗ q) tensored
with an infinite-rank torus. It does not depend on whether p = q: the base F_{1²} identifies only ±1, so there is no relation
a ⊗ 1 = 1 ⊗ a, and the point (p, p) is not special (PREREG B5, a tautology of the setup). This is M1 §28/§30's toric skeleton,
with the sign as the only non-toric datum.

### 2.3 Lemma L2 (the local spectrum; PROVED, COMPUTED at levels N ≤ 5)
Prime ideals of L_{p,q} correspond to up-sets J ⊆ ℕ² whose complement is a submonoid closed under taking summands, i.e. a
face of ℕ²: there are exactly four, J = ∅, {a ≥ 1}, {b ≥ 1}, ℕ² \ {(0,0)}, i.e. the points (η, η), (p, η), (η, q), (p, q).
Spec L_{p,q} is the product of the two two-point spectra; Krull dimension 2 (chain (0) ⊂ (p ⊗ 1) ⊂ 𝔪), consistent with
Prop 4.1. The closed subsets of Spec L_{p,q} are ∅, the whole space, V(p ⊗ 1) = {(p, η), (p, q)} (the fibre over p),
V(1 ⊗ q) = {(η, q), (p, q)} (the fibre over q), V(p ⊗ q) = their union, and V(𝔪) = {(p, q)}. The primes (p ⊗ 1) and (1 ⊗ q)
are principal (locally Cartier); 𝔪 is not.
*Proof.* Units never lie in a proper ideal and the sign is a unit, so primes are determined by J; the complement S of J in
ℕ² must contain (0,0), be closed under addition (multiplicative set) and under summands (J an ideal: x ∈ J ⇒ x + y ∈ J).
The faces of ℕ² are the four listed. V(I) = {primes ⊇ I}: a proper I lies in 𝔪 always, in (p ⊗ 1) iff every generator has
a ≥ 1, in (1 ⊗ q) iff every generator has b ≥ 1, in (0) iff I = 0; this gives the six closed sets. Principality as stated. □
COMPUTED confirmation (scripts/lorscheid_local.py d9073592 → out/lorscheid_local.out 65b1479e, out/lorscheid_level_N.json,
N = 1..5; exact integers, bitmasks over the (N+1)² cells of the level-N model E_N = [0, N]² with truncated addition):
#ideals = C(2N+2, N+1) = 6, 20, 70, 252, 924 (B1); exactly the four face primes at every level, chain of length 2 (B2);
principal ideals (N+1)² + 1 with (p ⊗ 1) = ⟨(1,0)⟩, (1 ⊗ q) = ⟨(0,1)⟩ and 𝔪 not principal (B3; v2 count convention, see
PREREG_AMEND e2bd26e6: the v1 run 064ba6df/eb04879a had the same sub-claims and an off-by-one aggregate flag); the closed
sets are exactly the six listed (output field B4_closed_sets_V(I)). The reduction "level N" is faithful for ideals generated
in exponents ≤ N (truncation is the quotient by the ideal {a > N or b > N}); the predicates are stated in the JSON files in
finite_decide shape (tables = bitmasks, predicate text, evaluated truth) for a later kernel check. The prediction of PREREG
B1–B4 is met at every level.

### 2.4 Lemma L3 (diagonal and graphs; PROVED, COMPUTED)
(i) Points of X ×_{F_{1²}} X are PAIRS (x, y) (Thm 3.1): there is no point other than the product points. The diagonal
morphism X → X ×_{F_{1²}} X sends η to (η, η), the generic point of the whole product. Its image Δ = {(x, x)} is DENSE and
NOT CLOSED: every non-empty open set of X ×_top X contains (η, η). Locally, Δ ∩ Spec L_{p,p} = {(0), 𝔪}, which is not among
the six closed sets of Lemma L2. So Δ is not a closed subspace, has no ideal sheaf, and O(Δ), O(Δ)|_Δ, Δ² are undefined.
(ii) The only non-trivial endomorphisms of the blueprint O_X of geometric type are the power maps Fr_k: x ↦ x^k, k odd
(multiplicative, preserve 0, 1, −1 and the sign relation); they are the identity on points ((p) pulls back to (p)), so the
graph of every Fr_k is set-theoretically Δ, with the same conclusion. (iii) "Dilation by λ ∈ ℚ^×_+ on the second factor's
monoid", x ↦ λx, is NOT a blueprint morphism ((λx)(λy) ≠ λ(xy)); the scaling action of ℚ^×_+ lives on the ideal/divisor
lattice (Cl X, §5.2), not on X. So no dilation graph Γ_λ exists on the surface. (iv) In the level-N model the diagonal
exponent set {(a, a)} and the graph sets {(a, ka)}, k = 2, 3, are not ideals (COMPUTED, B4), and no ideal I has
V(I) = {(0), 𝔪} (COMPUTED, B4, all N ≤ 5).
*Proof.* (i): Thm 3.1's point set; (η, η) ∈ Δ and the closure of (η, η) is X ×_top X; the local statement is Lemma L2.
(ii)–(iii): direct. (iv): the enumeration. □
**Reading (the mechanism).** With the base F_{1²} the diagonal would need the relations a ⊗ 1 ≡ 1 ⊗ a, which are not
available: the pre-addition carries only the sign. This is the standard F₁ phenomenon (the diagonal of A¹_{F₁} × A¹_{F₁} is
not a monoid-closed subset: the monoid primes of F₁[t₁, t₂] are the four coordinate faces). Lorscheid's square has points over
(p, q) precisely BECAUSE it forgets addition; forgetting addition is also exactly what removes every curve except the two
families of fibres. The two fibre classes with f₁·f₂ = 1, f_i² = 0 are Z5's hyperbolic plane H and nothing else: NS = H, the
pole plane, which is QC-1/M1 §28's ζ-blind content. No Cartier graph class: SCOUT's prediction holds in the stronger form
"no graph is closed".

### 2.5 Calibration
- Lorscheid's ζ enters only in §5 as the Tate/van der Geer–Schoof integral, a DEFINITION of ζ* from the ideal lattices I_p
  of the stalks: ζ_p(s) = Σ_l p^{−ls} = μ_{p,s}(I_p) (Prop 5.1), i.e. the Euler factor is the ideal chain (p^l) of the monoid
  ℤ_(p). Fed in as a Dirichlet series, DH's "local factor" is not a geometric series and its b(n) are signed and off prime
  powers (CITED-RECORD Z5 §5.1), so there is no stalk whose ideal lattice has that measure: the construction fails for DH at
  Prop 5.1, the Euler-product axiom, as the closure rule requires (SCOUT §1 rank 3 said this). For EP5/EPQ2 the same; for TW,
  G, N8, ζ_A, BDR, PT2 the monoid is ℚ^× and the construction cannot distinguish them from ζ at all (they differ at the
  functional-equation / Γ / weight level, which the ideal space does not see): "undefined" in the F6 sense. The curve-level
  calibration is thus partial; it is moot for the surface, which carries no pairing (Lemma L3). Quadratic ζ_K: the same
  construction on Spec̄ O_K gives the Tate integral for ζ_K (same §5 argument); nothing about zeros is computed.

## 3. HAR-1 (by citation; CITED-RECORD har1/H1/H1_memo.md 8d4ef2a9, har1/REVIEW_HAR1_H1.md, har1/PLAN.md KT-HAR1 v2.1)
CLOSED at KT1 ("no new pairing"), PROVED as a stop condition (H1 §5.3, restated after bb): by C1 (Haran defines Cartier
divisors, O(D), Div, Pic only for the curve spec ℤ̄; no divisor group, cycle class, intersection number or Δ² on any
surface) and C4 (every pairing that can be formulated on ℤ ⊗_F ℤ or its F_q analogue is the classical one transported along
π to the totally commutative quotient, or Haran's postulated (8.7.7) = Weil's form by definition, KT1-dead); on the ℤ side π
lands on spec ℤ, one-dimensional, so even exotic points over odd (p, q) (T1.3, NOT FOUND) would carry no pairing. Theorem A
(H1 §2): the sum over a base WITH addition is C × C exactly over F_q and the diagonal over ℤ. T1.2: the fibre over (2, q) is
EMPTY (cross-copy Bézout through the shared −1). The record's trichotomy of bases is complete: no addition (Lorscheid, §2),
one shared addition (Durov; Haran tot-com; H1 Theorem A), two additions (Haran; no pairing but (8.7.7)).

## 4. What the three constructions have in common, and what would still escape
- Each supplies ONE of M1's ingredients and lacks the others: Bost–Charles a derived (1, ∞) pairing and rank growth with a
  single formal class whose content is archimedean; Lorscheid points over every (p, q) with no closed curve but fibres;
  Haran a non-diagonal sum with no pairing. In Z5's terms: M1's lattice N(S) is never produced with a pairing that both has
  the signature AND is forced at the primes.
- The sharpened requirement after this gate (PROVED pieces: A1–A3, L1–L3): an object meeting escape (1) must have
  (α) a scheme of definition (or its analogue) with INFINITELY many horizontal components meeting at every prime — i.e. a
  NON-noetherian scheme of definition, outside Bost–Charles's §0.2.3 class by their definition; and (β) closed curves
  beyond fibres, i.e. an addition (Lorscheid's base forbids them; Durov's shared addition collapses to the diagonal; Haran's
  two additions give no divisor theory); and (γ) a pairing on those classes not read off R (Theorem A2: on any lattice with
  one positive square the isometric g ↦ D_g exists iff RH; it must be constructed, Lemma M-fake's "from the Euler product").
  The only instance of (α) on record — the formal neighbourhood of μ_∞ = ∪_n C_n in A¹_ℤ, Spec of the Habiro ring (W2 §1.2,
  Scholze 1606.01796 as cited there) — satisfies (α) (every p is met: C_a·C_{ap^k} = φ(a)·log p) and (β) (it is a regular
  arithmetic surface), and fails (γ): the ambient surface is ruled with NS rank 2 (W2 §6), the archimedean fibre is the
  torsion circle, and the Habiro Gram grafted onto Weil's archimedean term fails on ζ at every window (W2 §4, COMPUTED).
- Secondary open door (OBSERVATION, §1.4): a Hilbert–Samuel EQUALITY M̄²_θ = M̄·M̄ for a bilinear form on Pic(Ṽ) of a
  formal-analytic surface would turn (8.2.3) into a Hodge index theorem on an infinite-rank lattice with ℤ-integrality
  built in. Bost–Charles prove the inequality only; the leading asymptotics are covolume-driven; and by Theorem A2 the
  resulting lattice could host an isometric g ↦ D_g only as a posited map unless its prime content is forced. Not on record
  anywhere; recorded here as the precise shape, not as a candidate.

## 5. Proposed replacement text for CORE's (Sign source over ℤ) line (:66–68; a PROPOSAL for bb and the user; CORE not edited)
Current text kept verbatim up to "(KT65, KT67)"; append:
> **; ESC-1 (gate GATE_ESC1.md <md5>, 2026-11-04): the Hodge-index square (Z5 Theorem M: lattice M1 + sign M3) is closed
> against every published construction. Bost–Charles's formal-analytic surfaces (2206.14242) supply rank growth and a derived
> (1, ∞) pairing, but Z¹_c(Ṽ) = ℤ·P ⊕ Dirichlet functions (Prop 6.2.1) with pairing n₁n₂·d̂eg N̄_P − π⁻¹⟨φ₁,φ₂⟩_Dir (Cor 6.2.3),
> archimedean in every term (d̂eg over ℤ has no finite part), and an isometric g ↦ D_g into it exists iff ν₋(R) ≤ 1 iff RH
> (posited, KT1); their §0.2.3 class sees finitely many primes per object. Lorscheid's blueprinted square (1204.3129) is the
> toric skeleton with sign: local blueprints F_{1²}[ℕ²] ⊗ torus, four product points, every graph set-theoretically the dense
> non-closed diagonal, NS = the fibre plane only. Haran's ℤ ⊗_F ℤ carries no pairing but the postulated (8.7.7) (HAR-1, KT1).
> What would still escape: a NON-noetherian scheme of definition with horizontal components meeting at every prime, closed
> curves beyond fibres, and a pairing constructed from the Euler product rather than read off R; its one instance on record,
> the Habiro completion of A¹_ℤ along μ_∞, is ruled with NS rank 2 (W2).**
(Replace <md5> by this file's md5 at the time of adoption; the gate hash is not self-referential.)

## 6. Honest status
- PROVED here (unaudited): A1, A2(a)–(c), A3, L1, L2, L3. CITED-READ: every formula of §1.1 and §2.1 at the locations given.
  COMPUTED: Lemma L2/L3's level-N tables, N ≤ 5, PREREG B1–B4 met (B3 after the count-convention amendment). CITED-RECORD:
  W2 §1–§6, HAR-1 H1, Z5 §0–§4, Z1 §2.4, Y4 §2.5, M1 §27–§30. OBSERVATION: §1.4 (θ-side), §4 second bullet. OPEN: A2(d)
  regularity (not load-bearing).
- Corrections to the record proposed by this gate: (1) SCOUT §1 rank 1's T1a "PROVED-shape" argument is not valid and the
  claimed unconditional non-existence would be ¬RH; replace by Theorem A2's dichotomy. (2) SCOUT rank 2's prediction that the
  theta route "fails at effectivity because h⁰_θ > 0" should be checked against Bost–Charles's filtration proof of (8.2.3),
  where asymptotic θ-vanishing suffices (for track he). (3) landscape §4.3's "no computation of ℤ ⊗_{F₁} ℤ as a surface
  (UNVERIFIED negative)" for Lorscheid is now a positive CITED-READ for the dimension and a PROVED negative for curves.
- No kill test is passed; nothing here is RH progress; conjecture1_proved = False.

## 7. Files (this directory next1104/esc1/)
- PREREG.md 6aad2c6d (unchanged); PREREG_AMEND.md e2bd26e6.
- scripts/lorscheid_local.py d9073592 (v2) → out/lorscheid_local.out 65b1479e; out/lorscheid_level_{1..5}.json 6b682e69,
  5fbf6ed4, 894301df, fdc4a529, a0608099 (finite_decide shape).
- v1 run kept: scripts/lorscheid_local_v1.py 064ba6df → out/lorscheid_local_v1.out eb04879a, out/lorscheid_level_{1..5}_v1.json.
- Runtime < 2 s total, one process, BLAS pinned. No Lean, no git, nothing written outside this directory.

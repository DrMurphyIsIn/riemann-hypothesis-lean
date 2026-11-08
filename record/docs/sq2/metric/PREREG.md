# SQ-2 track metric: pre-registration (written 2026-11-05 before any computation; never changed afterwards)

Track: metric (non-λ-invariant, geometry-fixed metrics on the λ-varieties of lam's classification). Binding: sq2/RULES.md
eac63f88, sq2/PLAN.md v2.1 §3 (IN FORCE) and §5 (28d27d8d), GATE_SQ2.md cca31e4a, KT81 by reference; CORE.md ab5b4e7c closure
rule (i)–(v). Inputs: lam/MEMO.md 73246f34, twoleg/W2/witt_surface.md 53157e30 (§5.1 the FS rank-2 mirror, the baseline),
sq1/telp/MEMO.md + out/t3_instance.json (witness v), sq1/habiro/MEMO.md + scripts/arbgram.py (families F1–F13), cal/MEMO.md §9.
conjecture1_proved = False. Nothing here is progress on RH. Mode: theory first; Arb computation only where pre-registered below.

## 0. Conventions (fixed now)

- Configurations: (A) the cyclotomic configuration C_d = V(Φ_d) ⊂ ℙ¹_ℤ (W2 §1–§3; labels d ∈ ℕ, deg C_d = φ(d));
  (B) the torsion multisections T_𝔞 ⊂ E/O_K (lam Prop C–D; E: y² = x³ − x over ℤ[i], bad at (1+i) only); (C) the graphs
  Γ_α ⊂ E ×_{O_K} E (lam Prop A–B, cm Thm B). (D) S4: K = ℚ(√−5), E with CM by ℤ[√−5] over H = K(i): T_𝔞 for 𝔞 principal
  (EP5 target) and for all 𝔞 (ζ_K target).
- "Metric fixed by the geometry (K1)": determined by the scheme, its λ-structure, its integral model and a projective/analytic
  structure that carries no real parameter beyond a finite ambiguity (units, choice of conjugate); anything with a free
  real function or a free real number is POSITED.
- Sign convention. PLAN §0: the pairing P converges to −R and is NSD on the primitive part, so the harness's R-form of a candidate
  is M := −P (telp's M = poles + arch − prime is R's Gram; PSD ⟺ R ≥ 0 on the window). The record's baseline (W2 §4.3
  "Arakelov q-surface (FS)", scripts/w2_2_harness_witt.py `arakelov_candidate`) reads the pairing itself, ½φ(n_i)φ(n_j), as the
  R-form. Both readings will be reported, each labelled; the verdict will be stated under BOTH (it is the same, §2 P5).
- Window Gram of a label pairing P(m,n) on a family (labels n_i, width s, modulation γ): entries carried at the bump centres as
  the Habiro rule r(m,k) is carried (W2 §4.1, habiro PREREG §0), i.e.
    M^W2_ij := P(n_i, n_j)                                            (the record's baseline form; no smearing weight), and
    M^sm_ij := P(n_i, n_j)·(n_in_j)^{1/2}·(ell_i(−i/2)·conj ell_j(−i/2))/(2πs²)·... written out for the FS case in §3 C1,
  with ell_i(z) = ∫ e^{−(u−log n_i)²/2s²} e^{−iγu} e^{izu} du. Metric G_ij = F_ij(0) = s√π exp(−(log n_i − log n_j)²/4s²).
  λ_min means the smallest generalised eigenvalue of (M, G), both sides enclosed as in habiro MEMO §3.3 (B6).

## 1. Predictions: classification (theory; each with its falsifier)

P1 (admissible metrics change the Gram by rank ≤ 2; "Theorem M"). On an arithmetic surface X/O_K, for any two admissible
theories (Green's functions normalised to probability measures μ, ν on X(ℂ), smooth or of the Weil-height/Haar-circle type),
the arithmetic Grams of any family of horizontal divisors differ by a form of rank ≤ 2 (span of deg and of U(D) = Σ_{x∈D(ℂ)}u(x),
dd^c u = μ − ν), plus the normalisation constants (the a(1) direction). Consequence: on ℙ¹_ℤ every admissible Gram of the C_d is
  G_μ(d,e) = c_μ φ(d)φ(e) + ½[φ(d)U_μ(e) + φ(e)U_μ(d)] + (t_dφ(e) + t_eφ(d)),
rank ≤ 2, and for every S¹-invariant μ (FS, Bergman w.r.t. any rotation-invariant measure, Haar on |q| = 1 = the Weil-height
metric) U_μ ∝ φ, so the Gram is c·φ(d)φ(e) + normalisation: rank ≤ 2 with the primitive part 0. On E/O_K the same with the canonical
Gram Ô²φ_K(𝔞)φ_K(𝔟) (lam Prop D) in place of 0; rank ≤ 2 + (bad-fibre components). The prime side (lengths log|Res|, Λ_K) is
cancelled in EVERY admissible theory by the product formula; λ-invariance only kills the remaining rank-2 piece.
  Falsifier: an admissible metric (any μ) whose Gram on the C_d or T_𝔞 has rank > 2 + bad components, or retains a term
  depending on Λ(d/e) off the pole plane.

P2 (FS on ℙ¹_ℤ is rank 1 with the section normalisation). Ĉ_d := ĉ₁(O(φ(d)), ‖·‖_FS; Φ_d^hom) = φ(d)·ĉ₁(Ô(1)_FS), so
Ĉ_d·Ĉ_e = ½φ(d)φ(e) (BGS: Ô(1)²_FS = ½ on ℙ¹_ℤ; re-derived in the memo from ∫ log|z−a| ω_FS = ½log(1+|a|²) and ∫ log(1+|z|²) ω_FS
= 1). This is W2's baseline. Falsifier: a value other than ½ for Ô(1)²_FS, or the mirror −Σ_{ζ∈C_e} log|Φ_d(ζ)| ≠ −log|Res(Φ_d,Φ_e)|.

P3 (E×E, transported metrics; "Theorem T"). O(Γ_α) = m_α^*O(O_E) with m_α(x,y) = αx − y a surjective homomorphism; a metric
h = h_cub·e^{−f} on O(O_E) (f smooth; e.g. the Bergman metric of O(3O) w.r.t. (cubical, Haar), or FS via the minimal Weierstrass
model, divided by 3) transports to all O(Γ_α). With Ĥ canonical, the Gram is
  Γ̂_α·Γ̂_β·Ĥ = f̄·[(Γ_α·H) + (Γ_β·H)] − δ_{αβ}·(Γ_α·H)·‖∂f‖², ‖∂f‖² := −∫_E f dd^c f ≥ 0
(Fourier orthogonality: characters χ_λ∘m_α·χ_μ∘m_β are trivial only for λ = μ = 0 when α ≠ β). Pole plane plus a negative
diagonal; no prime content; its R-form on the primitive part is ‖∂f‖²·G (the identity), world-independent. With Ĥ also
non-canonical the extra terms are f̄_H·N(α−β) (the geometric Gram, Hecke-only, lam Prop A) plus bounded-rank terms plus a trace
term ∫ f_H Φ_{αβ}^*(ν⊠ν) (Φ_{αβ} = (m_α, m_β) an isogeny of degree N(α−β)) which is the mean of f_H plus a term of super-polynomial
decay in N(α−β) for real-analytic f_H: no Λ_K. Falsifier: a non-zero off-diagonal term in the transported-metric Gram with Ĥ canonical.

P4 (integral models). The λ-structure fixes the model: ψ_p: q ↦ q^p is a morphism of ℙ¹_ℤ only in the standard coordinate (the
elementary transforms q ↦ (aq+b)/(cq+d), ad − bc ≠ ±1, are a free PGL₂(ℚ)-parameter: posited); for E the Néron model is unique.
Blow-ups at closed points of ℙ¹_ℤ (λ-stable or not) change the Gram by −Σ_x m_x(d)m_x(e) log N(x) ≤ 0 (strict transforms,
E_x² = −log N(x)): they SUBTRACT a PSD prime-side form and leave the archimedean mirror untouched, so on the fully separated model
the Gram is −L_N + rank 2 (L_N the level-N Habiro length matrix): the prime side enters with the sign opposite to −R's
(fin part +Λ in −R), and the diagonal diverges with N. Falsifier: a regular model of ℙ¹_ℚ carrying the λ-structure on which the
finite part of C_d·C_e exceeds the ℙ¹_ℤ length for some pair.

P5 (table of metrics; what fixes each; λ-invariant or not). To be filled by the memo; predicted rows:
  ℙ¹_ℤ: Weil-height = Haar on the torsion circle (λ-INVARIANT, canonical, Gram 0); FS (not invariant; fixed by O(1) and the
  U(2)-structure; rank 1, ½φφ); Bergman of level n w.r.t. any S¹-invariant measure (not invariant; fixed; rank ≤ 2, U ∝ φ);
  admissible for a non-S¹-invariant μ (not invariant; μ is a free function: posited; rank ≤ 2 anyway); other polarisations:
  none (Pic ℙ¹_ℤ = ℤ); other models: P4.
  E/O_K: Arakelov flat = Néron = Zhang admissible (good reduction) = cubical (λ-INVARIANT; rank 1, Ô²φφ); FS via the minimal
  Weierstrass model (not invariant; fixed up to units; rank ≤ 2 by P1, U_FS ∦ φ_K predicted in P7); Bergman of level n w.r.t.
  (cubical, Haar) (not invariant; fixed; rank ≤ 2); Zhang's admissible pairing at bad fibres (vertical corrections only,
  rank ≤ 1 + components); Faltings metric: a metric on the Hodge bundle ω on the base, enters only through Ô² (canonical).
  E×E: cubical/canonical (λ-INVARIANT; Gram 0, cm Thm B); transported h = m_α^*(Bergman or FS on O(3O)/3) (not invariant; fixed;
  P3); FS via the Segre–Weierstrass embedding metrises only O(a,b)|_{E×E} and Γ_α + Γ_{−α} ≡ 2N(α)[O×E] + 2[E×O] (pole plane;
  rank ≤ 2); any other f_α is a free function (posited; cal Thm C′).
  Hence: no K1-admissible non-λ-invariant metric gives a Gram with prime content; every one is pole-plane (+ diagonal) only.

## 2. Predictions: the kill test

P6 (verdict). Under KT81 + S1–S4 every metric of §1 fails item 4 (no ζ-content off the pole plane; Lemma W: rank ≤ 2, or
rank growth only through a world-independent identity term) and S1; S2 is met vacuously (sign 0, or the identity). Calibration
(item 6 / closure rule): the Gram of every metric is WORLD-INDEPENDENT (it never consumes the Euler product beyond the label
set), so it cannot fail DH or EP5 at the Euler-product step: clause (i) FAILS; clause (iii) is met vacuously (it fails nothing on W);
(iv)/(v) vacuous. Task 3's answer is predicted NO: the only "right sign on ζ's windows" available is the vacuous one (Theorem T's
identity, or FS's rank-1 PSD pairing under W2's reading), and it is the same on every world.
  Falsifier: a metric whose window Gram has λ_min > 0 on ζ's windows F1–F7 and λ_min < 0 on EP5/F2 (the only window where Weil
  itself fails EP5, habiro §4) with the failure attributable to the Euler product.

P7 (S4, ℚ(√−5)). Treatment pre-registered: configuration (D). Both targets (End(E) = principal 𝔞 → EP5; all 𝔞 → ζ_{ℚ(√−5)})
fall under P1 verbatim (nothing in Theorem M uses h_K = 1 or the λ-structure): the Gram is rank ≤ 2 + bad components for
both label sets, with the prime side mirrored by the product formula in both. The EP5 target is therefore NOT failed at the
Euler-product step but at the pairing (no content), the same step as the ζ_K target: closure rule (i) fails, S4 MET (no false
pass), and the memo says which target each formula computes (both, identically). Falsifier: a metric whose Gram on the
principal-class labels differs in rank or sign structure from its Gram on all labels.

## 3. Computations (Arb; python-flint 0.9.0, venv314; at most 4 workers; ≤ 2 CPU-h expected)

C1 (the first gate and the habiro windows; the FS cyclotomic Gram). For each family F1–F13 of sq1/habiro (labels, s, γ as in
arbgram.py FAMILIES) compute as balls:
  M^W2_ij = ½ φ(n_i) φ(n_j)                                                      (W2's baseline, exact rationals), and
  M^sm_ij = π s² e^{s²/4} e^{−s²γ²} e^{−iγ(log n_i − log n_j)} (φ(n_i)/√n_i)(φ(n_j)/√n_j)   (Weil-normalised smeared classes),
and the R-forms under the PLAN sign, −M^W2 and −M^sm. For each: λ_min and λ_max of (M, G), inertia, and on F1 the witness
values vᵀMv for telp's v = (−8303, −10000, −6436, −5717, −2966, −1685, 1353, 6590, 9025, 9793, 7276, 6793).
  Predictions: every M is Hermitian PSD of rank exactly 1 (one eigenvalue > 0, K − 1 zeros; inertia (1, K−1, 0)); the R-forms
  −M have inertia (0, K−1, 1); vᵀM^W2 v = ½(Σ v_i φ(n_i))² > 0 exactly (an integer/2) and vᵀM^sm v > 0; under the PLAN sign both
  are < 0 (the witness lies off the pole direction). λ_min(M, G) = 0 on every family with K ≥ 2 (vacuous: the primitive part is 0).
  Falsifier of the structure: any family with inertia other than (1, K−1, 0) for M (numerical rank > 1).
  Worlds: the Gram is world-independent; the ζ, DH, EP5, W columns coincide and are reported once with that statement; the honest
  status of DH, W, W_T is UNDEFINED (F6, K3) and of EP5 DEFINED via (D) (P7).

C2 (confirmatory, if budget permits; the second direction on E). For E: y² = x³ − x over ℤ[i] and labels 𝔞 = (m), m ∈
{3, 5, 7, 9, 11, 13, 15, 21, 27, 33} (and the split primes (1+2i), (1−2i), (2+3i) if the factorisation step is cheap), compute
U_FS(𝔞) := Σ_{P ∈ T_𝔞(ℂ)} ½ log(1 + |x(P)|² + |y(P)|²) (the FS height contribution of the torsion multisection) from Arb
isolations of the roots of the primitive division polynomials in x (|y|² = |x³ − x|), as balls. Prediction: U_FS(𝔞)/φ_K(𝔞) is
NOT constant across labels (variation ≥ 1e-3 between some two labels), so the FS-admissible Gram on E's torsion family has the
rank-2 shape of P1 with signature (1,1) in the Arakelov normalisation (a certified second direction, no prime content), and
U_FS(𝔞)/φ_K(𝔞) tends to the FS–flat potential mean as N𝔞 grows (equidistribution; stated, not certified). Falsifier: constancy
to 1e-6 across all labels.

No parameter is fitted. Scripts and outputs go in metric/scripts/ and metric/out/ with md5s in the memo. If C2 is skipped the
memo says so.

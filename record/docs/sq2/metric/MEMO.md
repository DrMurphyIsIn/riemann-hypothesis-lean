# SQ-2 track metric: non-λ-invariant, geometry-fixed metrics on the λ-varieties — classification, the rank theorem, certified window Grams, verdict (memo v1, 2026-11-05)

conjecture1_proved = False. Nothing here is progress on RH. RULES.md eac63f88, PLAN.md v2.1 §3 (IN FORCE) + §5 (28d27d8d),
GATE_SQ2.md cca31e4a bind; KT81 by reference; CORE.md ab5b4e7c closure rule (i)–(v). PREREG.md 3eafbf59 written before any
computation and unchanged; PREREG_AMEND.md 17fb998a (A1 written after C1 and before C2; A2 written after the lead's advisory on rr Lemma 2.4 and before C3).
v2 adds §10 (non-rotation-invariant metrics, C3) on the lead's advisory; pre-edit copy MEMO_pre_addendum_7931d89d.md.
v3 applies bb REVIEW_SQ2_METRIC 7bbdeff9 (NO CONFIRMED): R1 (gate scope), R2 (Theorem M scope sentence), R3 (credit rr Lemma 2.4),
nit (Theorem T pole plane when H ∈ ℍ); pre-edit copy MEMO_pre_bb_3d6ecce3.md. Labels per RULES.md. AI work, unaudited.

## 0. Summary (verdict first, 12 lines)

1. **The mirror is not a λ-invariance stance; it is a theorem of admissible Arakelov theory (Theorem M, §3.1, PROVED).** On an
   arithmetic surface, changing the admissible metric (the probability measure μ at ∞, smooth or of the Weil-height type) changes
   the Gram of ANY family of horizontal divisors by a form of rank ≤ 2 (span of deg D and of U_μ(D) = Σ_{x ∈ D(ℂ)} u_μ(x)), plus the
   normalisation constants. The prime side of the cyclotomic configuration (log|Res(Φ_d,Φ_e)|, W2) and of the elliptic torsion
   family (Λ_K, lam Prop C) is cancelled by the product formula in EVERY admissible theory; the λ-invariant (canonical) metric is only
   the one in which the remaining rank-2 piece also vanishes. bb's L2 stands (λ-invariance is a stance); the vanishing of the prime
   side is not. Scope (bb R2): "admissible" = ONE measure μ for ALL classes (per-class constants allowed); a per-class μ_D = μ + dd^c f_D
   is g_μ + f_D, a free function per class: posited (habiro §2.5, cal C′). Theorem M is for arithmetic SURFACES; E×E only via Theorem T.
2. **Fubini–Study on ℙ¹_ℤ (the baseline) is rank ONE, not two — as sq1/rr Lemma 2.4 already PROVED (Ĉ_n = φ(n)Ĥ; bb R3; §10.1):**
   new here are the value Ĉ_d·Ĉ_e = ½φ(d)φ(e) (Ô(1)² = ½ derived, §3.2) and the S¹-invariance mechanism for every rotation-invariant μ;
   the Arakelov normalisation keeps rank 1 because every torsion point sits on |q| = 1 where every S¹-invariant potential is
   constant (U_μ ∝ φ). Ô(1)²_FS = ½ re-derived (two integrals, §3.2). CERTIFIED on F1–F13 (§4, C1): rank 1 by construction, the single
   non-zero generalised eigenvalue enclosed, the K − 1 others exactly 0; the telp witness gives vᵀMv = 169889²/2 > 0 under W2's reading
   of the pairing as the R-form (vacuous pass: the positive direction is the ample class, D1 forbids removing it, and the primitive part is 0)
   and −169889²/2 < 0 under the PLAN sign (FAIL of the first gate). Same numbers on every world: the Gram consumes no Euler product.
3. **E×E, transported metrics (Theorem T, §3.3, PROVED by Fourier orthogonality):** O(Γ_α) = m_α^*O(O_E), so one metric h = h_cub e^{−f} on
   O(O_E) (Bergman of level 3, or FS through the minimal Weierstrass model) transports to all graphs; with Ĥ canonical,
   Γ̂_α·Γ̂_β·Ĥ = f̄[(Γ_α·H) + (Γ_β·H)] − δ_{αβ}(Γ_α·H)‖∂f‖². A rank-2 form (the pole plane Sym²(ℍ) when H ∈ ℍ, e.g. E×0 + 0×E; outside item 4's
   subtraction for Ĥ_pol ∋ Δ, but world-independent and killed by Lemma W either way; bb nit) plus a negative diagonal: the R-form on the primitive part is
   ‖∂f‖²·Id — "the right sign on every window of every world" with no content (task 3: the only right sign available is the identity).
4. **E/O_K torsion family with FS (C2, CERTIFIED):** U_FS(𝔞)/φ_K(𝔞) varies from 0.3578 (𝔭 | 5) to 0.9590 ((13), (21)): the second direction
   of Theorem M is non-trivial, so the Arakelov-normalised FS Gram has rank 2, signature (1,1). The identity U_FS + (3/2)Λ_K = c·φ_K + o(φ_K)
   (c ≈ 0.958; §4.3) shows the second direction is the Δ-row mirror of lam Prop D plus an equidistribution remainder: no content again.
5. **Models (§3.4, PROVED):** the λ-structure fixes the model (ψ_p: q ↦ q^p is a morphism of ℙ¹_ℤ only in the standard coordinate; the
   Néron model is unique). Blow-ups subtract PSD prime-side forms (the prime side with the sign OPPOSITE to −R's) and leave the mirror.
6. **Verdict against KT81 + S1–S4 (§6): NO.** Every K1-admissible non-λ-invariant metric (table §2) gives a world-independent Gram:
   pole plane (rank ≤ 2) or pole plane + identity. Item 4 fails (no ζ-content; Lemma W); S1 fails; S2 vacuous; item 6 / closure rule (i)
   FAILS (nothing can be failed at the Euler-product step: the Euler product is never consumed); S4 MET (both ℚ(√−5) targets fail at the
   same step, the pairing; no false pass). No metric passes ζ's windows while failing DH/EP5 at the Euler step (task 3: NO).
7. **Non-rotation-invariant metrics (the lead's advisory via rr Lemma 2.4; §10, C3 CERTIFIED).** rr 2.4 (Ĉ_n = φ(n)Ĥ for FS) is
   verified and is Theorem M with U ∝ φ. Escaping rank 1 needs a measure not rotation-invariant on |q| = 1; the K1-fixable ones are
   built from the λ-fixed point q = 1 (Haar on |q − 1| = 1; the equilibrium measure of [0, 1]); they give U_μ ∦ φ, rank EXACTLY 2,
   signature (1,1) on every window (det S > 0 certified), λ_min < 0 under both sign readings, and entries ½[φ(d)U(e) + φ(e)U(d)] of
   PRODUCT type: never a function of d/e, so no Λ(d/e) and no dilation law. The second direction carries at most Δ-row data
   (U_Γ(d) = Λ(d) exactly for d ≤ 6). Any other non-rotation-invariant measure has a free parameter: posited.
8. Cost: Arb ≈ 10 s in total (C1 0.1 s, C2 3 s with 4 workers, C3 2 s). PREREG P1–P7, C1–C3 all HELD (§7).

## 1. Inputs (md5 checked this session)

| file | md5 | read |
|---|---|---|
| sq2/RULES.md, PLAN.md, GATE_SQ2.md | eac63f88, 28d27d8d, cca31e4a | all |
| sq2/lam/MEMO.md | 73246f34 | §0, §2, §3.1, §3.3, §3.4, §3.7, §4 |
| sq2/REVIEW_SQ2_LAM.md (bb L2) | — | L2 in full |
| sq2/cal/MEMO.md | — | §7–§9 (T3, locator, calibration table) |
| twoleg/W2/witt_surface.md | 53157e30 | summary, §1, §4, §5 (5.1 the FS mirror: "Ô(1)² = ½ (BGS; UNVERIFIED value)", rank ≤ 2, mirror to 9.8e-14) |
| twoleg/W2/scripts/w2_2_harness_witt.py `arakelov_candidate` | — | the baseline: 0.5·outer(φ, φ), "world independent, rank one" |
| sq1/telp/MEMO.md; out/t3_instance.json | — ; 0f29d947 (telp §3) | §0–§5; v, vᵀGv = 48780587.11814084041880419 |
| sq1/habiro/MEMO.md §0, §3, §4; scripts/arbgram.py FAMILIES | — | the 13 families, the objects, the certification recipe |
| sq1/PLAN.md §3 (KT81 items 0–8); CORE.md closure rule | 29e839d7 (cited in PLAN); ab5b4e7c | items 4 (D1: "not the ample class"), 6 |
| Yuan–Zhang 1304.3538 Ex 1.4(3) / Thm 1.3; Faltings–Hriljac; Arakelov's admissible theory; Moret-Bailly's uniqueness of cubical metrics | CITED-RECORD through lam §3.3/§3.4 and cm Thm B; the admissible theory and Moret-Bailly are FROM MEMORY (never load-bearing: §3.1 is proved here from potential theory) | — |

## 2. The metric table (task 1): what fixes each, λ-invariant or not, Gram rank, prime content

K1 = "fixed by the geometry without reference to R or zeros": determined by the scheme, its λ-structure, its integral model and a
projective/analytic structure, up to a FINITE ambiguity (units, conjugates) and at most an overall scale that moves only a constant.
"Posited" = a free real function or a free real number beyond that.

| variety / configuration | metric | what fixes it | λ-invariant? | arithmetic Gram (theorem) | prime content |
|---|---|---|---|---|---|
| ℙ¹_ℤ, C_d | Weil-height = canonical for x ↦ x^p (curvature = Haar on \|q\| = 1 = Chinburg–Rumely capacity of the circle, FROM MEMORY) | the λ-structure (Tate limit) | YES | 0 (+ constants in the a(1) direction) | none: fin +L, arch −L (W2 §5.1) |
| ℙ¹_ℤ, C_d | **Fubini–Study** on O(1) | the model's coordinates (ℤ² with its standard basis; the U(2)-invariant form is unique up to a scale that moves only Ô(1)²) | NO | ½φ(d)φ(e): rank 1 (§3.2; Arakelov normalisation keeps rank 1) | none: mirror cancels it |
| ℙ¹_ℤ, C_d | Bergman of level n w.r.t. any S¹-invariant measure (FS volume; Haar on the circle; Lebesgue on the disc) | the measure and n (discrete); Bergman w.r.t. Haar on the circle has K_n ≡ n + 1 on \|q\| = 1 | NO (except the circle limit) | rank ≤ 2 with U ∝ φ ⇒ rank 1 + constants (Theorem M + S¹-invariance) | none |
| ℙ¹_ℤ, C_d | admissible for the K1-fixable non-S¹-invariant μ: Haar on \|q − 1\| = 1 (centred at Δ through 0); equilibrium measure of [0,1] (= of [1,∞] by q ↦ 1/q) | the λ-fixed points {0, 1 = Δ, ∞} and the circle; no free radius or point | NO | rank EXACTLY 2, signature (1,1) on every window (Theorem M + C3 CERTIFIED); entries of product type, no d/e dependence | at most the Δ-row Λ(d) in U (U_Γ(d) = Λ(d) for d ≤ 6) |
| ℙ¹_ℤ, C_d | δ_1 (Dirac at Δ) | the λ-fixed point | NO | NOT admissible for the configuration (C_1 = {1} lies on the support); on d, e ≥ 2 it would give U = Λ(d) exactly, the Δ-row with the mirror sign | Δ-row only |
| ℙ¹_ℤ, C_d | admissible for any other non-S¹-invariant μ | μ is a free function (or a free radius/point): POSITED | NO | rank ≤ 2 (Theorem M), signature (1,1) when U_μ ∦ φ | none off the pole plane |
| ℙ¹_ℤ | other polarisations | none exist (Pic ℙ¹_ℤ = ℤ) | — | — | — |
| ℙ¹_ℚ | other integral models | the λ-structure forces the standard ℙ¹_ℤ (§3.4); PGL₂(ℚ)-elementary transforms are a free parameter (posited); blow-ups at torsion collisions are λ-stable only for the full tower | — | blow-ups: Gram − Σ_x m_x(d)m_x(e) log N(x) (PSD subtracted; wrong sign vs −R; diagonal diverges with the level) | the prime side with the sign opposite to −R's |
| E/O_K, T_𝔞 | Arakelov (flat μ) = Néron = cubical = Zhang admissible (good reduction) | the group structure | YES | Ô²φ_K(𝔞)φ_K(𝔟): rank 1 (lam Prop D) | none: fin +Λ_K, arch −Λ_K |
| E/O_K, T_𝔞 | **FS through the minimal Weierstrass model** (ι^*Ô_{ℙ²}(1)_FS on O(3O)) | the minimal model (up to units) | NO | class normalisation: (φ_Kφ_K/9)(ι^*Ô(1))², rank 1; Arakelov normalisation: rank 2, signature (1,1) (Theorem M; U_FS ∦ φ_K CERTIFIED, §4.3) | none (the second direction is the Δ-row mirror + equidistribution remainder) |
| E/O_K, T_𝔞 | Bergman of level n w.r.t. (cubical, Haar) | n (discrete); n → ∞ returns the cubical metric (Tian/Bouche, FROM MEMORY) | NO | rank ≤ 2 (Theorem M) | none |
| E/O_K | Zhang's admissible pairing at bad fibres (metrized reduction graph) | the Néron model | finite-place datum | vertical corrections: rank ≤ 1 + (bad components) (lam Prop D) | none |
| E/O_K | Faltings metric on ω_E | the Hodge structure (a metric on the base's line bundle) | it is the cubical structure's own | enters only through the constant Ô² = −d̂eg ω̂ | none |
| E×E, Γ_α | cubical / canonical, any canonical Ĥ | the group structure | YES | 0 (cm Thm B, YZ Ex 1.4(3)) | none |
| E×E, Γ_α | **transported**: m_α^*h, h on O(O_E) (Bergman_3 or FS/3 via Weierstrass), Ĥ canonical | h (fixed as in the E rows) | NO | f̄[(Γ_α·H)+(Γ_β·H)] − δ_{αβ}(Γ_α·H)‖∂f‖² (Theorem T) | none: pole plane + identity |
| E×E, Γ_α | transported, Ĥ also non-canonical (FS–Segre) | as above + the Segre basis (units) | NO | + f̄_H·N(α−β) (the geometric Gram, Hecke-only, lam Prop A) + bounded-rank terms + a trace term of super-polynomial decay in N(α−β) (§3.3 remark) | Hecke content on the primitive part at most (ζ_K-blind, lam A(d)) |
| E×E, Γ_α + Γ_{−α} | FS via the Segre–Weierstrass embedding | the minimal model (units) | NO | Γ_α + Γ_{−α} = div(x(αP) − x(Q)) + 2E[α]×E + 2E×O ≡ pole plane; rank ≤ 2 | none |
| E×E, Γ_α | any other f_α (a function per class) | POSITED (cal Thm C′) | NO | arbitrary | arbitrary (fitted) |

Reading of the table: no K1-admissible non-λ-invariant metric carries the prime side off the pole plane. Every row with a
non-zero Gram is "pole plane", "pole plane + identity" or "pole plane + a decaying remainder". The lead's prior for this track
(a natural non-λ-invariant metric might break the mirror) is refuted at theorem level: the mirror is admissibility + product formula.

## 3. Theorems

### 3.1 Theorem M (metric change is rank ≤ 2 on an arithmetic surface; PROVED)
Scope (bb R2). "Admissible" means ONE probability measure μ on X(ℂ) for ALL classes, with per-class constants allowed (they add
r⊗deg + deg⊗r: span {deg, U + r}, still rank ≤ 2). A per-class measure μ_D = μ + dd^c f_D is the same as g_μ + f_D: the non-admissible
freedom of (d) below, a free function per class, posited. The theorem is for arithmetic SURFACES; E×E is covered only by Theorem T
(transported metrics, Ĥ canonical); the non-canonical-Ĥ remark in §3.3 is a structure statement whose decay rate is a SKETCH. The
singular (Weil-height) case uses the explicit Green's function (§9).
Setting. X/O_K an arithmetic surface, X(ℂ) the disjoint union of compact Riemann surfaces; an admissible theory is a choice of a
probability measure μ on each component and the Green's function g_μ(x,y), symmetric, dd^c_y g_μ(x,·) = μ − δ_x, ∫ g_μ(x,y) dμ(y) = 0
(Arakelov's normalisation; any other normalisation differs by a constant per divisor, the a(1) direction). For horizontal
divisors D, D′ without common component, (D̂·D̂′)_μ = (D·D′)_fin + Σ_{x ∈ D(ℂ)} Σ_{y ∈ D′(ℂ)} g_μ(x,y) (the normalisation ½ or [K:ℚ]
factors are immaterial below); for D = D′ the diagonal terms are the regularised values (the metric on the normal bundle).
Claim. For two admissible theories μ, ν there are a continuous function u (smooth if μ, ν are) and a constant c with
   g_μ(x,y) = g_ν(x,y) + u(x) + u(y) + c, dd^c u = μ − ν,
hence (D̂·D̂′)_μ − (D̂·D̂′)_ν = deg D′·U(D) + deg D·U(D′) + c·deg D·deg D′, U(D) := Σ_{x ∈ D(ℂ)} u(x): a form of rank ≤ 2 in (D, D′),
spanned by the vectors deg and U, and the same formula on the diagonal.
Proof. Let u solve dd^c u = μ − ν (both have mass 1 on each component; u is unique up to a constant per component). Put
h(x,y) := g_μ(x,y) − g_ν(x,y) − u(x) − u(y). Then dd^c_y h(x,·) = (μ − δ_x) − (ν − δ_x) − (μ − ν) = 0, so h(x,·) is harmonic on a
compact Riemann surface, hence constant in y; by symmetry constant in x; so h ≡ c. The intersection formula is linear in g. ∎
Consequences. (a) On ℙ¹_ℤ with the canonical theory (Haar on |q| = 1: g_can(x,y) = −log|x − y| + log⁺|x| + log⁺|y| in the affine
coordinate), the Gram of the C_d is 0 (W2 §5.1: fin +log|Res|, arch −log|Res|, heights of roots of unity 0), so EVERY admissible
Gram is G_μ(d,e) = ½[φ(d)U_μ(e) + φ(e)U_μ(d)] + c φ(d)φ(e), rank ≤ 2. For S¹-invariant μ, u is a function of |z| alone and
u(ζ) = u(1) for every root of unity: U_μ = u(1)·φ, rank 1. (b) On E/O_K with the flat theory the torsion Gram is Ô²φ_Kφ_K (lam
Prop D); every admissible Gram is that plus the rank-2 form: rank ≤ 2 (+ bad components). (c) The prime side (lengths at the
finite places) never enters the difference: it is cancelled in every admissible theory by the same archimedean term
−Σ_{ζ∈C_e} log|Φ_d(ζ)| = −log|Res(Φ_d,Φ_e)| (product formula; Res(Φ_d,Φ_e) = ±∏_{Φ_e(ζ)=0}Φ_d(ζ), Φ_e monic), resp. its elliptic
twin (lam Prop D's corollary). λ-invariance is therefore sufficient but not necessary for the vanishing of the prime side; it is
exactly the condition that the rank-2 remainder vanishes too. (d) The only non-admissible freedom is g = g_μ + f_D with f_D a smooth
function per class (the Gillet–Soulé Ã⁰-direction): every entry Σ_{y∈D′} f_D(y) is then a free parameter — habiro's R2 and cal's C′.

### 3.2 Fubini–Study on ℙ¹_ℤ: Ĉ_d·Ĉ_e = ½φ(d)φ(e) (PROVED; re-derivation of Ô(1)²_FS = ½)
Class normalisation: Ĉ_d := ĉ₁(O(φ(d)), ‖·‖_FS; Φ_d^hom) = φ(d)·ĉ₁(Ô(1)_FS) in ĈH¹(ℙ¹_ℤ) (the class of a hermitian line bundle does
not depend on the section), so the Gram is φ(d)φ(e)·Ô(1)². Value: with s = Φ_e^hom a section of M̄ = Ô(φ(e)) and L̄ = Ô(φ(d)),
ĉ₁(L̄)·ĉ₁(M̄) = d̂eg(L̄|_{div s}) − ∫ log‖s‖_M c₁(L̄). First term: (C_d·C_e)_fin − Σ_{ζ∈C_e} log‖Φ_d^hom(ζ)‖_FS = log|Res| − log|Res|
+ φ(d)Σ_{ζ∈C_e} ½log(1 + |ζ|²) = φ(d)φ(e)·½log 2. Second term: −φ(d)∫[log|Φ_e(z)| − (φ(e)/2) log(1+|z|²)] ω_FS with
∫ log|z − a| ω_FS = ½log(1 + |a|²) (mean value on circles: ∫₁^∞ log r·2r dr/(1+r²)² = ½∫₁^∞ log u du/(1+u)² = ½log 2 for |a| = 1;
general a by the same computation) and ∫ log(1+|z|²) ω_FS = ∫₀^∞ log(1+u) du/(1+u)² = 1: second term = −φ(d)φ(e)(½log 2 − ½).
Total ½φ(d)φ(e). ∎ (Agrees with BGS's h(ℙ¹) = ½, which W2 cited as UNVERIFIED; now PROVED here.) Credit (bb R3): rank 1 itself is
sq1/rr Lemma 2.4 (Ĉ_n = φ(n)Ĥ, Ĥ = ∞̂ + a(log 2), in the Arakelov normalisation; bb REVIEW_SQ1_RR checked it); new here are the
value ½, the Arakelov-vs-class reconciliation (§10.1) and the mechanism for every rotation-invariant μ. Arakelov normalisation: the constant
per divisor is c_d = −∫ log‖Φ_d^hom‖² ω_FS = −2φ(d)(½log 2 − ½) ∝ φ(d): rank 1 is kept (every normalisation natural on ℙ¹_ℤ is
S¹-invariant). So W2's "rank ≤ 2" is rank 1 for FS; the second dimension of ĈH¹_Ar ⊗ ℝ is never reached by the C_d.

### 3.3 Theorem T (E×E, transported metrics; PROVED)
Setting. E/O_K CM, m_α: E×E → E, (x,y) ↦ αx − y, a surjective homomorphism with kernel Γ_α, so O(Γ_α) = m_α^*O(O_E) canonically. Let
h = h_cub·e^{−f} be a metric on O(O_E) (f smooth; e.g. the Bergman metric of O(3O) w.r.t. (cubical, Haar) divided by 3, or FS via
(1 : x : y) of the minimal model divided by 3), and give O(Γ_α) the metric m_α^*h, i.e. L̄_α = L̄_α^can + a(f∘m_α). Let Ĥ be canonical.
Claim. L̄_α·L̄_β·Ĥ = f̄·[(Γ_α·H) + (Γ_β·H)] − δ_{αβ}·(Γ_α·H)·‖∂f‖², with f̄ = ∫_E f dμ_Haar and ‖∂f‖² := −∫_E f dd^c f ≥ 0.
Proof. Expand: can·can·Ĥ = 0 (cm Thm B); a(f∘m_α)·L̄^can_β·Ĥ = ∫ (f∘m_α) ω_β ∧ ω_H with ω_β, ω_H translation-invariant, so ω_β∧ω_H =
(Γ_β·H)·vol and ∫(f∘m_α) vol = f̄ (a surjective homomorphism pushes Haar to Haar); symmetric term likewise; a(f∘m_α)·a(f∘m_β)·Ĥ =
∫ (f∘m_α)·dd^c(f∘m_β) ∧ ω_H. Write f = Σ_λ f̂(λ)χ_λ over the characters of E(ℂ); χ_λ∘m_α(x,y) = χ_{λ∘α}(x)χ_{−λ}(y) and
dd^c(χ_μ∘m_β) = (χ_μ∘m_β)·η_μ with η_μ an invariant (1,1)-form. The integral of (χ_λ∘m_α)(χ_μ∘m_β)·η_μ∧ω_H vanishes unless
λ∘α + μ∘β = 0 and λ + μ = 0, i.e. μ = −λ and λ∘(α − β) = 0; for α ≠ β, α − β is an isogeny, so λ = 0 and the term is f̂(0)·dd^c-mean = 0.
For α = β: ∫ (f∘m_α) m_α^*(dd^c f) ∧ ω_H = ∫_E f dd^c f·(m_α)_*ω_H = (Γ_α·H)·∫_E f dd^c f (fibre integration; the fibres are translates of
Γ_α). ∎
Reading. In the Weil normalisation (divide by (Γ_α·H)^{1/2}(Γ_β·H)^{1/2}) the pairing is P = f̄(a_α + a_β)/√(a_αa_β) − ‖∂f‖²·δ_{αβ}: a
rank-2 form (the pole plane Sym²(ℍ) exactly when H's geometric class lies in ℍ, e.g. E×0 + 0×E; for Ĥ_pol with Δ in it the form is
rank 2 outside item 4's permitted subtraction — still world-independent and still killed by Lemma W; bb nit) plus a negative identity. Its R-form −P on the primitive part is +‖∂f‖²·Id: positive on every window of every
world. This is the only "right sign" this track found, and it has no content: no off-diagonal entry, no prime, no limit other than the
identity. Remark (Ĥ non-canonical, Ĥ = Ĥ^can + a(f_H)): the extra terms are a(f_H)·L̄^can_α·L̄^can_β = f̄_H·N(α−β) (the geometric Gram,
rank 4, Hecke-only primitive part, lam Prop A), terms of rank ≤ 8, and ∫ f_H·m_α^*ν ∧ m_β^*ν with ν = dd^c f = ∫ f_H·Φ_{αβ}^*(ν⊠ν),
Φ_{αβ} = (m_α, m_β) an isogeny of degree N(α − β): by Fourier analysis the characters surviving are those trivial on ker Φ_{αβ}, a
sublattice of index N(α−β), so the term is (mean of f_H)·(ν⊠ν-mass) + O(sup_{|λ| ≫ N(α−β)^{1/2}} |f̂_H(λ)|): for real-analytic f_H
(FS–Segre: log of a sum of |θ|²) super-polynomially small in N(α−β). No Λ_K anywhere. LABEL: the structure (which characters survive)
is PROVED; the decay rate is a SKETCH (bb R2); this case is outside Theorem M/T's scope and stays open as such (§9).

### 3.4 Models (PROVED, elementary)
(a) ψ_p: (x : y) ↦ (x^p : y^p) is a morphism of ℙ¹_ℤ. In the coordinate q′ = q/p (an elementary transform at the point q = ∞ of the
fibre over p) it reads (x : y) ↦ (p^{p−1}x^p : y^p), undefined at (1 : 0) mod p: not a morphism. The λ-structure thus selects the
standard model among the PGL₂(ℚ)-orbit of minimal models of ℙ¹_ℚ (genus 0 has no unique minimal model); any other is a free
parameter that moves the finite intersection numbers of the C_d in both directions (posited). For E the Néron model is unique.
(b) Blow-up π: X′ → X at a closed point x, E_x ≅ ℙ¹_{k(x)}, E_x² = −log N(x), strict transforms C̃ = π^*C − m_x(C)E_x (m_x = 1 for the
regular curves C_d through x): C̃_d·C̃_e = C_d·C_e − m_x(d)m_x(e) log N(x), archimedean part unchanged. Iterating until the C_d (d ≤ N)
are disjoint gives Gram_N = (rank ≤ 2 admissible part) − L_N with L_N the level-N length matrix (off-diagonal the Habiro lengths,
diagonal the total separation cost along C_d, growing with N). The prime side now appears with the sign OPPOSITE to −R's (−R has
+Λ in its finite part, KT81 item 4), Hodge index is trivially satisfied (−L_N is NSD, Laplacian-type), and the diagonal diverges:
no pointwise limit. The full tower of blow-ups is λ-stable (non-noetherian, item 2's allowance) and changes nothing above.

## 4. Certified Gram table (task 2)

### 4.1 C1: the FS cyclotomic window Gram on sq1/habiro's families (scripts/c1_fs_cyclotomic.py f1ae0ab3 → out/c1_fs_cyclotomic.json f857b971)
Two forms per family (PREREG C1): M^W2_ij = ½φ(n_i)φ(n_j) (the record's baseline, exact rationals) and M^sm_ij = πs²e^{s²/4}e^{−s²γ²}
e^{−iγ(log n_i − log n_j)}(φ(n_i)/√n_i)(φ(n_j)/√n_j) (the Weil-normalised classes e_n = n^{−1/2}C_n smeared through ell_i(−i/2)). Both
are w wᴴ by construction: rank exactly 1; the unique non-zero generalised eigenvalue of (M, G) is wᴴG^{−1}w (ball via acb_mat.solve,
prec 128); the other K − 1 are exactly 0. Float eigh of the midpoints agrees (COMPUTED column). Every entry is world-independent.

| family (labels, s, γ) | K | λ ≠ 0 of (M^W2, G) | λ ≠ 0 of (M^sm, G) | zero eigenvalues | inertia of M (+,0,−) | inertia of −M (PLAN sign) |
|---|---|---|---|---|---|---|
| F1 {1..12}, 1/25, 0 | 12 | 1491.0039382 | 1.9176812743 | 11 | (1,11,0) | (0,11,1) |
| F2 3-smooth ≤ 72, 1/20, 0 | 18 | 14156.678772 | 5.7711909050 | 17 | (1,17,0) | (0,17,1) |
| F3 {1..24}, 1/40, 0 | 24 | 19533.645151 | 4.8453839152 | 23 | (1,23,0) | (0,23,1) |
| F4 {1..6}, 1/10, 0 | 6 | 63.325287178 | 1.0906713818 | 5 | (1,5,0) | (0,5,1) |
| F5 {1..12}, 1/20, 0 | 12 | 1160.9681724 | 2.3242146892 | 11 | (1,11,0) | (0,11,1) |
| F7 {1..48}, 1/80, 0 | 48 | 325933.47327 | 10.009054679 | 47 | (1,47,0) | (0,47,1) |
| F8 {1}, 1/25, 0 | 1 | 7.0523697943 | 0.0709265189 | 0 | (1,0,0) | (0,0,1) |
| F9 {1,2}, 1/25, 0 | 2 | 14.104739588 | 0.1063897784 | 1 | (1,1,0) | (0,1,1) |
| F10 {1..4}, 1/25, 0 | 4 | 70.523561363 | 0.2718845928 | 3 | (1,3,0) | (0,3,1) |
| F11 {1..7}, 1/25, 0 | 7 | 460.86730693 | 0.9035595879 | 6 | (1,6,0) | (0,6,1) |
| F12 {1..48}, 1/80, 85.699 | 48 | 325933.47327 | 4.9478521882 | 47 | (1,47,0) | (0,47,1) |
| F13 {1..48}, 1/80, 15.668 | 48 | 325933.47327 | 9.5890220094 | 47 | (1,47,0) | (0,47,1) |

(Eigenvalue balls have radius < 1e-20 at the printed precision; full endpoints in the json.) Columns for ζ, χ₅, DH, EP5, W, W_T are
IDENTICAL to the above (no world enters): reported once. λ_min(M, G) = 0 on every family with K ≥ 2 — the primitive part is 0.

### 4.2 The first gate (telp's witness v on F1)
Σ_i v_i φ(n_i) = 169889 (exact). vᵀM^W2 v = 169889²/2 = 28862272321/2 = 1.4431136160e10 (exact); vᵀM^sm v ∈ [7034817.29296701255, same]
(ball radius < 1e-14); vᵀGv = 48780587.1181408404 (= telp's value to all digits); Rayleigh quotients 295.8377 (W2) and 0.1442135 (sm).
- Under W2's reading (the pairing itself as the R-form; W2 §4.3 "Arakelov q-surface (FS)", G1 PASS): vᵀMv > 0: the gate is passed,
  VACUOUSLY: M is PSD of rank 1, its positive direction is the ample class φ(n)/√n·(smearing), which D1 forbids removing, and the
  primitive part is identically 0 (no sign to transfer).
- Under the PLAN §0 sign (pairing → −R, R-form = −P): vᵀ(−M)v = −1.4431e10 (W2) / −7.0348e6 (sm) < 0: the gate FAILS, in the
  ample direction only. Either way the window sees no ζ-content and λ_min on the primitive part is 0.

### 4.3 C2: the FS second direction on E/ℤ[i] torsion (scripts/c2_fs_torsion_E.py 4170e3b9 → out/c2_fs_torsion_E.json c8669e82; c2b_mirror_column.py a4149499 → out/c2b_mirror_column.txt bcaaf24d)
E: y² = x³ − x; primitive division polynomials in x from the F_n recursion (exact fmpz_poly; Ψ_m = ∏_{d|m}F_d^{μ(m/d)} for inert
labels, degrees 4, 24, 36, 60, 192, 324, 480 = φ_K((m))/2 as predicted); split primes p = a² + b² via gcd(F_p, num(X_a(x) − X_b(−x)))
(for p = 5 this gcd is 5x⁴ − 2x² + 1 = ((1+2i)x² − 1)((1−2i)x² − 1), hand-checked; degrees 4 | 8 and 12 | 72 for p = 5, 13 as predicted,
PREREG_AMEND A1). Roots: acb_poly.roots (tol 2^−100), radii ≤ 1e-33; U_FS(𝔞) = Σ_{x-roots} log(1 + |x|² + |x³ − x|) (two points per
root), CERTIFIED to ≥ 11 digits. 4 workers, 3 s.

| 𝔞 | φ_K(𝔞) | U_FS(𝔞)/φ_K(𝔞) (CERTIFIED) | Λ_K(𝔞) | (U_FS + (3/2)Λ_K)/φ_K |
|---|---|---|---|---|
| 𝔭 ∣ 5 (each) | 4 | 0.357785221766 | log 5 | 0.9613244389 |
| (3) | 8 | 0.513610443582 | 2 log 3 | 0.9255900518 |
| 𝔭 ∣ 13 (each) | 12 | 0.630185723251 | log 13 | 0.9508043929 |
| (5) | 16 | 0.951676806411 | 0 | 0.9516768064 |
| (7) | 48 | 0.835012642807 | 2 log 7 | 0.9566320271 |
| (9) | 72 | 0.915063534204 | 2 log 3 | 0.9608390462 |
| (11) | 120 | 0.897706861696 | 2 log 11 | 0.9576542435 |
| (13) | 144 | 0.959021983167 | 0 | 0.9590219832 |
| (21) | 384 | 0.959015241147 | 0 | 0.9590152411 |
| (27) | 648 | 0.953246451830 | 2 log 3 | 0.9583326198 |
| (33) | 960 | 0.958605352714 | 0 | 0.9586053527 |

Reading. (i) U_FS/φ_K is NOT constant (0.358 … 0.959; PREREG C2 prediction HELD with margin 0.6): the FS-admissible Gram on the
torsion family, in Arakelov's normalisation, is Ô²φφ + ½(φ⊗U + U⊗φ) + cφφ with U ∦ φ: rank 2, signature (1,1) (Theorem M(b)).
(ii) The identity behind the last column (PROVED from lam Prop D + Theorem M): the FS potential relative to the flat one is
u = u₀ − (3/2)g_flat(O,·) + const with u₀ = ½log(1 + |x|² + |y|²) = −log‖1‖_{ι^*O(1)_FS} (dd^c u₀ = (3/2)(μ_FS − δ_O)), and
Σ_{P∈T_𝔞} g_flat(O,P) = φ_K(𝔞)Ô² − Λ_K(𝔞) (Prop D's row with O: (T_𝔞·O)_fin = Λ_K(𝔞) by Prop C with 𝔟 = (1)), so the proper second
direction is U_proper(𝔞) = U_FS(𝔞) + (3/2)Λ_K(𝔞) + c′φ_K(𝔞). The table shows U_FS + (3/2)Λ_K = (0.9256 … 0.9613)·φ_K, settling near
0.9586 for N𝔞 ≥ 169 (COMPUTED reading of CERTIFIED cells): the second direction is the Δ-row mirror −(3/2)Λ_K(𝔞) (the product formula
once more: ∏_{P∈T_𝔞} x(P) = ±Ψ_𝔞(0)/lc(Ψ_𝔞)) plus an equidistribution remainder tending to 0. The FS height of the torsion
multisection "sees" Λ_K(𝔞) with the mirror sign and nothing else.

## 5. Calibration (task 3; K3; closure rule (i)–(v); S4; S3; T3)

| object | how it enters a metric Gram | status | clause | what happens |
|---|---|---|---|---|
| ζ | the cyclotomic configuration (label set ℕ, lengths Λ) | DEFINED | — | Gram = pole plane; mirror cancels Λ (Theorem M) |
| ζ_K, K = ℚ(i), ℚ(√−3) | torsion family T_𝔞 / graphs Γ_α | DEFINED | (ii) | pole plane (+ identity for Theorem T): nothing to be consistent with |
| DH | no configuration, no Euler product | UNDEFINED (F6) | (i) | cannot be failed at any step: (i) FAILS |
| EP5 | DEFINED via ℚ(√−5), E/H with CM by ℤ[√−5], End(E)-labels (principal 𝔞) | DEFINED (S4) | (i), (iv) | Theorem M verbatim (nothing uses h_K = 1 or the λ-structure): rank ≤ 2 + bad components, prime side mirrored; fails at the PAIRING, not at the Euler step: (i) FAILS; same for all 𝔞 (ζ_{ℚ(√−5)} target): S4 MET, no false pass; the memo computes both targets identically |
| W, W_T | no configuration | UNDEFINED (F6) | (iii), (iv) | (iii) met vacuously (fails nothing), (iv) FAILS (fails nothing) |
| lifts | none | vacuous | (v) | — |

Task 3 answer: NO metric gives the right sign on ζ's windows while failing DH/EP5 at the Euler-product step. The two "right signs"
available — FS's PSD rank-1 pairing under W2's reading, and Theorem T's identity on the primitive part — are world-independent, so
they fail nothing; and under the PLAN sign the FS pairing fails the first gate in the ample direction (§4.2). Formal-mode cells (the
world's comb with the Habiro rule against ζ's mirror) were NOT computed: they would mix ζ's archimedean mirror with another object's
prime side, habiro's device P5 (pre-registered omission).
S3 (what is special to the trivial character): nothing in Theorems M, T or §3.4 uses the trivial character; the product-formula
mirror is character-blind. The trivial character enters only through the index set (ℕ, the ideal monoid) and the pole plane (the
φ-direction ↔ the poles' √n-direction, W2 §6). ζ_K's prime side sat in the finite part (lam Prop C) and is removed for every
admissible metric; so is the EP5 partial prime side on ℚ(√−5).
T3: the forms converged to are the pole plane (FS: the rank-1 form ½φφ; no limit object beyond it) and the identity (Theorem T);
neither is the norm-only restriction R_K nor the idele-class form. K1 against Γ_ℂ's kernel 2Re ψ(½ + ir): the archimedean part of
every admissible pairing at a pair of torsion multisections equals −(finite part) + (rank ≤ 2) (Theorem M(c)); a kernel Toeplitz in
log(d/e) with Weil's ψ-structure would require the values −Σ_{ζ∈C_e} log|Φ_d(ζ)| to be replaced by a smooth correction Σ_{ζ∈C_e} f_d(ζ)
fitted to R (R2-type): posited. No global transfer arises; K is fixed and nothing splits ζ_K.

## 6. Verdict against KT81 + S1–S4 (gate default NO)

- 0, 1: the objects are stated exactly and every step is PROVED here or CITED-RECORD (lam Prop C/D, cm Thm B, W2 §5.1).
- 2, 3: PASS as in W2/lam (configurations exist; λ-stable blow-up tower is non-noetherian).
- 4 (K1): FAIL. The metrics of §2 are fixed by the geometry, and precisely for that reason their Grams are the pole plane (+ identity):
  no ζ- or ζ_K-content off the pole plane (Theorem M, Theorem T, §3.4), no object converging to −R or −R_K (Lemma W: rank ≤ 2; the
  identity has full rank but the wrong limit). The ample direction cannot be subtracted (D1). Any metric with content is a free function (posited).
- 5: not reached.
- 6 (K3, closure rule): FAILS: (i) fails (DH/EP5 cannot be failed at the Euler step; EP5 is DEFINED via ℚ(√−5) and fails at the pairing),
  (iii) vacuous, (iv) fails, (v) vacuous.
- 7: nothing to collapse (no positivity with content).
- S1: FAIL (no ζ-content). S2: met vacuously (sign 0; Faltings–Hriljac on ℙ¹_ℤ and E/O_K, Yuan–Zhang Thm 1.3 on E×E; or the identity, whose
  positivity is trivial). S3: answered (§5). S4: MET (§5; both targets, same step, no false pass). T3: answered (§5).
- Early stops: none. Verdict: NO.

What this adds to the record (bb R1). Upgraded: GATE_SQ2 §2 item 2 (the mirror): "the archimedean part cancels the prime side" is a
THEOREM for every admissible metric on an arithmetic surface (Theorem M + the canonical case) and for transported metrics on E×E
(Theorem T), not a λ-invariance stance. NOT upgraded: §2 item 1's VANISHING of every arithmetic intersection of λ-eigenclasses, which
holds only for the λ-invariant (canonical) metrics (FS gives ½φφ ≠ 0; transported metrics give pole plane + identity ≠ 0): item 1's
"K1 stance" qualifier stays; what becomes metric-independent is "no prime content beyond a rank-2 form or the identity". §4 item 1
(a non-λ-invariant but geometry-fixed metric) is CLOSED for admissible metrics on arithmetic surfaces and for transported metrics on
E×E with Ĥ canonical; still open: the non-canonical-Ĥ trace term's decay (a sketch), and every non-admissible per-class free function
is posited (K1).
Proposed CORE line (bb's wording, R1): "the canonical-height mirror (cancellation of the prime side) holds for every admissible
Arakelov metric on an arithmetic surface (metric Theorem M: a metric change moves the Gram of horizontal classes by a rank-≤2 form),
not only for λ-invariant ones; FS on ℙ¹_ℤ is rank 1 (½φφ; rr Lemma 2.4); transported metrics on E×E give pole plane + identity
(Theorem T)".

## 7. PREREG scoring (3eafbf59; AMEND 42d444ec)

| # | prediction | outcome |
|---|---|---|
| P1 | Theorem M, rank ≤ 2; S¹-invariant μ ⇒ U ∝ φ | HELD (proved §3.1) |
| P2 | FS: ½φ(d)φ(e), Ô(1)² = ½ | HELD (proved §3.2) |
| P3 | Theorem T: pole plane + negative diagonal | HELD (proved §3.3) |
| P4 | models: λ fixes ℙ¹_ℤ; blow-ups subtract PSD prime forms | HELD (§3.4) |
| P5 | table rows as predicted | HELD (§2) |
| P6 | verdict NO; task 3 NO | HELD (§5–§6) |
| P7 | S4: both targets identical, fail at the pairing | HELD (§5) |
| C1 | rank 1, inertia (1,K−1,0); vᵀM^W2 v = ½(Σv_iφ(n_i))² > 0; PLAN sign < 0 | HELD on all 12 families; 169889²/2 |
| C2 | U_FS/φ_K not constant (≥ 1e-3) | HELD (range 0.358–0.959); A1's split treatment used |
| C3 (A2) | U_Γ ≥ Λ, U_Γ and U_seg ∦ φ (≥ 0.1 variation); F1 Grams inertia (1,10,1), λ_min < 0 for both c; no d/e dependence | HELD (U_Γ/φ 0.24–0.39 for d ≥ 7, U_seg/φ 1.32–1.76; all four Grams (1,10,1)); the equality set U_Γ = Λ is d ∈ {2,…,6} (A2 guessed {3,4,6}: wrong guess, no bearing) |

## 8. Files, md5s, cost

| file | md5 | role |
|---|---|---|
| PREREG.md | 3eafbf59 | pre-registration (unchanged) |
| PREREG_AMEND.md | 17fb998a | A1: split-prime labels for C2; A2: C3 pre-registration |
| scripts/c1_fs_cyclotomic.py | f1ae0ab3 | C1 (Arb, prec 128) |
| scripts/c2_fs_torsion_E.py | 4170e3b9 | C2 (division polynomials, Arb roots, 4 workers) |
| scripts/c2b_mirror_column.py | a4149499 | the (U + 3/2 Λ_K)/φ_K column |
| scripts/c3_nonrotational.py | 0efd40a9 | C3: non-rotation-invariant measures (Arb, exact 2×2 reduction) |
| out/c3_nonrotational.json | 4a097ec4 | C3 results |
| MEMO_pre_addendum_7931d89d.md | 7931d89d | v1 (pre-edit copy) |
| MEMO_pre_bb_3d6ecce3.md | 3d6ecce3 | v2 (pre-edit copy before bb R1–R3 + nit) |
| sq2/REVIEW_SQ2_METRIC.md | 7bbdeff9 | bb review: NO CONFIRMED |
| out/c1_fs_cyclotomic.json | f857b971 | C1 results (balls as decimal endpoints) |
| out/c2_fs_torsion_E.json | c8669e82 | C2 results |
| out/c2b_mirror_column.txt | bcaaf24d | mirror column |
| out/c2_run.log | 90d26374 | C2 run log (DONE file out/c2.DONE) |

Cost: C1 0.1 s; C2 3 s wall on 4 workers; total Arb < 10 s. No Lean (nothing here needs a kernel: the certified cells are rank-1 forms
whose structure is exact, and C2's role is to exhibit a direction, not a sign). No subagents; no git; research-main untouched.

## 9. Honest limits

- Theorem M is proved for smooth μ, ν; for the Weil-height (Haar-on-the-circle) theory the explicit Green's function was used
  (continuous potential u = ½log(1+|z|²) − log⁺|z| on ℙ¹); the general singular case is classical potential theory, not re-proved here.
- Theorem T's remark on a non-canonical Ĥ gives the structure (geometric Gram + bounded rank + a trace term) with the decay rate of the
  trace term as a sketch; a certified table was not computed (no sign question depends on it: its primitive content is at most Hecke).
- C2 exhibits the second direction with certified cells; the Arakelov-normalised FS Gram's entries themselves (which need Ô² and the
  per-divisor constants) were not assembled — Theorem M gives their shape, and no entry carries prime content by §3.1(c).
- "Natural" is a judgement; the table lists every metric the lead named and the ones the record uses. A metric outside admissible,
  transported or FS/Bergman classes would have to be shown to be fixed by the geometry before Theorem M/T are even needed.

## 10. Addendum (v2): non-rotation-invariant admissible metrics (the lead's advisory on sq1/rr Lemma 2.4; PREREG_AMEND A2; C3)

### 10.1 rr Lemma 2.4 verified
sq1/rr/MEMO.md d91281d9 §2.2 Lemma 2.4 (PROVED there, CERTIFIED at sample points): with the FS-admissible Green's function
g(w,z) = −log(|z−w|²/((1+|z|²)(1+|w|²))) − 1, Ĉ_n − φ(n)∞̂ − d̂iv(Φ_n) = a(φ(n) log 2), because 1 + |ζ|² = 2 on the circle; so
Ĉ_n = φ(n)Ĥ, Ĥ = ∞̂ + a(log 2), rank 1. This is Theorem M(a) with U ∝ φ (rotation invariance), in rr's Arakelov normalisation.
Constants reconcile: ∞̂² = ½·lim_{z→∞}[g(∞,z) + log|1/z|²] = −½ and a(log 2)·∞̂ = ½log 2, so Ĥ² = log 2 − ½ = 0.1931; my class
normalisation (§3.2) gives ½, and the two differ by the per-divisor constant c_d = −∫log‖Φ_d^hom‖²_FS ω_FS = φ(d)(log 2 − 1), i.e. by
φ(d)φ(e)(log 2 − 1) on the Gram: ½ + log 2 − 1 = log 2 − ½ ✓. (Both are rank 1; the a(1) direction is proportional to φ in every
S¹-invariant normalisation.) The advisory's sketch is correct as far as it goes: rotation invariance forces U ∝ φ, hence rank 1.

### 10.2 What a non-rotation-invariant metric can and cannot do (Theorem M, restated for this case; PROVED)
For ANY admissible μ, G_μ(d,e) = ½[φ(d)U_μ(e) + φ(e)U_μ(d)] + c φ(d)φ(e), U_μ(d) = Σ_{ζ∈C_d} u_μ(ζ), dd^c u_μ = μ − μ_Haar(|q|=1). Hence:
(i) rank ≤ 2, = 2 iff U_μ ∦ φ, and then the signature is (1,1) on every window for every c: in the span of the functionals p = φ·x,
q = U·x the form is p(q + (c/2)p), a product of two independent linear forms; (ii) the entries are of PRODUCT type in (d, e): no entry
is a function of d/e, so the dilation law fails, Λ(d/e) never appears, and the prime side stays mirrored (Theorem M(c)); (iii) the
second direction U_μ is a sum over C_d of one fixed potential: by the product formula it is log|Res(Φ_d, P_μ)|-type data (Δ-row data,
e.g. U(d) = Λ(d) = log|Φ_d(1)| when the potential is log|z − 1|), never pair data. So escaping rank 1 is possible (rank 2) but
escaping the pole plane is not, for any admissible metric whatsoever. This sharpens the advisory: the non-rotation-invariant metrics
are not where an escape lives; they are where the second pole-plane direction lives.

### 10.3 Which non-rotation-invariant measures are K1-fixable (classification)
The λ-structure distinguishes on ℙ¹(ℂ) exactly: the fixed points 0, ∞ (of every ψ_p) and q = 1 (ψ_p(1) = 1: the diagonal Δ = C_1,
Scholze's/W2's completion point), the circle |q| = 1 (the torsion closure) and the involution q ↦ 1/q (the Chebyshev quotient).
Rotation-invariant measures come from {0, ∞, circle}. A non-rotation-invariant measure fixed without a free parameter must use q = 1:
(a) δ_1: NOT admissible for the configuration (C_1 sits on the support; the pairing with the Δ-row is infinite); on d, e ≥ 2 it would give
U(d) = Σ_{ζ∈C_d} log|1 − ζ| = Λ(d) exactly — the Δ-row with the mirror sign and nothing else;
(b) Γ := Haar on |q − 1| = 1 (the circle centred at Δ through 0 and the primitive 6th roots): u(ζ) = log⁺|1 − ζ| on |ζ| = 1;
(c) the equilibrium (arcsine) measure of the segment [0, 1] between the fixed points 0 and Δ (= that of [1, ∞] under q ↦ 1/q):
u(ζ) = log|2ζ − 1 + 2√(ζ² − ζ)|_{≥1} + const;
(d) anything else (a circle |q − 1| = r, a point other than 0, 1, ∞, a non-symmetric smooth density) carries a free radius, point or
function: POSITED (K1). (The real circle ℝ ∪ ∞ through 0, 1, ∞ has no canonical probability measure on the sphere without a further choice.)

### 10.4 C3 (scripts/c3_nonrotational.py 0efd40a9 → out/c3_nonrotational.json 4a097ec4; Arb prec 128, 2 s)
U_Γ(d) = Σ_{ζ∈C_d, |1−ζ|>1} log|1 − ζ| (|1 − ζ_d^k| = 2 sin(πk/d), exact balls) and U_seg(d) for d ≤ 48; then on F1 (labels 1..12, s = 1/25)
the window Gram M = ½(φUᵀ + Uφᵀ) + cφφᵀ (W2 reading, entries at the bump centres) for c ∈ {0, ½}. Rank 2 by construction; the two
non-zero generalised eigenvalues of (M, G) are those of B·S, S = WᵀG⁻¹W (W = [φ, U]), B = [[c, ½],[½, 0]]; det S > 0 CERTIFIED ⇒ det(BS) < 0
⇒ signature (1,1); eigenvalues from the 2×2 characteristic polynomial (balls). (Cross-check: the first run used acb_mat.eig with
multiple=True on the full 12×12 pencil and gave the same λ_min = −12.47114933852974 and λ_max = 1045.480933019012 for Γ, c = 0.)

| d | φ(d) | Λ(d) | U_Γ(d) | U_Γ/φ | U_seg(d) | U_seg/φ |
|---|---|---|---|---|---|---|
| 2 | 1 | log 2 | 0.6931471806 (= Λ) | 0.693 | 1.762747174 | 1.763 |
| 3 | 2 | log 3 | 1.098612289 (= Λ) | 0.549 | 3.325771782 | 1.663 |
| 5 | 4 | log 5 | 1.609437912 (= Λ) | 0.402 | 6.280697908 | 1.570 |
| 6 | 2 | 0 | 0 (= Λ) | 0 | 2.633915794 | 1.317 |
| 7 | 6 | log 7 = 1.9459 | 2.229573114 | 0.372 | 9.152055001 | 1.525 |
| 8 | 4 | log 2 | 1.227947177 | 0.307 | 5.753524048 | 1.438 |
| 10 | 4 | 0 | 0.9624236501 | 0.241 | 5.356393459 | 1.339 |
| 12 | 4 | 0 | 1.316957897 | 0.329 | 5.432750139 | 1.358 |
| 24 | 8 | 0 | 2.686068370 | 0.336 | 11.00516327 | 1.376 |
| 48 | 16 | 0 | 5.196964277 | 0.325 | 22.11836275 | 1.382 |

(Full table d ≤ 48 in the json.) U_Γ(d) = Λ(d) exactly for d ∈ {2, …, 6} (all primitive roots have |1 − ζ| = 2 sin(πk/d) ≥ 1 iff d ≤ 6) and
U_Γ(d) > Λ(d) for d ≥ 7; U_Γ/φ ranges over 0.24–0.39 (d ≥ 7) and U_seg/φ over 1.32–1.76: neither is proportional to φ.

| F1 window Gram | inertia (+,0,−) | λ_min | λ_max | vᵀMv (telp v) | Rayleigh |
|---|---|---|---|---|---|
| Γ, c = 0 | (1, 10, 1) | −12.4711493385297 | 1045.48093301901 | +8.37646757112512e9 | 171.717 |
| Γ, c = ½ | (1, 10, 1) | −5.15519101131175 | 2529.16891297649 | +2.28076037316251e10 | 467.555 |
| [0,1], c = 0 | (1, 10, 1) | −8.14935788577936 | 4415.44554984039 | +4.17935104188112e10 | 856.765 |
| [0,1], c = ½ | (1, 10, 1) | −6.09428224082790 | 5904.39441248013 | +5.62246465793112e10 | 1152.60 |

(λ endpoints certified to ≥ 30 digits; vᵀMv balls of radius < 1e-9.) Under both sign readings every one of these Grams FAILS positivity
(λ_min < 0 for M, λ_max > 0 for −M); the witness v has a large component along the positive pole direction (vᵀMv > 0) but the form is
indefinite on span{φ, U} and identically 0 on its complement: no sign on the primitive part, no ζ-content, world-independent.

### 10.5 Consequence for the record
The open item "a non-λ-invariant but canonical-in-another-sense metric" splits into: rotation-invariant (rank 1, rr 2.4 = Theorem M with
U ∝ φ), K1-fixable non-rotation-invariant (rank 2, signature (1,1), product-type entries, Δ-row data at most: Γ and [0,1], C3), and
everything else (posited). None reaches the primitive part; the prime side is mirrored in all of them (Theorem M(c)). The verdict of §6
is unchanged: NO.

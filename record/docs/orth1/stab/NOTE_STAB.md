# NOTE_STAB — stability-condition / nc-Hodge positivity as a sign source for R (unregistered note)

**UNREGISTERED: written after the reasoning; no PREREG; not an early-stop (a) closure under KT-ORTH1 v2 item 6.**
Agent orth1-stab, 2026-11-05, on the lead's instruction after the user's reassessment (stab DEFERRED, PLAN.md v2 §1). This note
closes nothing. If a closure is ever wanted, the lead pre-registers the class and bb checks it. conjecture1_proved = False.
Housekeeping: stab/PREREG.md (64c64bb7) and stab/MEMO.md (6ed5a15a) were written before the HOLD arrived; under the lead's ruling
they carry no status and this note supersedes them. Cost of this note: reading only, zero CPU.

Labels: PROVED = argued here, unaudited; CITED-READ = read at source this session (alphaXiv, location given); CITED-RECORD = file:line.

## 0. Setting

R(g) := the zero side of Weil's explicit formula at f = g ∗ g̃, g ∈ C_c^∞(−L, L), in the record's normalisation (sq1/growth/MEMO.md
Lemma W; dq1/X1 §2). Lemma W (sq1, PROVED, bb delta PASS): R has infinite rank on every window. Positive-index input, CITED-RECORD:
dq1/Y1/memo.md (md5 d31309bd) :27–38, bb REVIEW_Y1 5dcc2b16 — with NO zero input, Q(g)/‖g‖² ≥ 3.9736e−30 at L = 1.0 and ≥ 2.9648e−96 at
L = 1.495 on the full class (Arb, CERTIFIED there); so ζ's window form is positive definite on every window L ≤ 1.495 (positive index
infinite, in particular ≥ 3). No new Gram was computed here. DH: window form PSD below L* ≈ 1.713 (KT4, KT_INDEX.md:132).

A Bridgeland stability condition (Bridgeland math/0212237, Def. 1.1/5.1, CITED-READ) has a central charge Z: K(D) → ℂ, i.e. an
ℝ-linear map with real image of dimension ≤ 2 (Lemma 8.2 there: Z "should be considered as a map to ℝ²"). Its support property in
quadratic-form version (Bayer–Macrì–Stellari 1410.1585 Def. A.3, Lemma A.4 = KS08 §1.2/§2.1, CITED-READ): a form Q on Λ_ℝ with
(a) ker Z negative definite for Q, (b) Q ≥ 0 on semistable classes. In the geometric case clause (a) is Hodge index verbatim (BMS
Lemma 3.6: "immediate consequences of the Hodge index theorem: signature (2, ρ(X)); the kernel of Z is negative definite").

## 1. T1 (PROVED): the support-property form cannot be R; with Q = −R + c its ker-Z clause is a reformulation

(i) Lemma Sig. If Q is negative definite on ker Z and PSD on a subspace V, then V ∩ ker Z = 0, so dim V ≤ dim_ℝ im Z ≤ 2. Hence no
ℝ-linear ι: window → Λ has Q∘ι = R (R is positive definite on a 3-dimensional subspace of any window L ≤ 1.495, §0; ι is then
injective there and Q would be PSD on a 3-dimensional subspace).
(ii) If Q∘ι = −R + c with c ≥ 0 on K_L := {g : Z(ι g) = 0} (codimension ≤ 2 in the window), clause (a) says exactly R > c ≥ 0 on K_L:
"R > 0 off a 2-plane", so the negative index of R on every window is ≤ 2. This is RH's content restated (with Z = (ĝ(0), ĝ(1)) it is
RH-equivalent via g ↦ g/4 − g″, ĝ ↦ s(1−s)ĝ, plus Bombieri's peaking — sketch, not load-bearing).
(iii) Weil's curve proof is this clause: on C × C, Z(D) = (D·F₁, D·F₂), Q = D·D; Hodge index gives (a); the fibre plane is Q-orthogonal
to ker Z with Q(aF₁ + bF₂) = 2ab, so D² ≤ 2(D·F₁)(D·F₂) for all D (Castelnuovo–Severi) and R_C ≥ 0 everywhere. The structure that
upgrades (ii) to full positivity is a pole plane Q-represented by classes F₁, F₂ (Q(F_i) = 0, B_Q(F₁,F₂) = 1, Z = B_Q(·, F_i)) — for
Spec ℤ the arithmetic square, CORE (Sign source over Z) ESC-1 target (α)–(γ), closed NO at SQ-1 (KT81) / SQ-2 (KT82) in proved scope.
So: a stability positivity of quadratic type is either not R (i), or RH-minus-two-defects with the clause posited (KT1) or derived
by Hodge index on a surface (the mirror) (ii)–(iii).

## 2. T2 (PROVED): the linear positivity, and the d = ∞ escape, are states (NIP-1 Theorem N1)

(i) If R(g) = ℓ(Z(ι′(g ∗ g̃))) with ι′ linear from C_c^∞(−2L, 2L) to classes and the heart's positivity Z ∈ H̄ (Bridgeland Def. 2.1)
supplies the sign, then T := ℓ∘Z∘ι′ is a linear functional equal to W on the span of the window cone, and "T ≥ 0 on the cone" is
window positivity at L: a positive functional reproducing W, i.e. a state-type source in N1's sense (nip1/SCOPE.md :245–283): by
N1(b) its content is the window form, by N1(a) it exists iff the window form is PSD, by N1(c)(iii) a KT1 collapse at every L, unless
the identity T = W is derived without the zeros (N1(c)(ii): the trace formula, RH-equivalent).
(ii) If R(g) = ‖Z̃(ι g)‖²_H for a linear Z̃ into a Hilbert space (an "infinite-dimensional central charge", the escape from T1(i) by
letting dim im Z → ∞), R is PSD at once and conversely any PSD window form is such a Gram form (Z̃(g) = ĝ|_{supp ν}, ν ∈ 𝒦_L, N1's
construction): the representing space is a Krein member of 𝒦_L; state-type; collapse.

## 3. T3 (PROVED): finite rank and integrality

(i) Lemma W. Any form on a finite-dimensional Λ pulled back along ι has rank ≤ dim Λ, contradicting Lemma W. This covers every
numerically finite D (Bridgeland §1.3, Cor. 1.3: D^b(X) for X smooth projective; D(A), A finite-dimensional; admissible
subcategories; smooth proper dg categories, Tabuada 2105.09935 Lemma 5.7, CITED-READ), every nc-Hodge structure on HP_•(C_X) (KKP
0806.0107 Conj. 2.24, CITED-READ: finite-dimensional; polarisations posited, p. 23 / §2.2.6), and the lattice category Bun(Spec ℤ̄)
with its Riemann–Roch form h⁰ − h¹ = deg − (r/2)log|Δ_F| (Weng 0904.1337 §6.2, CITED-READ), which factors through (rk, deg) ∈ ℝ².
(ii) Integrality (generalises dq1/M1 §26 Lemma 26.1 and dq1/REVIEW_M1_S25 (d), CITED-RECORD: on the {2,3} graph span, K₀-linear
central charges and Euler/Mukai forms are bilinear in the exponents, Weil's form is translation-invariant of infinite rank, and
bilinear + translation-invariant ⇒ 0; "closes the stability-condition option for central charges linear in K₀"). If a discrete
multiplicative set S ∋ 2, 3 acts by autoequivalences Φ_λ and ι(g) = Σ g(log λ)[Φ_λ E₀], any autoequivalence-invariant integer-valued
pairing restricts to a Toeplitz kernel k(λ/μ) ∈ ℤ; matching the record's target F(p^m) = log p · p^{−|m|/2} at 2 and 3 with one real
normalisation forces k(3)/k(2) = (log 3/log 2)√(2/3) ∈ ℚ, impossible since log 3/log 2 is transcendental (Gelfond–Schneider; it is
irrational as 2^p ≠ 3^q). Bilinearity in the exponents is not needed.

## 4. Weng remark (CITED-READ, Weng 0904.1337; CITED-RECORD for W)

The one arithmetic setting on record where a stability positivity is constructed and DERIVES an RH-type theorem is semistable
Euclidean lattices: §6.1 (Λ semistable iff Vol(Λ₁)^{rk Λ} ≥ Vol(Λ)^{rk Λ₁} for all sublattices), §6.3 ξ_{F,r} = |Δ_F|^{rs/2}∫_{M_{F,r}}
(e^{h⁰} − 1)e^{−s deg}dμ with Zeta Facts (0) ξ_{F,1} ≐ ξ_F — every rank-1 lattice is semistable (the sublattice condition for finite
index is Vol(Λ₁) ≥ Vol(Λ)), so at rank 1 stability contributes nothing; §17.2(c) Example: ξ_{ℚ,2}(s) = ξ(2s)/(s−1) − ξ(2s−1)/s, which
is CORE's positive control W up to the factors s, s−1 (next1104/cal/WENG_ZOO_DRAFT.md ce46af09, "Weng (T = 1)"); §17.2(c) Proposition:
M^{≤ ½ log T}_{ℚ,2}[1] ≅ D_T, increasing in T, equal to the semistable locus at T = 1, so W_T for T < 1 (RH-false, CORE closure rule
(iv), Arb-certified at T = 0.5, 0.8, 0.95) integrates over a proper SUBSET of the semistable locus: stability is the minimal RH-true
truncation, and the sign mechanism is the FE's symmetry/dominance (§21.2: Lagarias–Suzuki, Suzuki, Ki, "based on symmetries"), not
Weil positivity. Lift blindness (closure rule (v)) is the rank-1 statement above. Also CITED-READ: Kapranov–Schiffmann–Vasserot
1202.4073 — in the Spec ℤ̄ Hall algebra ζ enters via Φ(s) = ζ*(s)/ζ*(s+1) (Thm. 4.13) and the nontrivial zeros are the new cubic
relations (Thm. 7.7, Rem. 7.8); the only positivity is the L² scalar product (Prop. 5.7): zero-seeing without sign, N1 class; KS
"considered the algebra H … wall-crossing in Bun" ((0.5); KS's text not read).

## 5. Calibration remark (F6)

The mechanism "a stability condition from ζ's data" is undefined for DH, EP5, W, W_T (no category on offer). The hypotheses of T1–T3
(a Hermitian window form of infinite rank with positive index ≥ 3) hold for ζ (§0), DH (PSD below L*), EP5 (PSD below 1.493945,
dq1/Y1/memo.md :53) and W (RH-true, entire of order 1): uniform, as a no-go must be. Searched at source and not found: any
Bridgeland/nc-Hodge construction from ζ, Spec ℤ̄, F₁ or motives whose positivity is claimed to bear on ζ's zeros (Tabuada's nc RH is
a reformulation: Thm. 1.2, finite-dimensional, "no cases proved in char 0").

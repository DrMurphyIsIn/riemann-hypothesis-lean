UNREGISTERED (lead ruling 2026-11-05): written after the reasoning; not an early-stop (a) closure; stab is DEFERRED. The early-stop (a) claims in the body (§0, §7) and §8's proposed CORE/KT text are void; superseded by NOTE_STAB.md (bb REVIEW_PLAN2_ORTH O-N16, 2026-11-08).
# PREREG — ORTH-1 track stab (stability conditions / nc-Hodge positivity as a sign source for R)

Written 2026-11-05 before the memo's proofs were written up. Governed by orth1/RULES.md (21e04f36) and PLAN.md
(v2, 3952943d; KT-ORTH1 v2 in force; stab listed DEFERRED — this PREREG registers the class so that the reduction, if it
holds, can be filed under early stop (a), and nothing else). conjecture1_proved = False. Nothing here is progress on RH.

## 0. Notation (record's)

R(g) := the zero side of Weil's explicit formula at f = g ∗ g̃, g ∈ C_c^∞(−L, L) complex (sq1/growth/MEMO.md Lemma W's
normalisation; dq1/X1 §2). RH ⇔ R ≥ 0 on every window (Weil/Bombieri; CITED-RECORD). Lemma W (sq1, PROVED, bb delta PASS):
R has infinite rank on every window. CITED-RECORD (dq1/Y1/memo.md d31309bd :27–38, bb REVIEW_Y1 5dcc2b16): with no zero
input, Q(g)/‖g‖² ≥ 2.9648e−96 on the FULL class at L = 1.495 (and ≥ 3.9736e−30 at L = 1.0), i.e. ζ's window form is
CERTIFIED positive definite at L ≤ 1.495; so its positive index on any window L ≤ 1.495 is infinite, in particular ≥ 3.
DH: window form PSD for L < L* ≈ 1.713 (KT4, KT_INDEX.md:132), infinite rank by Lemma W (its proof is ζ-blind).

## 1. The class under test (pre-registered hypotheses)

A **stability-type sign source for R on window L** is data (D, Λ, v, Z, P, Q, ι) with: D a triangulated category; Λ a real
vector space and v: K(D) → Λ a group map through which Z factors (Λ = N(D)_R in the numerically finite case, Bridgeland
Cor. 1.3; any quotient otherwise); (Z, P) a (pre-)stability condition on D in Bridgeland's sense (Def. 5.1, central charge
Z: Λ → C R-linear, so dim_R im Z ≤ 2); Q a real quadratic form on Λ with the Kontsevich–Soibelman / Bayer–Macrì–Stellari
support property (BMS Def. A.3: Q negative definite on ker Z, Q(v(E)) ≥ 0 for every σ-semistable E); ι: C_c^∞(−L, L) → Λ
R-linear (the window span), injective on the span used. The SIGN CLAIM is one of:
- (S1) R(g) = Q(ι g) for all g in the window (R is the support-property form);
- (S2) R(g) = −Q(ι g) + c(g), c a quadratic form with c ≥ 0 on ker Z ∩ ι(window) (the sign of R is to follow from the
  ker-Z clause; covers Q = −R + (pole terms) and every "Weil = −(geometric side)" reading);
- (S3) R(g) = ℓ(Z(ι′(g ∗ g̃))) with ℓ: C → R linear and ι′ a map from the cone {g ∗ g̃} to classes of objects of the heart
  (the heart's stability function carries R; e.g. R = Im Z of the class);
- (S4) R(g) = ‖Z̃(ι g)‖²_H with Z̃: Λ → H linear into a real or complex Hilbert space (an "infinite-dimensional central
  charge"; d = ∞ version of (S1));
- (S5) Λ finite-dimensional (every numerically finite D: D^b(X) for X smooth projective, admissible subcategories, smooth
  proper dg categories; nc-Hodge structures on HP_•(C_X), which is finite-dimensional for smooth compact nc-spaces, KKP
  Conj. 2.24), with the Euler, Mukai or support-property form restricted along any ι.
Also registered: (S6) the Euler form χ of D restricted along a dilation-equivariant ι (the dilation group acting on D by
autoequivalences Φ_λ with ι(g) = Σ g(log λ)[Φ_λ E_0] on a discrete set of λ containing 2 and 3), the generalisation of
dq1/M1 Lemma 26.1 beyond K₀-linear charges.

## 2. Predictions (what the memo will try to PROVE; each can FAIL)

- P1 (S5 ⇒ Lemma W): rank(R on the window) ≤ dim Λ < ∞, contradicting Lemma W. Falsifier: a numerically finite D whose form
  restricted along some ι has infinite rank (impossible by linear algebra; registered so the step is checkable).
- P2 (S1 ⇒ Lemma Sig): any subspace of Λ on which Q is PSD meets ker Z trivially, hence has dimension ≤ dim_R im Z ≤ 2; so
  Q = R on ι(window) contradicts positive index ≥ 3 (§0, CITED-RECORD at L ≤ 1.495 for ζ; for DH at L < 1.713). Falsifier:
  the record's certificate wrong, or a "stability condition" whose Z has real image of dimension ≥ 3 (not Bridgeland's).
- P3 (S2 is a reformulation): the ker-Z clause for (S2) is exactly "R > 0 on ker Z ∩ ι(window)", a subspace of codimension
  ≤ 2 in the window; with Z = (ĝ(0), ĝ(1)) this is RH-equivalent (derivative trick g ↦ g/4 − g″, Bombieri's peaking),
  and for any Z it bounds the negative index of R by 2 on every window. (S2) therefore CONTAINS the RH statement in its
  hypothesis and closes only by (a) a derived ker-Z clause — on record only Hodge index on an arithmetic square (ESC-1/SQ-1/
  SQ-2, closed NO) — or (b) a posited one (KT1). Prediction: (S2) is not closed by reduction but is shown equivalent to
  the mirror's target; reported OPEN with the equivalence as its content.
- P4 (S3, S4 ⇒ N1): (S3) makes g ↦ R(g) a positive linear functional on the window cone, (S4) a Kolmogorov/Gram
  representation; both are state-type sources in the sense of nip1 Theorem N1 (SCOPE.md :245–283): they exist iff the window
  form is PSD; collapse at every L (KT1). Falsifier: a (S3)/(S4) datum whose existence is derived without window positivity
  (then N1(c)(ii) requires the convergence to be shown; that is the trace formula, RH-equivalent).
- P5 (S6 ⇒ integrality): an autoequivalence-invariant integer-valued Euler form restricted along a dilation-equivariant ι is
  a Toeplitz kernel k(log λ/μ) ∈ Z; matching Weil's prime part at n = 2, 3 needs k(log 3)/k(log 2) = (log 3/log 2)·√(2/3),
  irrational by Gelfond–Schneider; so no such ι. Falsifier: an error in the normalisation argument (then fall back to M1
  Lemma 26.1's bilinear case, already PROVED).
- P6 (the arithmetic instance): the only construction on record in which a stability positivity (semistability of Euclidean
  lattices) DERIVES an RH-type theorem is Weng's rank-n zeta of ℚ; for n = 1 every lattice is semistable (stability vacuous,
  ξ_{ℚ,1} = ξ), for n = 2 the object is CORE's positive control W (= ξ_{ℚ,2} up to the (s−1), s factors), RH-true without
  Euler product, with the T-truncation W_T RH-false for T < 1 = a proper subset of the semistable locus. Prediction: the
  stability positivity for ζ's data enters the calibration set exactly through (iii)–(v) and is lift-blind at rank 1.

## 3. Decidable first test

A no-go (allowed by the brief): the memo proves P1, P2, P4, P5 for the registered class and the equivalence P3 for (S2); the
only numerical input is CITED-RECORD (§0). If any of P1, P2, P4, P5 fails to prove as stated, the memo says so and the class
is reported open. No new computation is run (zero CPU); if a computation becomes necessary it is pre-registered in
PREREG_AMEND.md first.

## 4. Calibration (CORE closure rule (i)–(v); Amendment F6: "fails" = "undefined")

The MECHANISM (a stability condition built from ζ's data) is undefined for DH, EP5, W, W_T: no category is on offer for any
of them (F6). The NO-GO's hypotheses (a Hermitian window form of infinite rank with positive index ≥ 3) hold for ζ (§0),
for DH (PSD below L*, infinite rank), for EP5 (PSD below its crossing 1.493945, Y1 :53) and for W (RH-true, entire of order
1: its zero side is PSD of infinite rank on every window): the reduction is uniform in the zoo, as a no-go must be. (v) lift
blindness: P6 states where the Weng lift enters and that rank 1 carries no stability positivity. KT82 S4 / ℚ(√−5): no CM field
enters; undefined.

## 5. What would make the track continue

A construction OUTSIDE the registered hypotheses: Λ infinite-dimensional, Z with 2-dimensional image, a support-property
form Q whose ker-Z clause is DERIVED from a theorem about the construction that is neither Hodge index on a surface nor a
positivity of a state, and whose restriction along a canonical ι is −R + (pole terms) with the pole plane Q-represented by
two classes F₁, F₂ (Q(F_i) = 0, B_Q(F₁, F₂) = 1, Z = B_Q(·, F_i)) — i.e. the ESC-1 target (α)–(γ) in categorical dress. The memo
records this as the open door, not as closed.

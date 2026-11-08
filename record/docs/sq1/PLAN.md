# SQ-1: building the arithmetic square's missing pieces (round plan, v2.1, 2026-11-05; KT-SQ1 v2.1 after bb K1–K5, D1–D2)

Lead's plan. Started on the user's word ("Start the next round to build a construction to supply these components").
The kill test KT-SQ1 v2.1 below is IN FORCE: bb PASS (REVIEW_KT_SQ1 b5103e7e) and the user's approval, 2026-11-05. A KT number
is assigned only at round closure. conjecture1_proved = False. Nothing here is progress on RH.

## 0. The targets, verbatim from the record

From CORE v18.1, (Sign source over Z), the ESC-1 sentence: what would still escape is
- (α) a NON-noetherian scheme of definition whose horizontal components meet at EVERY prime;
- (β) closed curves beyond the fibres (an addition: Lorscheid's base forbids them, Durov's collapses to the diagonal, Haran's
  gives no divisor theory);
- (γ) a pairing on those classes built from the Euler product, not read off the Weil form R (GATE_ESC1 Theorem A2: on any
  lattice with one positive square, an isometric g ↦ D_g exists iff RH, so a pairing read off R is posited, KT1).
Its one instance on record, the Habiro completion of A¹_ℤ along μ_∞ (cyclotomic curves C_n, C_a·C_{ap^k} = φ(a) log p), has (α)
and (β) but fails (γ): the ambient surface is ruled with NS rank 2, the archimedean fibre is the torsion circle, and the Habiro
Gram grafted onto Weil's archimedean term fails on ζ at every window (twoleg/W2 §4, λ_min ∈ [−1.8, −0.22], COMPUTED).

From next1104/he Theorem T (MEMO 7351bbb1 §5, bb PASS): given, for the degree-0 classes,
- (W1) integral section lattices (Euclidean ℤ-modules H⁰(D^n));
- (W2) BOUNDED rank of those lattices in n (on a genuine surface: deg M_K = 0 on a proper fibre of finite genus);
- (W3) a Riemann–Roch identity with M1's pairing as its quadratic term and an anomaly term ≥ −O(n);
- (W4) evaluation on a horizontal curve with the product formula (the diagonal Spec ℤ has it),
the Hodge-index sign follows (Lemma 6.1 + the product formula; or Lemma 4.1's filtration route).

## 1. The central tension, and the first question

ζ has infinitely many zeros ("infinite genus"), while Theorem T uses bounded rank (W2): the E'_n = f_*(ω ⊗ M^{-n}) branch has rank
≤ g·d, and Lemma 4.1 needs ≤ 2g − 1 jets. But in Theorem T's proof bounded rank is used only to turn h⁰_θ ≥ c n² into a section of
norm exp(−c n²/r), which must beat an evaluation degree that is affine in n. A section of norm exp(−c n²/r_n) still beats it if
r_n = o(n) (and C_{r_n} = (r_n/2) log r_n = o(n²)). So the first question is quantitative:
- what rank growth r_n does a growth version of Theorem T tolerate (exact threshold, and whether it is sharp), and
- what rank growth would a square for ζ have, given N(T) = (T/2π) log(T/2πe) + O(log T) and the relation between the level n
  and the height window the level sees?
If the tolerated growth is below what ζ forces, the route closes with a named theorem; if above, (W2) is not the obstruction.

## 2. Tracks (each reports once; RULES.md binds)

- **growth** (theory): Theorem T with rank growth. State and prove the sharpest growth version (W2'), test sharpness with an explicit
  lattice family, and compute what ζ's zero count forces for any square whose degree-0 sections at level n "see" zeros up to height
  T(n). Deliver the inequality relating r_n, T(n) and N(T) that decides the route.
- **tower** (theory + light numerics): towers of GENUINE arithmetic surfaces X_N (Theorem T holds at each level, finite genus) with
  explicit horizontal configurations whose Arakelov Gram, suitably normalised, converges to R on windows. Candidates: modular curves
  X_0(N) with Hecke correspondences and CM/Heegner divisors (record: Hecke correspondences closed in M1 §27; Eisenstein/continuous
  spectrum is where ζ's zeros live, not the compact part: name the obstruction exactly), Fermat curves, cyclotomic covers of P¹
  (Ihara, Anderson), Habiro truncations at level N. For the best candidate, state the limit theorem that would be needed and test
  it at a small window. (α) is met in the limit iff the tower's components meet every prime.
- **habiro** (computation, Arb): the one (α)+(β) instance. Its failure is archimedean (torsion-circle fibre, ruled). Attempt the
  repair: replace the archimedean completion of the cyclotomic configuration by the radial/scaling one, define the Green's function
  canonically (not chosen to fit R: say what forces it), compute the window Gram with Arb, and test ζ, χ₅, DH, EP5 and the Weng
  control W (CORE closure rule (i)–(v)).
- **rr** (theory + small computation): (W1)+(W3) on the cyclotomic configuration: integral section lattices (ℤ[ζ_n]-modules with
  Hermitian norms) and whether an RR identity of He's shape holds with the cyclotomic Gram as quadratic term; compute χ for small
  truncations and compare with ½(D, D − K).
- **telp** (Telperion): kernel-check the baseline negative (W2 §4: the Habiro Gram on ζ's window has λ_min < 0) with the existing
  emitters, so any later positive is measured against a kernel-checked negative; scope the emitter shape a positive window Gram
  certificate for the square would need.

## 3. Kill test KT-SQ1 v2.1 (IN FORCE 2026-11-05; after bb REVIEW_KT_SQ1 1226b685 K1–K5 and f67b5f5d D1–D2; KT73, KT1, KT39 and CORE's closure rule (i)–(v) apply by reference)

A construction passes only if it meets items 0–8:
- 0. Statement exact: the scheme (or its analogue), the classes, the pairing, the lattices and the RR identity, all defined.
- 1. Labels: every step PROVED or CITED-READ.
- 2. (α): every prime p is met by two horizontal components (PROVED), and the scheme of definition is non-noetherian or a tower
  with that property in the limit.
- 3. (β): closed curves beyond the fibres exist and carry classes (PROVED).
- 4. (γ) (K1): R's finite part is already Euler data (C₁·C_n = Λ(n)), so the KT1 risk sits in the archimedean part, the
  normalisations and the sign. Required: the finite AND the archimedean parts of the pairing are fixed by the geometry; no
  parameter is fitted to R or to zeros; it is ONE object (not a window-by-window family); the sign comes from the geometry only.
  Towers may rescale by positive factors, and may subtract only terms PROVED to vanish on the orthogonal complement of the
  hyperbolic plane ℍ of Z5 Theorem M (the two pole classes); (D1: not "the ample class"). Its
  relation to R (identity, or positivity transfer) is a THEOREM, not a definition (KT1); a pairing that matches R only after a
  choice made to fit R is posited (GATE_ESC1 A2).
- 5. (W1)–(W4), or a PROVED growth version (W2′) of Theorem T whose hypotheses the construction meets (K4, corrected by bb D2):
  r_n·(n·B_n + A_n + log C₇(n)) + (r_n/2)·log r_n = o(n²), where r_n bounds the ranks, A_n and B_n bound the evaluation degrees
  (B_n = max_j |deg P_j*M|), and C₇(n) is the sup/L² constant; plus the evaluation coverage J_n and an anomaly τ_n ≥ −o(n²).
  When B_n ≥ b > 0 (the generic case) this forces r_n = o(n); when B_n = 0 it does not.
- 6. Calibration: CORE's closure rule (i)–(v) in full: fails on DH/EP5 at the Euler-product step; does not fail on Weng's W;
  fails on W_T (T < 1) where its theory says; says what separates ξ from ξ·P if it runs through a lift. (K3) A construction whose
  input is an Euler product is UNDEFINED on W and W_T (Amendment F6 would fail it), so each track pre-registers, per object, how
  W and W_T enter (W's comb c(p^{2k}) = 2 log p plus the Ker/Corr terms, S42), or states that the clause is met vacuously and why.
- 7. No collapse (KT1, KT39, KT73).
- 8. Independent check by bb; governance (nothing leaves the team without the user's word).
Gate default: NO. Early stops: (a) (K2) track growth proves the tolerated rank growth is below what ζ forces for every square of the
PRE-REGISTERED type S (level n, the n ↔ T(n) relation, the RR shape, fixed in growth/PREREG.md before the proof): "the Theorem-T
route for type S" then CLOSES, after bb's independent check. Both the tolerated and the forced growth must be theorems, not an
N(T) heuristic, and sharpness needs an abstract counter-model at the threshold (K5), like the Lean `countermodel` of
project_rr_square_lean, not only Banaszczyk tightness; (b) a candidate's pairing is shown to be R by
definition (KT1): that candidate closes.

## 4. Resources and order

All five tracks start now. Compute: habiro and tower at most 4 workers each, Arb for every claim; telp Lean via leanlock only.
growth and rr are theory-first. bb reviews KT-SQ1 v1 now and each memo when it lands. Budget: about 40 CPU-h in total.

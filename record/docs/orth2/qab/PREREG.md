# ORTH-2 track qab: pre-registration (written 2026-11-05 before any proof or computation; never changed afterwards)

Track: qab (ONE memo; gate G-Q of PREREG_LEAD.md, class Q). Binding: orth2/RULES.md, orth2/PLAN.md v1 (KT-ORTH2 DRAFT §3 =
KT-ORTH1 v2 items 0–8 + 4′/6′/6″), PREREG_LEAD.md (do not edit), CORE.md v18.4 ((Derived sign lost)), KT_INDEX.md v.16. Record
read this session: orth1/defect/MEMO.md bcd30933 (Theorem L three cases, Theorem S, Prop F, §6 O1), orth1/REVIEW_ORTH1_DEFECT.md
70e4b514 (L1, D1), orth1/defect/PREREG.md d7f8b8c2 §0 (the comb-Gram conventions, reused verbatim), orth1/PLAN.md 3952943d §3.
Sources downloaded at source this session (scratch directory/src): Chen–Moriwaki 1903.10798 (§3.1, §3.2.9, Thm 3.3.7, Prop 3.4.10 to be
read for the Galois-invariance of the covering measure); Sédillot 2503.20156v2 (Def 2.1.1, §3.2; the ℚ̄/uncountable base case).
conjecture1_proved = False. Nothing here is progress on RH. Mode: theory first; computation only as registered in §4.

## 0. Conventions (fixed now; ORTH-1 defect PREREG §0 reused)

- Weil's comb Gram on labels d ∈ ℕ (CITED-RECORD orth1/defect/PREREG.md :19–26): for d ≠ e, R(d,e) = c(ν) − Λ(ν)ν^{−1/2}[ν prime
  power], ν = max(d,e)/min(d,e), c(ν) = ν^{1/2} + ν^{−1/2} − k_0(ν), k_0(ν) = ν^{1/2}(1/(ν−1) + 1/(ν+1)); c vanishes at no rational
  ν ≠ 1 (ν³−ν²−ν−1 has no rational root; CITED-RECORD, bb re-derived). Window: ORDERED pairs (d,e), 1 ≤ d,e ≤ 60, d ≠ e (3540 rows;
  both orientations, because the class-Q point–divisor Gram is not symmetric, see §1). Diagonal excluded (a canonical B is degenerate
  there: Res(Φ_d,Φ_d) = 0; a self-pairing would be a posited convention). ‖R‖ = Frobenius norm over the row set used, stated each time.
- Archimedean kernels for the calibration targets (derived from the same local integral with the sign character; to be re-stated in
  the memo as PROVED): k_a(ν) = 2ν^{3/2−a}/(ν²−1) for Γ_ℝ(s+a), a ∈ {0,1} (k_0 as above). Targets: ζ: c(ν) − Λ(ν)ν^{−1/2};
  DH (Γ_ℝ(s+1), no pole): −k_1(ν) − Λ_DH(ν)ν^{−1/2}; EP5 (Γ_ℂ(s) = Γ_ℝ(s)Γ_ℝ(s+1), pole): ν^{1/2}+ν^{−1/2} − k_0 − k_1 − Λ_EP5(ν)ν^{−1/2};
  ζ_{ℚ(i)} (Γ_ℂ, pole): same with Λ_{ℚ(i)}. Λ_F from the Dirichlet coefficients as in orth1/defect/scripts/defect_run.py (DH:
  c = [1,κ,−κ,−1,0] mod 5; EP5: r_{x²+5y²}(n)/2), non-integer ratios have Λ = 0. W, W_T: ξ_W is not a Dirichlet series (F6).
- Class Q objects (the lead's class, made precise; these are the HYPOTHESES of the sub-class Q0 I intend to close):
  H1 (field). K = ℚ^ab, or any ℚ(ζ_N), or K = ℚ̄. For ℚ̄ every object below lies in ℚ^ab and the archimedean measure pushes forward
     to Hom(ℚ^ab, ℂ)/conj, so WLOG K = ℚ^ab.
  H2 (structure). An adelic structure S = (K, (Ω, 𝒜, ν), φ) in Chen–Moriwaki's sense, K1-fixed (no R, no zeros, no window parameter),
     with arbitrary non-archimedean part (any measure on the non-archimedean absolute values, Galois-invariant or not) and archimedean
     part a finite signed Borel measure on the archimedean absolute values; since each of these is |σ(·)|^t (0 < t ≤ 1), the archimedean
     contribution to ∫ log|a|_ω ν(dω) is ∫ log|σa| dμ_∞(σ) for one finite signed measure μ_∞ on G := Gal(ℚ^ab/ℚ)/⟨c⟩ ≅ Ẑ^×/±1 (the
     pushforward of t·ν). Galois-invariant = μ_∞ a multiple of Haar. μ_e := pushforward of μ_∞ to (ℤ/e)^×/±1.
  H3 (family and B). The family is 𝔾_m-torsion: points ζ_e^b and the Galois-closed classes C_d = Σ_{a ∈ (ℤ/d)^×} (ζ_d^a). The canonical
     bilinear map B is any finite product of factors (x^i y^j − 1)^{m_{ij}} (i, j ∈ ℤ, m_{ij} ∈ ℤ) and their Galois-orbit products:
     this contains x − y (difference of points), Φ_d(y) = Π_a (y − ζ_d^a), Res(Φ_d,Φ_e), norms, and every "named canonical B" built
     from the group law of 𝔾_m. Three Grams: point–point P_S(x,y) = d_S(x − y); point–divisor D_S(d,e) := d_S(Φ_d(ζ_e)) (the lead's
     Φ_d(σζ_e); σ = id WLOG, μ_∞ absorbs a translation); divisor–divisor d_S(Res(Φ_d,Φ_e)) (ORTH-1's D_w). Optional normalisation
     D_S(d,e)/φ(d) (the point–point average) is a second run, same predictions.
  H4 (comparison with R). Labels as in ORTH-1: a point of order e or the class C_e ↔ label e. (Any labelling λ of torsion points by
     positive rationals under which both kernels are ratio-kernels forces λ to be a homomorphism μ_∞ → ℚ_{>0}, hence trivial: P6.)
- Relaxation used for certification: the per-level measures (μ_e)_{e ≤ 60} are treated as INDEPENDENT signed measures on
  (ℤ/e)^×/±1 (the true μ_e are compatible pushforwards of one μ_∞, a SUBSET): every certified lower bound for the relaxed problem is a
  lower bound for the true one. Rows (d,e) with ν a prime power are DROPPED (there the Galois-invariant weights of Theorem S are free
  and posited); dropping rows lowers the minimum, so the bound stays valid. Levels e = 1, 2 have trivial Galois group: there μ_e is
  automatically Galois-invariant and the non-pp rows have D_S = 0 for EVERY S in class Q (exact).
- "Forced" vs "posited" as in ORTH-1: μ_∞ is posited unless the geometry fixes it; the only Galois-fixed choice is Haar (then μ_∞ − Haar
  = 0 and Theorem S applies). The named K1 instance without a choice of weights is μ_∞ = δ_id (the single embedding ℚ^ab ⊂ ℂ; CM 3.2.9
  restriction of the covering structure to one archimedean point).
- Labels per RULES. Arb = python-flint 0.9.0 ([local venv]), 1 process, OPENBLAS/OMP/MKL threads = 1.

## 1. Predictions (theory; each with its falsifier)

P1 (Structure; PROVED). For every S in class Q0 (H1–H3) and every B of H3: (a) on Galois-closed classes (divisor–divisor) the
archimedean non-invariant part contributes 0 for every μ_∞ (Res(Φ_d,Φ_e) ∈ ℚ), so the Gram is ORTH-1's D_w verbatim, closed by
Theorem S (CERTIFIED gap ≥ 0.9962, pole-freed ≥ 0.8431, CITED-RECORD). (b) On points, log|τ B(x,y)| = Σ m_{ij} log|1 − τ(x^i y^j)|,
so every Gram value is a finite ℤ-combination of F_μ(ξ) := ∫_G log|1 − τξ| dμ_∞(τ), ξ a torsion point ≠ 1 of order n, plus the
Galois-invariant prime part of Theorem S (pp-supported, posited weights) plus a non-invariant finite part (pp-supported, posited).
(c) F_μ(ξ) = Σ_{χ even mod n} μ̂(χ) ℓ_n(χ̄), ℓ_n(χ) := φ(n)^{−1} Σ_{a ∈ (ℤ/n)^×} χ(a) log|1 − ζ_n^a|, with ℓ_n(1) = Λ(n)/φ(n) (prime
side; Φ_n(1)) and, for χ ≠ 1 induced from primitive χ_0 of conductor f, ℓ_n(χ) = −φ(n)^{−1} Re[τ(χ_0) L(1, χ̄_0) · Π_{p | n, p ∤ f}(1 −
χ̄_0(p))] (Kummer–Dirichlet; to be PROVED from log|1−z| = −Re Σ z^k/k and the Gauss-sum evaluation of Σ_a χ(a)ζ_n^{ak}, Abel
summation for the conditional convergence). So on non-prime-power ratios every class-Q form is a linear combination, with the POSITED
coefficients μ̂(χ), of the special values L(1,χ) (item 3): G-Q's second branch, first alternative; on prime-power ratios it is a
re-weighted prime side (third alternative) plus the same special values. The coefficient vector μ̂ is the sign source: KT1.
Falsifier: a value of a class-Q Gram on torsion points that is not of the form (b)/(c); or a canonical B of H3 whose logarithm is not a
ℤ-combination of log|1 − τξ|.

P2 (Floor; PROVED + CERTIFIED). On the registered window, for EVERY S in class Q0 and both orientations, with the pp rows dropped:
(a) exact floor Z: the rows at levels e ∈ {1,2} and every row (d,e) with Φ_d(ζ_e) a root of unity (tested EXACTLY by Φ_d(x)^m ≡ 1 mod
    Φ_e(x) in ℤ[x], m = e or 2e) have D_S = 0 for every S, so ‖R − D_S‖ ≥ (Σ_Z R(d,e)²)^{1/2}. Prediction: Z contains (1,6), (2,3),
    (3,4), (6,1), (3,2), (4,3) and all non-pp (d,1), (d,2); relative floor ‖·‖_Z/‖R‖_window ≥ 0.05 (certified; guess 0.08–0.12).
(b) per-level least-squares floor m_e² = min_{μ_e} Σ_{d: (d,e) non-pp} (R(d,e) − Σ_a log|Φ_d(ζ_e^a)| μ_e(a))², e = 3..60, certified by
    Arb (arb_mat.solve on the normal equations; a failed solve is reported, not patched), total floor (Σ_e m_e² + Z-rows)^{1/2}.
    Prediction: relative ≥ 0.3 (guess; the certified statement is the positive bound). Same for the normalised variant D/φ(d).
(c) pole-plane-freed (bb's D1): per level, three further free columns 1/√(de), √(e/d)+√(d/e), √(de) (per-level freedom is a further
    relaxation). Prediction: relative ≥ 0.1 (guess).
Falsifier (a live object): a relative floor < 1e−6 in (b) or (c), which would mean class Q can reproduce the archimedean continuum c
on the window; then stop and report per G-Q. Falsifier of (a): some listed pair not a root of unity, or Z empty.

P3 (Sign; PROVED). The sign of any class-Q Gram as a quadratic form is the sign pattern of the posited vector μ̂(χ) (times the fixed
special values ℓ): KT1. On a Galois-closed family it is sign(w_p − w_∞) (Theorem S). No geometry on the list fixes a non-Haar μ_∞ except
the single-embedding restriction δ_id (CM 3.2.9), which is a choice of embedding (a restriction to a measurable subset is "posited"
in ORTH-1's sense, Prop F). Falsifier: a canonical (geometry-fixed) non-Haar archimedean measure on Gal(ℚ^ab/ℚ) on record or in the
two sources.

P4 (Named K1 instance; CERTIFIED). μ_∞ = δ_id (ℚ^ab ⊂ ℂ, no weights): D(d,e) = log|Φ_d(ζ_e)| at the standard embedding. Prediction:
relative gap to R on the window ≥ 0.5 (certified); D takes both signs (|1 − ζ_e| < 1 for e ≥ 7, |1 + ζ_e| > 1) so it is indefinite;
not symmetric (Φ_2(ζ_12) = 1 + ζ_12 vs Φ_12(ζ_2) = 1). Falsifier: gap < 1e−6 or a definite symmetric Gram.

P5 (Calibration of the decidable criterion of P2, which is "the window continuum c_F is not in the span of the class-Q columns";
PROVED + CERTIFIED). Floors for DH, EP5, ζ_{ℚ(i)} on the same window are all positive (prediction: relative ≥ 0.05 each, (a)-type
exact floor from levels 1,2 and the root-of-unity rows, since c_F(ν) ≠ 0 there generically; the named step for DH and EP5 is the
pair (1,6)/(6,1): D_S = 0 for every S while R_F(1,6) ≠ 0 with Λ_F(6) ≠ 0 entering). Closure-rule reading predicted: (i) DH, EP5 fail
at the named step but so does ζ (the test is a continuum detector, blind to the Euler product); (ii) ζ_K consistent (positive floor);
(iii) W undefined (F6); (iv) W_T NOT distinguished from W (same prime side; the class-Q columns are target-independent): (iv) FAILS,
as for ORTH-1 defect; (v) not reached. KT82 S4: no CM field or elliptic curve enters (family = 𝔾_m-torsion, base ℚ^ab); EP5 is
failed at the named step (1,6) by every S in the class, not by an End(E)-only target. Falsifier: a target among DH/EP5/ζ_K with floor
< 1e−6 (the class would then see that target's continuum, which would contradict P1).

P6 (Ratio structure; PROVED). A point–point kernel in class Q is translation-invariant on the torsion group μ_∞ (P_S(x,y) = F_μ(y/x));
Weil's R is translation-invariant on ℚ_{>0}^× (ratio e/d). If a labelling λ: μ_∞ → ℚ_{>0} satisfies R(λ(y)/λ(x)) = F(y/x) for all
x, y, and R is injective on the ratios that occur, then λ/λ(1) is a homomorphism from a torsion group to a torsion-free group, hence
trivial, so F is constant: contradiction with R non-constant. Injectivity of c on the window ratios will be CERTIFIED (c strictly
increasing for ν ≥ 2, checked on the window's rational ratios), so the statement holds on the window with the hypothesis "λ(window)
⊂ window ratios". Falsifier: two window ratios with c equal (Arb balls overlapping with no separation).

P7 ((Derived sign lost), item 4′; PROVED). Class Q avoids NEITHER (i) nor (ii): the prime part is Theorem S's posited diagonal
re-weighting (weight-blind in the sense of (i)); the non-invariant archimedean part is exactly what the completion fails to cancel and
carries no prime (unit logarithms, L(1,χ) values), so it does not "survive the completion" with a prime: the sign is posited at μ̂.
Both (i) and (ii) apply. Falsifier: none sought; recorded as a NO on 4′.

Verdict predicted against KT-ORTH2: NO; items 2, 3, 4, 7 FAIL; 4′ FAIL; 5 (iv) FAIL; early stop (a) for class Q0 (H1–H3) with P1 + P2
+ P6 as the reduction, pending bb. Expected OPEN list: (O-Q1) non-torsion families on ℚ̄ (heights, ORTH-1 heightpos); (O-Q2) B not
built from the group law of 𝔾_m (modular / Siegel units; a CM field would enter: S4); (O-Q3) μ_∞ varying with the point (not an adelic
structure: outside class Q).

## 2. Obstruction map (declared now)

N1: not engaged by P1–P2 (no state/covariance; the forms are linear in μ_∞). Mirror: P1(a) is the mirror on closed classes (Prop F);
on points the mirror fails by F_μ, a special-value object. Lemma W: D_S is linear in the posited μ_∞ (rank ≤ dim of the span of the ℓ
columns on the window, finite); R infinite rank. Lemma H/H′: not engaged (no Hecke operator; one-line reason to be given). KT1: μ_∞
posited (P3). KT39/KT73: nothing passes. (Precision), (Phase), (Reach), AH: outside scope (no large-value, zero-density or
statistical input). (Derived sign lost): P7.

## 3. What a live object would look like (G-Q first branch, so that the test is failable by success)

A K1-fixed μ_∞ (named, no fitted parameter) with per-level floor (b) or (c) below 1e−6 relative on the window: then D_S + Theorem S's
pp part could equal R on the window and the memo would report it and stop. Under P1 this cannot happen (the columns are L(1,χ)-values
with Euler factors, the target is the continuum c); the computation decides it.

## 4. Computation (registered; one script scripts/qab_run.py, Arb; budget < 0.2 CPU-h)

(a) Exact root-of-unity test for all (d,e) in the window (integer polynomial arithmetic); list Z.
(b) Certify c(ν) > 0 and strictly increasing on the window's ratios ≥ 2, and the (a)-floor for ζ, DH, EP5, ζ_{ℚ(i)} (Arb balls).
(c) Per-level floors (b), (c) of P2 for ζ (both normalisations), Arb; floating least squares (numpy, COMPUTED) alongside for the
    fitted values; per-level floors for DH, EP5, ζ_{ℚ(i)} (unnormalised only).
(d) P4: the δ_id Gram, its gap and sign counts (Arb).
(e) P6: pairwise separation of c on the window ratios (Arb).
Output: out/qab_run.txt with md5 in the memo. No other deciding computation.

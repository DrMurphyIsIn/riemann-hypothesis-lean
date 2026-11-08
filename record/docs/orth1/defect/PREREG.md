# ORTH-1 track defect: pre-registration (written 2026-11-05 before any computation; never changed afterwards)

Track: defect (canonical defects of the product formula). Binding: orth1/RULES.md 21e04f36, orth1/PLAN.md 653a920c (KT-ORTH1 v1
DRAFT, §3), CORE.md v18.3 closure rule (i)–(v), KT_INDEX.md v.16. Inputs read at source this session: Chen–Moriwaki, Arakelov
geometry over adelic curves, arXiv 1903.10798 §3.1 (Def. of adelic curve, (3.1) product formula = "proper"), §3.2.1–3.2.9
(examples), Thm 3.3.7(5) eq. (3.9), Prop 3.4.10, §3.5 Def 3.5.1; Burgos Gil–Philippon–Sombra, arXiv 1105.5584 Def 1.5.1 (adelic
field, def(α) = Σ n_v log|α|_v a group homomorphism K^× → ℝ), Ex 1.5.5 ((ℚ, M_N): def(K^×) = Σ_{p|N} ℤ log p), Def 1.5.9 (global
height in ℝ/def(K^×)); Ben Yaacov–Destic–Hrushovski–Szachniewicz, arXiv 2409.04570 pp. 2–5, Def 7.1 (axiom (4) product formula),
Thm 7.7, Cor 7.11, Thm 8.1; Sédillot, arXiv 2503.20156 Def 2.1.1 (defect d_S(f) = ∫ log|f|_ω ν(dω)), §2.5.3 (Nevanlinna adelic
curve S_R, d_{S_R}(f) = log|c(f,0)| by Jensen), §3.2 (families, defect function); Connes, math/9811068 Thm 4 (S-local trace
formula), Thm 5 (global trace formula ⇔ RH for all Grössencharakters), App. II (5)–(11) (Weil distribution Δ = log|d^{−1}|δ_1 + D −
Σ_v D_v) and (21). Record: sq2/GATE_SQ2.md 383be244, sq2/metric/MEMO.md §3.1 (Theorem M), sq2/lam/MEMO.md Prop C–D,
sq1/rr/MEMO.md Lemma 2.4, nip1/SCOPE.md Theorem N1, dhz1/DHZ1_SCOPE.md :134–139 (DH, EP5 definitions),
next1104/cal/WENG_ZOO_DRAFT.md §1 (W, W_T).
conjecture1_proved = False. Nothing here is progress on RH. Mode: theory first; computation only as registered in §3.

## 0. Conventions (fixed now)

- Weil distribution (Connes App. II (5)–(10), k = ℚ, d = 1, in the variable ν = |w| ∈ ℝ_{>0}^×): Δ = D − Σ_v D_v with
  D(ν) = ν^{1/2} + ν^{−1/2}; D_p = Σ_{k≥1} log p · p^{−k/2} (δ_{p^k} + δ_{p^{−k}}) (the non-archimedean local term, Weil's
  principal value (9) kills the unit ball); D_∞ off ν = 1 is the function k_∞(ν) := ν^{1/2}(1/|1−ν| + 1/(1+ν)) (the fibre
  integral of |u|^{1/2}/|1−u| over u = ±ν in (8),(10)). R(h) := Δ(h ∗ h̃); RH ⇔ R ≥ 0 (Connes Thm 5 + App. II Thm 1).
  Off ν = 1 the pole + archimedean part is the FUNCTION c(ν) := ν^{1/2} + ν^{−1/2} − k_∞(ν); for ν > 1,
  c(ν) = (ν³ − ν² − ν − 1)/(ν^{1/2}(ν² − 1)) (PROVED by one line of algebra; will be re-verified in Arb).
- Comb Gram of R on labels d ∈ ℕ: R(d,e) := Δ(e/d) as a function of the ratio for d ≠ e: R(d,e) = c(e/d) − Λ(e/d)(e/d)^{−1/2}
  for e/d a prime power, c(e/d) otherwise (Λ the von Mangoldt function; the symmetric formula for d > e). Diagonal not used.
- Adelic-curve defect Gram of the cyclotomic configuration C_d = V(Φ_d) ⊂ ℙ¹_ℤ (rr, W2 §1–3): for an adelic structure on ℚ with
  weights (w_v)_{v ∈ M_ℚ} (Ostrowski: every absolute value on ℚ is |·|_v^{t}, so every adelic structure on ℚ integrates to weights
  w_v = ∫_{Ω_v} t dν; for an algebraic extension K/ℚ with Chen–Moriwaki's induced structure, (3.9) reduces the defect of b ∈ K^×
  to that of N_{K/ℚ}(b)), the local intersection numbers are L_p(d,e) = φ(min(d,e)) log p·[e/d = p^{±k}] (W2 §3, lam Prop C's
  𝔾_m case) and L_∞(d,e) = −log|Res(Φ_d,Φ_e)| = −Σ_p L_p(d,e) (the mirror, metric Theorem M(c)). Defect Gram:
  D_w(d,e) := Σ_v w_v L_v(d,e) = Σ_p (w_p − w_∞) L_p(d,e). In the Weil normalisation e_d = φ(d)^{−1/2}C_d the entries are
  (w_p − w_∞)·Λ(p^k)p^{−k/2}·(first-step factor (1 − p^{−1})^{−1/2} when p ∤ d) (lam Prop C, W2 §3).
  IDEAL defect Gram (first-step factor dropped, so that the prime side is exactly ζ's): D^id_w(d,e) := Σ_p (w_p − w_∞)·
  Λ(e/d)(e/d)^{−1/2}·[e/d = p^{±k}]. Both will be used; the verdict is stated for both.
- "Forced" vs "posited": a defect is FORCED if the structure (geometry: a polarisation, a Green's function, a model) determines
  the measure and the defect follows; POSITED if the measure or weights are free (KT1).
- Labels per RULES. Arb = python-flint 0.9.0 ([local venv]), 1 process, OPENBLAS/OMP/MKL threads = 1.

## 1. Predictions (theory; each with its falsifier)

P1 (Linearity; CITED-READ + PROVED). In every framework on the list — Chen–Moriwaki adelic curves (1903.10798 (3.1)), Gubler
M-fields / BPS adelic fields (1105.5584 Def 1.5.1), globally valued fields (2409.04570 Def 7.1 (4)), topological adelic curves and
their families (2503.20156 Def 2.1.1, §3.2) — the defect of the product formula is d_S: K^× → ℝ, d_S(a) = ∫_Ω log|a|_ω ν(dω),
a GROUP HOMOMORPHISM (BPS: "def : K^× → ℝ is a group homomorphism"). Weil's form R is a quadratic form on test functions on
the idele class group, not a homomorphism on K^×, and has infinite rank on every window (sq1 Lemma W). Hence R is not the defect
of any such structure; a quadratic form can only be built from d_S by pairing it with itself or with a posited bilinear form,
and the one canonical such pairing (the variance of log|a|_ω under ν) is a covariance/state-type source, closed by NIP-1 Theorem
N1. Falsifier: a framework on the list whose defect is not linear in log|a|_ω, or a canonical quadratic defect that is not a
covariance of the local terms.

P2 (Support; PROVED + CERTIFIED). On the cyclotomic configuration (and on lam's torsion multisections T_𝔞), every defect Gram
D_w and D^id_w, for EVERY weight vector w, is supported on prime-power ratios e/d = p^{±k}, while R's comb Gram has c(e/d) ≠ 0 at
every integer ratio ≥ 2 (ν³ − ν² − ν − 1 > 0 for ν ≥ 2, so c(ν) > 0 there; the unique positive root of ν³ − ν² − ν − 1 is
1.8392… < 2). Hence no weights give R: the least-squares residual of the best D_w (or D^id_w) to R on any window containing a
non-prime-power ratio is bounded below by Σ_{(d,e): e/d ∉ prime powers} c(e/d)² > 0. Prediction for the registered window (§3,
labels 1 ≤ d < e ≤ 60): relative residual ‖R − D_{w*}‖_F/‖R‖_F ≥ 0.5 (a guess, COMPUTED; the certified statement is the positive
lower bound). Falsifier: c(n) = 0 for some integer n ≥ 2 (certified), or a weight vector with relative residual < 1e-6.

P3 (Forced ⇒ zero; CITED-READ). In every canonical example (Chen–Moriwaki §3.2.1–3.2.6: function fields, number fields, trivial
valuation, polarised varieties, ℚ(T) with the Mahler-measure circle, polarised arithmetic function fields; BYDHS (4)) the product
formula HOLDS, and in the arithmetic cases it holds BECAUSE d̂eg(D̄_1 ⋯ D̄_d · (̂f)) = 0 — the arithmetic intersection of a
principal divisor vanishes (CM 3.2.5 last display, 3.2.6 last display): the archimedean integral ∫ log|f|² c_1(D̄_1)∧… cancels
the horizontal+vertical sums. This is the canonical-height mirror (SQ-2, metric Theorem M(c)) stated as the properness of the
adelic curve. The only non-proper structures on the list are posited: BPS Ex 1.5.5 (drop the places p | N), CM 3.2.9
(restriction to a measurable subset), Sédillot's Nevanlinna S_R (defect log|c(f,0)|, a bounded linear term, the Jensen error of
BYDHS (3)). Falsifier: a canonical (geometry-fixed) adelic curve on record whose defect is nonzero.

P4 (Zero side; CITED-READ). The one framework in which the zero side IS a defect is Weil's explicit formula read as a product
formula for test functions (Tate/Connes): Connes App. II (21): ĥ(0) + ĥ(1) − Σ_ρ ĥ(ρ) = Σ_v Pfw ∫ h(u^{−1})/|1−u| d^*u, i.e. the
zero side = D − Σ_v D_v = Δ, the discrepancy between the pole term and the sum of local terms. There R = Δ(h ∗ h̃) is the defect
BY DEFINITION (KT1: "Gram = −Weil by definition"), and its positivity is RH (Thm 5); the finite-S part Σ_{v∈S} D_v is a theorem
(Thm 4) and, on a window L with S ⊇ {p ≤ e^L}, equals the window form — (Precision). Falsifier: a derivation of Δ ≥ 0 from the
S-local trace formula alone, which would be a proof of RH; none is claimed.

P5 (Calibration of the only decidable criterion the defect yields: prime-power support of the Dirichlet-series prime side;
PROVED exact + CERTIFIED). Let Λ_F(n) be the coefficients of −F′/F for F with a(1) = 1. Predictions: ζ and ζ_{ℚ(i)}:
Λ_F supported on prime powers (Euler product; exact). DH (c = [1, κ, −κ, −1, 0] mod 5, dhz1 :134): Λ_DH(6) = (1 + κ²) log 6 ≠ 0
(exact: a(2) = κ, a(3) = −κ, a(6) = 1). EP5 (F/2, F = ζL(χ₋₂₀) + L(χ₋₄)L(χ₅), a(n) = r_{x²+5y²}(n)/2, dhz1 :134–138):
Λ_F(6) = 2 log 6 ≠ 0 (exact: a(2) = a(3) = 0, a(6) = 2). Weng W, W_T: ξ_W is not a Dirichlet series, so the clause is UNDEFINED
(F6); under the record's prime-side assignment (WENG_ZOO §1: c(p^{2k}) = 2 log p, identical for all T) the support criterion
passes W and passes W_T. Consequences for the closure rule: (i) DH and EP5 fail at "no Euler product", as required; (ii) ζ_K
consistent; (iii) W is not failed at an RH-type step (undefined or passed); (iv) W_T is NOT failed at DOM or anywhere — the
criterion is an Euler-product detector and (iv) FAILS; (v) not reached. Falsifier: Λ_DH(n) = 0 and Λ_{EP5}(n) = 0 for all
non-prime-power n ≤ 200 (then the support criterion would not even detect the Euler product).

## 2. Obstruction map (declared now)

N1: any quadratic form built from a measure on places by variance/covariance is a state-type source: reduces to N1 (P1).
Mirror (SQ-2): properness of every canonical adelic curve is the mirror (P3). Lemma W: R has infinite rank; d_S is rank one
(a homomorphism) (P1). Lemma H: not touched (no Hecke algebra enters). KT1: non-proper structures are free weights; R = Δ by
definition (P4). KT39: Δ ≥ 0 as input is RH. KT73: nothing passes. (Precision): the finite-S trace formula on a window is window
positivity (P4). (Phase), (Reach), AH: not reached (no large-value or statistical input). Early stop (PLAN §3): the track's
direction reduces to KT1 + the mirror + N1; expected to be triggered.

## 3. Computation (registered; one script, Arb)

(a) Certify c(n) > 0 for n = 2..60 and c(ν) = (ν³−ν²−ν−1)/(ν^{1/2}(ν²−1)) at ν = 2, 6, 10 (Arb balls, both sides).
(b) Build R's comb Gram and the design matrices of D_w, D^id_w on labels 1 ≤ d < e ≤ 60 (weights for p ≤ 59 and ∞); least-squares
fit (floating, COMPUTED); report relative residuals; certify the lower bound Σ_{non-pp} c(e/d)² as an Arb ball.
(c) Λ_F(n), n ≤ 200, for ζ, ζ_{ℚ(i)}, DH (κ as an Arb ball from its closed form, dhz1), EP5 (exact integers, a(n) from the
divisor-sum formula, cross-checked by brute-force representation counts for n ≤ 200): list the non-prime-power n with
Λ_F(n) ≠ 0 (ball excluding 0), expected none for ζ, ζ_K and 6 among them for DH and EP5.
Budget: < 0.1 CPU-h. Output: out/defect_run.txt with md5 in the memo.

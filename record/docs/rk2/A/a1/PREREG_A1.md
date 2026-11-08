# PREREG_A1: RK-2 track A1 (numerics), conductor-family certification of R_K

Agent A1, 2026-11-06. Written BEFORE any run that decides anything. The only computation so far is a1_family.py (the field list:
class numbers by counting reduced forms, least split / non-inert primes, primality). It evaluates no Weil form and decides nothing.
conjecture1_proved = False. Nothing here is progress on RH or GRH.

Binding: rk2/RULES.md; PLAN.md §4 (KT-RK2, IN FORCE); A/PREREG_LEAD_A1.md ce941ac7 (unedited); A0 = A/MEMO.md 8195263e
(Theorems C, D, G, O, Corollary O′), REVIEW_RK2_A0. Pipeline = rk1/scripts (rk_fz, rk_design, rk_schur, rk_bchol, y1copy/),
COPIED into rk2/A/a1/; rk1/ is never edited. Window convention (KT-RK2 Q1): L = half-support, V_L = C_c^∞(−L, L).

## 0. Quantities

- **c_K(L)**: the certified floor of Theorem RK (rk1 §2.2): R_K(g) ≥ c‖g‖² for every complex g ∈ V_L, Arb (CERTIFIED). ONE joint
  Arb Schur bound λ ≥ λ_max(P^K_{L′}) on the K-operator (rk_schur); never through R_ζ, R_χ.
- **L_K**: the largest window certified positive in this run. Honest reading, registered now: for these fields R_K ≥ 0 on EVERY
  V_L is GRH for ζ_K, so no positivity failure is expected; L_K is COST-CAPPED. The pipeline's own wall is the operator wall of
  Theorem RK: T♯ must pass T_op = Ω_K^{−1}(λ), i.e. 2 log T_op ≈ λ_K(L′) − ℓ + 3.68, and the head size is N_cut ≈ e·L·T♯/2 + slack.
  So L_K measures where the joint Schur bound λ_K(L′) meets the conductor ℓ + O(log cap), not where R_K stops being positive.
- **μ_up(D, L)**: an Arb UPPER bound on inf R_K/‖g‖² over V_L, = min over the test functions sinh(ηv), cosh(ηv), η ∈ {0.05, 0.15,
  …, 0.55}, of R_K(g)/‖g‖², evaluated with A0's position-space evaluator (a0_lib.R_eval, coef_field(D); PROVED formula, A0 §1).
- **L_cert^C(D)** = max{L_i = i/64 : F(L_i) ≤ ℓ} from A0's certified grid (a0_law.json Fgrid); defined for ℓ ≥ 7.6028.
- **L_det(D, η)**: Theorem D's law value (a0_det.Ldet: a ∈ [0.51, 3], upper root), on the η-grid
  G_η = {0.05, 0.1, 0.15, …, 0.45, 0.47, 0.49, 0.495, 0.499}. L_det = 0 means Corollary D0 already excludes the zero.
- **L_ceil(ℓ)**: A0 Theorem O's ceiling (from a0_law.json Gin/Gsp: largest grid L with ℓ ≥ max(G_in, G_sp)).

## 1. Pipeline changes (copies in a1/; nothing else changes)

1. a1_objects.py (from rk_objects): FORMS for general D: all reduced primitive forms with A ≤ nmax (forms with A > nmax represent
   no n ≤ nmax). a_K(n) from them, asserted = Σ_{d|n} χ_D(d) (by a divisor sieve) and Λ_K = (1 + χ_D(p)^k) log p (V3, as rk1).
   Optional object FT95 = A0's F_t at σ₀ = 0.95 (t from a0_ft.json), signed coefficients by Dirichlet inversion, Γ_ℂ, D = −20, r = 1
   (Theorem RK′), if its coefficients are computable to e^{2L′}.
2. a1_design.py (from rk_design): KB tail grids cached per (ε, bk) (they do not depend on the field); β_min = max(0.05, 1.25·μ_up)
   for fixed-L and T1 cells (so the floor is not capped by λ_D ≈ β and c_K is readable), 0.05 for scan/probe cells. T♯ search
   starts at g > 0 (bb's rk1 diagnosis; already in rk_design). margin_plan: 1e−3 if ℓ ≥ 7.6; else exp(−0.85·2L·T*_K),
   T*_K = 2πe^L/√|D| (rk1's κ ≤ 0.82). One retry per failed cell with margin_plan from the COMPUTED est × 1e−3 (and κ + 0.3).
3. Driver: head pickles deleted after the Cholesky of each cell (disk); OPENBLAS/OMP = 1; ≤ 4 workers total.

## 2. Family (selection rule fixed here; list in a1_family.json)

- S (43): all fundamental D < 0 with h(D) ≤ 3 and |D| ≤ 10⁴ (9 with h = 1, 18 with h = 2, 16 with h = 3; all |D| ≤ 907, so ℓ < 7.6:
  Theorem C is vacuous on S).
- R (18): every SPLIT or NON-INERT record holder of lsp_out.txt with 10⁴ ≤ |D| ≤ 3·10⁸. The 9 with p_ni = p_s ≥ 47 (77683, 1333963,
  2404147, 20950603, 36254563, 51599563, 96295483, 114148483, 269497867) carry Corollary O′ content; the others have a ramified
  prime ≤ 5 (or p_ni = 37, 41).
- C (18): for each record |D_R|, the least prime q > |D_R| with q ≡ 7 mod 8: D = −q, 2 splits (p_s = 2), no ramified prime < q.
- G (10): least prime q ≥ 10^k, q ≡ 3 mod 4, k ∈ {3.5, 4, …, 8}.

## 3. Cells per field (cost rule)

- Fixed cells: L ∈ {1.0, 1.5, 2.0}.
- T1 cell (ℓ ≥ 7.6028): L = L_cert^C(D).
- Scan (R, C, G): designs (cheap, planning) on L ∈ {2.25, 2.5, …, 5.0}; run the largest with N_cut ≤ 2000; if certified, one
  refinement at +0.125 if its N_cut ≤ 2000; if it fails, step down one grid point. S: L_K from the fixed cells plus 2.25 if
  N_cut ≤ 2000.
- T3 probe (R, C, G): L_probe = ⌈64·min_η L_det(D, η)⌉/64; run if N_cut ≤ 3000.
- Priority (run in this order; stop at 11 CPU-h, the rest NOT-RUN): controls → T1 cells → R/C pairs (fixed 2.0, scan, probe) →
  G → fixed 1.0/1.5 on R/C/G → S (2.0, 1.0, 1.5, 2.25). Per cell cap: predicted ≤ 1500 CPU-s.

## 4. Controls (run FIRST; failing controls named)

- **K1 (soundness, must REFUSE): EP5 at L = 2.0 and L = 1.6** (both above L* = 1.493945, where W1's certified witness lies in V_L).
  A positive certificate = STOP (pipeline unsound).
- **K2 (planted zero, must REFUSE): F_t (σ₀ = 0.95)** at L = 3.3 (above A0's certified negativity at 1.001·L_det^F = 3.283) if
  N_cut ≤ 3000, else at L = 2.0 (above its COMPUTED first crossing 1.34). A positive certificate = STOP. If the design is infeasible
  (λ too large), record "refused at the operator wall" (weak pass), and say so.
- **K3 (replay): K-23 at L = 2.0 with rk1's own params.json** must reproduce rk1's 1.92503822808711e−8 (the copied pipeline).
- **K4 (every cell, sharp): c_K(L) ≤ μ_up(D, L).** A certified lower bound above a certified upper bound = STOP (bug).

## 5. Registered tests

**T1 (lead).** For every field with ℓ ≥ 7.6028, the T1 cell L_cert^C(D) and every run cell with L ≤ L_cert^C(D) certifies POSITIVE.
Falsifier: one such cell not certified after the retry → STOP, report. Prediction: PASS everywhere; diagnostic (COMPUTED, not a
STOP): c_K(L_cert)/(ℓ − F(L_cert)) ≥ 2 in every T1 cell (A0 FC5 saw 15–30× at the floor).
T1-O (sharp, Theorem O): for the 9 records with p_ni ≥ 47 at fixed L with e^{2L} < p_ni, R_K = R_inert on V_L, so
c_K(L) ≤ ℓ − G_lo^{inert}(L) (A0's certified witness). Violation = STOP.

**T2 (Corollary O′ link). Two competing predictions, both registered; the matched pairs (R_i, C_i), |Δℓ| < 10⁻³, decide.**
- H_lead (the lead's prediction, PREREG_LEAD_A1): large-p_s fields sit near the class ceiling, small-p_s fields certify further:
  L_K(C_i) ≥ L_K(R_i) and c_K(2.0; C_i) > c_K(2.0; R_i), and L_K(R_i) within 0.25 of L_ceil(ℓ).
- H_A1 (mine, before running): the OPPOSITE ordering. Reason: (a) Theorem O's certified witnesses have G_split > G_inert for L ≤ 5
  (1.310 vs 0.678 e^L at L = 2), so split-heavy patterns lose positivity first; (b) the pipeline's wall is λ_K(L′) − ℓ, and an early
  split prime adds comb mass (Λ_K(2) = 2 log 2), raising λ_K. Predicted: L_K(R_i) ≥ L_K(C_i) + 0.25 and c_K(2.0; R_i) > c_K(2.0; C_i)
  in ≥ 2/3 of the pairs; and L_K(R_i) > L_ceil(ℓ) for the p_ni ≥ 47 records (field-specific, beyond the class ceiling).
- Falsifiers: H_lead is falsified if c_K(2.0; R_i) > c_K(2.0; C_i) in more than half of the run pairs. H_A1 is falsified if
  c_K(2.0; C_i) ≥ c_K(2.0; R_i) in at least half of the run pairs. L_K orderings are scored the same way (ties count against both).
- T2-struct (PROVED identity, COMPUTED check): R_K(g) = ℓ‖g‖² + Φ_pat(g), with Φ_pat depending only on χ_D on primes ≤ e^{2L}. So
  for fields with the same pattern up to e^{2L}, μ_K(L) − ℓ is identical. Prediction: c_K(L) − ℓ agrees across such fields (e.g. the
  p_ni ≥ 61 records at L ≤ 2.0) to ≤ 10⁻⁴·|c_K| when uncapped. A miss is reported, not a STOP.

**T3 (STOP rule).** Registered η regime (STOP regime): every field with ℓ ≥ 7.6028 (R, C, G and any S field above it: none), every
η ∈ G_η with L_det(D, η) > 0. A HIT = a certified positive cell with L ≥ L_det(D, η). On a hit: STOP all runs, kill processes,
report to the lead, claim nothing (a per-field numerical statement, conditional on (Iso_K); fails KT item 2).
Calibration regime (NOT a stop, registered here as calibration per A0 MEMO §11.7): fields with ℓ < 7.6028 (all of S). There
Theorem C is vacuous and an overlap near the Corollary D0 boundary η₀(D) is of the strength of evaluating L(σ, χ_D) > 0. Overlaps
are listed with η and η₀(D) − η. Prediction: overlaps occur for some S fields, all with η ≥ η₀(D) − 0.15.
Prediction for the STOP regime: NO hit; min over fields of L_det(D, η) − L_K ∈ (0, 1.5].

## 6. Fit (COMPUTED; the cells are CERTIFIED)

- Large ℓ (R, C, G), uncapped cells, per fixed L: OLS c_K = α(L)·ℓ − γ(L). Prediction α ∈ [0.9, 1.1] (slope 1 exactly within a
  pattern), γ(L) ∈ [G_lo^{inert}(L) − 1, F(L)].
- Small ℓ (S): log c_K(L) = −κ·2L·T*_K + b; prediction κ ∈ [0.3, 0.9] (rk1: 0.19–0.82).
- L_K(cap) for R/C/G: prediction in [2.25, 4.25]; S: L_K = 2.0 for ≥ 90% (cap-bound).
- Report with uncertainty (OLS standard errors, residual range); labelled COMPUTED.

## 7. Scoring and outputs

Score against KT-RK2 §4 only (items 0–7), and state (Derived sign lost) (i)/(ii). MEMO.md in a1/: certified table, T1/T2/T3, fit,
scoring, OPEN. Budget 12 CPU-h; disk floor 40 GB; no .npy > 10 MB. Feasibility amendments, if any, go to PREREG_A1_AMEND*.md with
mtimes, before the runs they govern.

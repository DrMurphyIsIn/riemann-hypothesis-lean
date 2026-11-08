# RK-1 PREREG (track agent, 2026-11-05; written before any proof or deciding computation)

conjecture1_proved = False. A certification result, not progress on RH. The lead's goal is PREREG_LEAD.md (31ff233c), unchanged.
Done before this file (non-deciding, float planning only): `scripts/plan_ops.py`, the compressed λ_max(P^K_{L′}) (a LOWER
estimate) and the operator wall T_op with Ω_K(T_op) = λ, for K = ℚ(i), ℚ(√−3), ℚ(√−5), ℚ(√−23) and EP5 at L′ = 1.0 … 2.6.
I also checked the coefficient code: Λ_EP5(6) = log 36 and Λ_EP5(9) = 6 log 3, as W1 has them. Nothing positive or negative
about any form has been computed.

## 1. What will be proved and run

- **Theorem RK**: Y1's chain (C1)–(C9) (dq1/Y1/memo.md §2), proved for the Weil form R_K of ζ_K. The ingredients are:
  - Ω_K(t) = log|D| − 2 log 2π + 2 Re ψ(½ + it), the Γ_ℂ density plus the conductor;
  - c(n) = Λ_K(n) ≥ 0;
  - a simple pole, entering as ĥ(i/2) + ĥ(−i/2);
  - λ ≥ λ_max(P^K_{L′}), an Arb Schur bound on the K-operator itself.
- **Theorem RK′**: the same chain for any self-dual F with Γ-data, signed c(n) and the Schur bound on |c|. EP5 and DH are run
  through RK′. For EP5 every input except c(n) is literally the same as for ζ_{ℚ(√−5)}: the Γ factor, Q = √20/2π and the pole.
- **Λ_K is computed from the class group:**
  - a_K(n) = Σ_{classes} r_Q(n)/w over the reduced forms of discriminant D, and Λ_K comes from it by Dirichlet inversion;
  - this is asserted equal to Λ(n)(1 + χ_D(n));
  - EP5 is the same computation with the principal form only.
- **Code:** copies of the Y1 scripts in scripts/y1copy/ (never edited), plus a new generalised pipeline, rk_fz.py (from
  y1_fz3), and rk_geom.py, an independent position-space evaluator.

## 2. Windows and predictions

**Predictions for every K and every window below:** the certificate PASSES. The predicted c lies in the range in the table.

The range comes from the law −ln c ≈ κ·2L·T*_K with κ ∈ [0.4, 1.0], where T*_K = 2π e^L/√|D| is the height at which ζ_K's
zero density (1/π) log(t√|D|/2π) reaches the window's Landau density L/π. The lower end is divided by a further 10. This law
is a crude heuristic, transplanted from ζ (Y1's κ was 0.53–0.78), so a miss is recorded, not fatal.

| L | ℚ(i) | ℚ(√−3) | ℚ(√−5) | ℚ(√−23) |
|---|---|---|---|---|
| 1.0 | [4e−9, 1e−3] | [3e−10, 4e−4] | [5e−5, 5e−2] | [8e−5, 6e−2] |
| 1.493945 | — | — | [8e−10, 6e−4] (EP5 twin) | — |
| 2.0 | [5e−42, 7e−17] | [3e−48, 2e−19] | [9e−20, 6e−8] | [2e−18, 2e−7] |
| **2.25 (target top)** | [6e−60, 5e−24] | [5e−69, 1e−27] | [9e−28, 4e−11] | [5e−26, 2e−10] |
| 2.4 (stretch) | [6e−74, 1e−29] | [4e−85, 5e−34] | [5e−34, 1e−13] | [8e−32, 9e−13] |

**Structural predictions (each failable):**
- (P1) **The operator wall dominates the cost, not the margin.** Ω_K ≈ 2 log t, so T_op ≈ 2π e^{λ_K/2}/√|D|. Planning gives
  T_op ≈ 150 at L′ = 2.0 and about 1100–1300 at L′ = 2.4. The head is then N_cut ≈ eLT♯/2 ≲ 4000 at L = 2.25, so ζ_K windows
  well beyond ζ's record (1.75) are cheap.
  - ζ_K at L = 2.25 costs ≤ 1 CPU-h per field.
  - The ζ_K margins at fixed L are LARGER than ζ's: ζ_K's zeros are denser, so they are harder to avoid.
- (P2) **λ_max(P^K_{L′}) lies strictly between λ_max(P^ζ_{L′}) and 2λ_max(P^ζ_{L′}).** Planning puts it at about 1.15–1.3 e^{L′}.
- (P3) **The order is ℚ(√−3) < ℚ(i) < ℚ(√−23) ≈ ℚ(√−5).** c is smaller for small |D| (T*_K ∝ 1/√|D|).

**Stretch rule (L = 2.4):** run it for a field only if the measured 2.25 cost, scaled by (N_cut(2.4)/N_cut(2.25))^2.3, fits
in half of the remaining budget. Otherwise report the cost and do not run it.

**Re-design rule:**
- A K run refused at the head with no certified negative Rayleigh quotient is a DESIGN miss (the margin target was too
  optimistic). It may be re-designed ONCE with a target 1e−10 × the estimated λ_min. Both runs are recorded.
- A K run with a certified negative Rayleigh quotient of R̃ would not contradict GRH (R̃ ≤ R_K). It is recorded as a refusal of
  the method on ζ_K.

## 3. Calibration (failable by success)

**E1 (the control that MUST FAIL): EP5 at its certified crossing L = 1.493945** (W1 witness −6.8477e−6, supp ⊂ [−L, L]).
- **The twin's parameters are identical** to the ζ_{ℚ(√−5)} run at the same L:
  - ε, KB b, T₁, T, T♯, N_cut, the panels and the nodes;
  - λ = max(λ_K, λ_EP5) and A = max(A_K, A_EP5), so that β, η and ‖C_AD‖ are common too.
  The two heads then differ ONLY by the comb term, i.e. only by the prime side.
- **Prediction:**
  - ζ_{ℚ(√−5)} PASSES, with c in [8e−10, 6e−4];
  - EP5 passes (C1)–(C8): β > 0, so it is NOT refused at the operator wall C4;
  - EP5 is **REFUSED at C9 (the head)**, with a certified negative Rayleigh quotient of its head in [−1e−3, −6.84e−6].
- **Named step:** the low-band prime side. The coefficients without an Euler product enter there: c(6) = log 36 (ζ_K: 0),
  c(9) = 6 log 3 (ζ_K: 2 log 3), c(2) = c(3) = 0 (ζ_K: log 2 and 2 log 3), and c(7) = 0 (ζ_K: 2 log 7).
- **Failure conditions:**
  - if EP5 is certified POSITIVE at L = 1.493945, the method FAILS (it would be unsound);
  - if ζ_{ℚ(√−5)} is also refused, the calibration is uninformative. That is recorded, with one re-design allowed.

**E2 (optional, demonstration): EP5 at L = 1.45, below its crossing**, with the twin parameters of ζ_{ℚ(√−5)} at 1.45.
- Prediction: EP5 PASSES (certified positive). W1's COMPUTED class value at 1.475 is +1.67e−3.
- This is not a calibration failure. It shows that the method certifies positivity of a window and does not detect the Euler
  product. A refusal here would mean only that the design is lossy.

**DH (must be refused): L = 1.75**, through RK′ with DH's own data (Γ_R(s + 1), q = 5, no pole, signed b(n), λ = Y1's |b| Schur
bound 6.18419577128656), using Y1's DH twin parameters (out/L175_full/DH/params.json: the head sub-block of orders < 640).
- Prediction: REFUSED at C9, not at C4 (β_DH ≈ 1.858 > 0).
- The certified negative Rayleigh quotients match Y1's −2.6897e−23 (even) and −7.7812e−21 (odd) to ≥ 6 digits. This is also a
  replay check of rk_fz against y1_fz3.

**Split check (KT82 T3).**
- The ζ_K certificate uses one coefficient sequence Λ_K, one Schur bound on P^K and one head. Neither R_ζ nor R_{L(χ_D)} is ever
  formed or bounded.
- Prediction (P4): at L = 2.0 and 2.25 the ζ_K certificate exists although no certificate of R_ζ ≥ 0 exists on record beyond
  L = 1.75 (Y1). So it cannot be a sum of separate ζ and L(χ_D) certificates.
- K stays fixed throughout.

## 4. Validation (before any K number is quoted)

- **V1 (replay):** rk_fz with obj = ζ on Y1's V115 parameters (L = 1.15, KB) must give Y1's floor 8.6750e−44 (V115/certificate)
  to the printed digits.
- **V2 (independent path):** for each K at one L, the stored head block evaluated on g = (1 − (u/L)²)⁴ and u(1 − (u/L)²)⁴ against
  rk_geom.
  - rk_geom is a position-space Arb evaluation: pole 2(c² − s²), Γ_ℂ archimedean kernel 2e^{−u/2}/(1 − e^{−u}) with constant
    log|D| − 2 log 2π + 2ψ(½), primes 2Σ c(n)n^{−1/2}h(log n).
  - Expected: R̃ ≤ R_K, with a gap ≤ 1e−10 relative.
- **V3:** the class-group Λ_K equals Λ(n)(1 + χ_D(n)) for all n used (assert). The EP5 coefficients agree with W1's at n = 6 and 9.
- **V4:** every λ is the Arb Schur sup, rounded up by two nextafter steps and asserted above that sup and above the compressed λ.

## 5. Budget and stop rules

- ≤ 6 CPU-h in total and ≤ 4 workers, with BLAS/OMP = 1.
- Background jobs write DONE files. I poll with sleep ≤ 10 min and never use pgrep.
- I stop if `df` free < 40 GB.
- Planned spend: Schur bounds ≈ 0.5 h; V1–V4 ≈ 0.3 h; L = 1.0 and 2.0 ≈ 0.5 h; L = 2.25 ≈ 2–3 h; E1, E2 and DH ≈ 0.5 h. The rest is
  the stretch.

Outputs go to rk1/out/ (small JSON; pickles deleted after use if disk is tight), and the memo to rk1/MEMO.md.

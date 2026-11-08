# REVIEW_RK6_PLAN (bb): KT review of RK-6 PLAN v0

2026-11-08. **Reviewed:** rk6/PLAN.md, md5 7a0356807e94b9dd43a231499d4e8427 (= PLAN_v0_7a035680.md), read in full (163 lines).

**Re-read for this review:**
- rk5/PLAN.md ff1616ad §1a and §3;
- rk5/GATE_RK5.md 9c4c3ff1 §1–§2;
- rk5/W/MEMO.md 70373c15 §1, §4.7, §5.2;
- rk5/D2/MEMO.md 8de692c1 §2–§3d, §6;
- rk5/REVIEW_RK5_PLAN.md ad5fdbb2 (bb's own R-10);
- rk4/N/V2/MEMO.md 82c0e4cc (V2-A, V2-B).

**AI review by bb, NOT an operator read-back.**
- **Single auditor.** The Fable panel is unavailable until 2026-11-11 15:00 ET, so nothing here had an independent verifier.
- **HEURISTIC numbers.** These are bb's float computations (scratch, not in the team tree; md5s in §5). None carries a verdict. They
  size the D2′ and Q steps.
- conjecture1_proved = False.

## 0. Verdict

**NOT FIT as v0. FIT once F1–F4 are in a v1.** All four are text changes, and no run is needed to make them. F5–F8 can go into the
track PREREGs.

**What is right:**
- the spine: W2 FULL, U as partner, R/Q/D2′ as short probes, B/L5/Lean deferred;
- one slot at a time.

**What needs changing.** Both points the lead asked about. The first is a correction of bb's own earlier ruling.

## 1. Required for FIT

### F1. R-W2's "classical Turán, known" carve-out is wrong and must be removed. This withdraws bb's own R-10(iii).

**What v0 says.**
- §2 R-W2: a certified ∀Z∃d is a STOP "unless it IS Turán's classical power-sum theorem at its stated threshold, which is scored as
  known".
- W2 step 2: "If Turán's theorem reaches inside the band, the (R2) class fires on every admissible Z … classical (Turán): reported as
  known and NOT a candidate."
- W2 step 4: a Farkas dual is a STOP "unless step 2 identifies it as Turán's classical bound".

**Why it is wrong.**
1. **Two different objects.**
   - Turán's second main theorem is an inequality for power sums of complex numbers. In the normalisation max|z_j| = 1, some ν in
     [m + 1, m + n] has |Σ b_j z_j^ν| ≥ (n/(8e(m + n)))^n·min_j |b_1 + … + b_j| (FROM MEMORY; step 2 reads it at source, which is
     right). That is a lemma.
   - A ∀Z∃d in KT-RK5 is a statement in window currency: for every admissible Z, some d has F(d; Z) > 0.
   - bb's R-10(i) (RK-5) already required (R2) firing to be stated in that currency, and W did so: F_R2 = Σ_j a_j Re Σ_{Z off} Ĥ(ρ − s_j)
     − B_on − Θ (W/MEMO §4.7).
2. **In window currency, a ∀Z∃d at a registered (T, ε) is an exclusion.**
   - Suppose the ∀Z ranges over every configuration admissible under the stated theorems. Then ζ's own zeros, with a hypothetical
     target, belong to it, so a ∀Z∃d says no zero sits at depth ε near T.
   - The only exclusions that are "known" at (T, ε) are the zero-free regions, and W's admissibility list already holds the explicit
     ones read: Bellotti (2.1)–(2.4) at T − R′ − 1, PASS. ε₁ was chosen 4·10⁻⁴ relative above Littlewood (2.3) (GATE_RK5 §2.1). So
     for ε ≥ ε₁, no classical theorem is on hand to make such a result "known".
   - If the ∀Z ranges over a restricted class (for instance with the far field fixed on the line), the result is conditional and must
     carry that condition. It is still not classical.
3. **So a certified ∀Z∃d at ε ≥ ε₁ has only two readings, and neither is "known, not a candidate".**
   - **(a) A presumptive error.** STOP: the user hears first, and bb checks.
   - **(b) An explicit theorem, read at source, already excludes the target at (T, ε).** Then W's admissibility list was incomplete:
     Z_ε is not admissible at that depth, and RK-5's barrier is mis-scored there. That is an ADMISSIBILITY DEFECT in RK-5 W. ε₁ is
     re-derived from the stronger region, W is re-scored, and GATE_RK5 is amended.
4. **The step-2 inference is invalid.**
   - "Reaches inside the band" (m₀ + n_adm(L) within the ν range) is a necessary condition for Turán's bound to apply, not a firing.
   - Firing needs Turán's guaranteed lower bound, carried through the detector's weights, to exceed B_on + Θ + E^{R2} + J.
   - The record already prices the loss:
     - V2-B: an admissible configuration CAPS the guaranteed zero-side signal at ≈ e^{−Cn}|z₀|^ν on its subclass (rk4/N/V2, B-2).
     - V2-A: companion-robust Turán detection NEEDS L ≥ 0.15–0.28 log T. That is necessity only.
5. **The decided range is not open to Turán.**
   - W's certificate says F_R2(d; Z_ε) ≤ 0 for every (R2) detector with 2 ≤ ν ≤ 2·10⁴ (W/MEMO §4.7: Regime A CERTIFIED, Regime B
     PROVED + CERTIFIED). bb has not audited it: GATE_RK5 §2.2 says "calibration only, unaudited".
   - A claimed window-currency firing on every admissible Z at some ν ≤ 2·10⁴ would contradict that certificate. It is then a STOP on
     both until resolved, and the first job is bb's audit of W §4.7.
   - The live contest is only over ν > 2·10⁴, which is what W2 step 1 tests.

**Why bb got this wrong before.**
- R-10(iii) (REVIEW_RK5_PLAN, 2026-11-07) treated "Turán's theorem is classical" as if it made its consequences classical.
- R-10(i) is right, and it is exactly what exposes (iii). Once firing is in window currency, the consequence is an exclusion.
- **Effect on RK-5: none.** No RK-5 result used (iii). W found no ∀Z∃d (W/MEMO §1, Arm 2: "No STOP of any kind"), so GATE_RK5's
  verdict is unaffected.
- bb's BB_PROPOSALS KT note (R-W2) copied the same wording. It is withdrawn too.

**Fix in v1.**
- **R-W2 reads:** "Any certified ∀Z∃d (including an LP Farkas dual) over the admissible class at a registered (T, ε) is a STOP: a
  presumptive error, the user hears first, and bb checks. If it traces to an explicit theorem, read at source, that already excludes
  the target at (T, ε), it is scored as an admissibility defect of RK-5 W (ε₁ re-derived; W and GATE_RK5 re-scored). It is never
  scored as 'known, not a candidate'. Turán's power-sum inequality is a lemma, not a ∀Z∃d."
- **Supersede the old rules explicitly.** KT-RK6 supersedes PLAN_RK5 §1a's "classical Turán STOP (known)" crossover scoring and
  REVIEW_RK5_PLAN R-10(iii). It must say so, because "KT-RK5 in full, by reference" would otherwise carry them in.
- **W2 step 2 becomes calibration.**
  - Compute n_adm(L) and m₀ at source.
  - Report where Turán's ν range sits relative to 2·10⁴ and to step 1's grid.
  - Report Turán's guaranteed bound in window currency at that ν, as a ratio of bound to threshold.
  - Infer no firing from range arithmetic.
- **W2 step 4:** delete "unless step 2 identifies it as Turán's classical bound".
- **§3: the contrarian restates the events behind two priors**, "Turán reaching in band ~0.7" and "dual / STOP in the LP ~0.55".
  - As range-arithmetic and discretisation events, they are fine.
  - As priors on a window-currency ∀Z∃d, they would be priors on beating Littlewood (2.3) at 10¹⁰⁰, and should be registered as such.

### F2. D2′'s pigeonhole quantifier: the direction is right, but the strength must be stated, and step 1 is unreachable at D2's strength

**The lead's sentence is correct as far as it goes:** an every-window alignment statement does not touch a theorem about the
target's own height. The full scope is as follows.
- **It refutes** misalignment statements that are uniform in t over a range containing a window [T, T + H], at the SAME prime set,
  precision and aggregate. That is D2's own form: "whether any unconditional theorem forces the needed misalignment at EVERY T"
  (D2/MEMO §2).
- **It does not touch:**
  - statements conditioned on t being an off-line zero's ordinate. These use the zero itself, through the explicit formula, so they
    are detector content, not D2 inputs (DT-D2 item 3, no circularity). They are out of D2′'s scope either way.
  - almost-all statements. Those are step 2's business, and the scope rule already labels them.

**What "aligned" has to mean.**
- It must be the exact negation of D2's ceiling-moving test (D2/MEMO §3d): a t with
  Σ_{p∈(y_real, y_ceil]} (w_p/‖φ‖²)(1 − cos(t log p)) < D.
- That means near-alignment of most of the swing mass, NOT alignment on K_min primes. K_min (31 / 611) is the number of primes a
  misalignment theorem must FORCE. An alignment has to achieve the complement.
- The per-prime fixed-set form (‖t log p/2π‖ ≥ δ₀ for every p in a fixed S) is refuted at any window scale by a single prime sweeping
  through alignment, with period 2π/log p ≈ 1. That form adds nothing.

**Sizing (bb, HEURISTIC).** Floats, frame-(A) weights with η = ½ at L_ceil (5.4375 / 7.75). The computation reproduces the record's
M′ = 431.700825 / 4592.533739.

| | 1e100 | 1e1000 |
|---|---|---|
| Primes in (y_real, y_ceil] | 5,316 | 372,938 |
| Primes an aligned t must align, if the rest sit at the mean (1 − cos) = 1 | ≥ about 3,988 | ≥ about 315,347 |
| Torus volume of the refuting set: Chernoff bound, with E e^{−a(1−cos)} = e^{−a}I₀(a) | ≤ 10^−3240 | ≤ 10^−278639 (optimum at the λ-grid edge, so likely smaller) |
| For comparison: (2δ_req)^{K_min} | 10^−32.1 | 10^−773.8 |

- (t log p/2π)_p is equidistributed on the torus, because the log p are ℚ-independent. So an every-window guarantee for a set of
  volume V needs H ≳ 1/V. (SKETCH: otherwise most windows miss the set, which contradicts unique ergodicity.)
- Hence no effective Kronecker or pigeonhole result can put a D2-strength aligned t in every [T, T + H] with H ≤ T, at either height,
  let alone at the RK window scale. The Baker–Matveev constants are not the obstacle; volume is.
- **Read the other way (HEURISTIC):** D2-strength misalignment is expected at every t up to about 10³²⁴⁰.
  - This agrees with FC-ζ ("far from aligned", D2/MEMO §2).
  - It says D2's precise target (D2/MEMO OPEN 3) is plausibly true but needs a genuinely new input.
  - It is not evidence for any exclusion.

**Moments (step 2), sizing (HEURISTIC).**
- The second moment alone gives δ_T ≤ Σa_p²/(2(μ − D⁺)²) for the weighted-mean form: 1.7·10⁻⁴ (1e100) and 2.4·10⁻⁶ (1e1000).
  - Here a_p = w_p/‖φ‖² and μ = Σa_p.
  - This uses Montgomery–Vaughan. Its diagonal is valid for the 2k-th moment while y_ceil^k < T, that is for k ≤ 21 (1e100) and
    k ≤ 148 (1e1000).
- So the registered "δ_T < 1 at k = 4, about 0.6" is one of two things:
  - for the weighted-mean form, near-certain already at k = 1;
  - for the per-prime-uniform form, trivially true and uninformative. The fully misaligned fraction there is
    (1 − 2δ_req)^5316 ≈ 10^−223, so δ_T ≈ 1.

**Fix in v1.**
- **D2′ step 1** states the refuted form exactly, as above, including both "does not touch" items.
- **Volume pre-check first.** It is registered before any source read, as D2's arithmetic pre-check was. If it holds (as expected),
  step 1 is scored "CLOSED BY VOLUME (calibration)", and the Baker–Matveev read is not needed.
- **The lead's expectation** ("reaches 10¹⁰⁰, not 10¹⁰⁰⁰") names its K and δ. At D2 strength it should be ≈ 0 at both heights.
- **Step 2** names its δ_T form and registers a sharper event, for example the best k ≤ k_max and the δ_T it reaches.
- **The scope rule stands:** whatever D2′ finds is calibration or method scope.

### F3. Q: "λ_max of the target-minus-companion Gram matrix" is not yet a firing law

- **The law is incomplete.** It needs the on-line baseline, the arch and pole terms, and the prime side, not target minus companions
  alone.
- **The prime side carries the unknown phases at γ₀ up to y_ceil**, which is exactly D2's subject. The plan must say how they are
  treated:
  - **With the frame's majorant** (the aligned member c ≡ Λ), each prime power enters as |·|. The objective is then not a quadratic
    form, so λ_max of one matrix is not the firing condition. The class is also still majorant, so the headline "the first
    non-majorant class (RK-3's open item)" would not apply.
  - **With adversarial phases**, firing is ∃a ∀θ: a min-max problem, not one eigenvalue.
- **Must-pass controls in the PREREG:**
  - the law on Z_on is non-firing for every a, certified (this is R-Q's class-defect check);
  - the bare target fires (non-vacuity, as W's (i′));
  - one regression against a W-certified window value.
- **Feasibility.**
  - π(y_ceil) = 5,392 at 1e100: a dense matrix of about 2.9·10⁷ entries, which is fine.
  - π(y_ceil) = 373,706 at 1e1000: about 1.4·10¹¹ entries, which is not certifiable in Arb on this machine.
  - The PREREG gives a feasibility estimate per height, as RK-5's cell counts did.
  - A reduced basis is a SUBCLASS. λ_max ≤ 0 on it is a barrier for that subclass only, though a firing on it is a valid firing.
  - "Dimension π(y_ceil)" means prime-supported coefficients, not every n ≤ y. Name the class that way.

### F4. W2 step 4 (the LP): match KT-RK5's own definitions

- **"An Arb-certified primal witness is a barrier" contradicts KT-RK5 §3**, which says "OPEN = … an LP primal not realised as such a
  Z_ε".
  - The LP is a relaxation over measures. Integer multiplicity and exact data are not LP constraints.
  - A primal is a BARRIER only after it is realised as an integer-multiplicity, exact-data configuration meeting every 0b clause at the
    actual depth, and re-certified over the whole detector continuum (ν included; see F5).
- **A Farkas dual is stronger than ∀Z∃d.**
  - Its detector multipliers form one nonnegative combination d*. d* is a valid inequality, being a sum of valid ones, whether or not
    the registered class contains it.
  - d* fires on every Z in the relaxed class. That is ∃d∀Z, and an exclusion once it is lifted to the continuum. Label it so.
  - At the registered discretisation it is STOP-pending. Before anything is read from it, bb checks the site grid: does it contain
    Z_ε's sites and every admissible displacement?
- **Controls (PREREG):**
  - must-pass: the Arm 1 LP is FEASIBLE with Z_ε as a feasible point. A dual there is a pipeline error.
  - must-pass: with (R2) restricted to ν ≤ 2·10⁴, the LP stays feasible (W's certificate).
  - must-fail: the bare target alone is infeasible, because (i′) fires.

## 2. Carry into the PREREGs (not blocking v1)

- **F5. The ν box (W2 steps 1 and 3).**
  - A registered cap decides only the capped box. RK-5's registered (R2) box (ν ≥ 2, uncapped) stays OPEN above the cap, and the
    record must say so: no "Arm 2 closed" under a cap.
  - Step 1's three ν values are calibration between grid points, unless step 3 proves the range.
  - Define Z_on concretely: Z_ε's far field, every zero on the line, no target and no patch.
- **F6. U.**
  - **(a) The band's branch switch is far below the range.** 8 log log T = 0.95·¼ log(T/2π) at log T ≈ 176.0, that is
    T ≈ 10^76.4.
    - [10¹⁰⁰, 10¹⁰⁰⁰] and T₃ = 10³⁰⁰ all sit on the 8 log log T branch (at 10³⁰⁰: 52.30 against 163.62).
    - So the registered risk is moot for the prediction. It matters only if a tail lemma or a cover reaches below 10^76.4.
  - **(b) Define the lower depth end properly.** "ε_LW" is bb's own shorthand (BB_PROPOSALS). Define the lower end as the union of
    every explicit region in the admissibility list ((2.1)–(2.4) at T − R′ − 1), not Littlewood alone, and prove which one binds over
    the cover.
  - **(c) Re-run every 0b clause at T₃,** at the actual depth. Register in advance how the shape-checked Révész clause and the DMV
    check are treated.
- **F7. R.**
  - "Survives" means admissible (every 0b clause, at the actual depth) AND non-firing. Perturbations can break admissibility before they
    break the barrier.
  - Report σ_crit with the admissibility status at each step.
- **F8. Process.**
  - W's library re-test comes before the W2 PREREG's G-6.
  - The D2′ volume pre-check comes before any source read.
  - bb's KT check of each PREREG is relayed verbatim before G-6, as in RK-5 after the two breaches.

## 3. What stands as written

- The joint table and the spine (§0).
- W2 steps 1 and 3.
- U steps 1–3 and R-U.
- The R probe and R-R, with F7 added.
- The deferrals.
- KT-RK6's R-R, R-Q, the process rules, and R-D2′'s scope rule.
- The overall prior (gate NO with no exclusion, 0.95).

## 4. The two points the lead asked about

- **R-W2 carve-out:** remove it (F1).
  - A ∀Z∃d in window currency at ε ≥ ε₁ is never "classical". It is a STOP, or an admissibility defect of RK-5 W.
  - bb withdraws its own R-10(iii).
- **D2′ quantifier:** every-window alignment refutes only t-uniform misalignment at the same strength. At D2's strength, that
  alignment is unreachable by volume (F2).

## 5. Provenance

- **bb's scratch scripts** (numpy floats; not in the team tree):
  - d2v.py (the refuting-set volume, Chernoff): md5 aa8070359b5776cb1ddac1f179ab7fce;
  - d2m.py (the second moment): md5 57cda62deab8527ed88c94d24bd387b7;
  - plus an inline band-switch and π(y) count.
- **Agreement with the record.** M′ matches D2's certified values to 4 decimals at both heights, and K_min = 31 reproduces at 1e100.

AI review by bb, NOT an operator read-back. Nothing is in force without the user's word.

## Delta (2026-11-08): PLAN v1 3b4c893c (= PLAN_v1_3b4c893c.md; v0 kept). FIT

bb read the whole v0 → v1 diff. Only the header, W2 steps 2 and 4, U step 1's band note, Q, D2′, R-W2 plus the supersession clause,
and §3's prior rows changed.

- **F1 ✓.**
  - R-W2 carries bb's wording, plus the cap and Z_on clauses from F5.
  - The supersession clause names PLAN_RK5 §1a and R-10(iii).
  - W2 step 2 is calibration: it reports a bound/threshold ratio and infers no firing from range arithmetic.
  - Step 4's "unless" is gone.
  - The ν ≤ 2·10⁴ contradiction routes to a STOP, with bb's audit of W §4.7 first.
- **F2 ✓.**
  - The volume pre-check comes first, and "aligned" is the exact negation of §3d.
  - The refuted form and both "does not touch" items are stated, and the per-prime fixed-set form is dismissed.
  - The lead's expectation is ≈ 0 at D2 strength, and the moments name the weighted-mean δ_T.
- **F3 ✓.**
  - The class is named (prime-supported) and the complete law is required in window currency.
  - One phase treatment is registered: majorant ⇒ a majorant-class extension decided by a certified max over a; or adversarial
    ⇒ ∃a∀θ.
  - λ_max counts only if it is proved to be the firing condition.
  - The three controls are in, along with per-height feasibility (10¹⁰⁰⁰ not certifiable) and the subclass reading.
- **F4 ✓.**
  - An LP primal is OPEN until realised.
  - A Farkas dual is ∃d∀Z and STOP-pending, with the site-grid check.
  - The three controls are in.
- **F6(a) ✓.**

**Nits (for the PREREGs; not blocking):**
- **N1 (D2′ step 1): the status of the volume argument.** "An every-window guarantee needs H ≳ 1/V" is PROVABLE for guarantees
  claimed for ALL T. The proof:
  - every window then contains a visit to A, and the flow speed is |v| = (Σ(log p/2π)²)^{1/2};
  - so the r-neighbourhood A_r is occupied for time ≥ 2r/|v| per window;
  - unique ergodicity gives occupation density vol(A_r);
  - hence H ≥ 2r/(|v|·vol(A_r)). vol(A_r) is bounded by the same Chernoff method at D⁺ + 2π(Σa_p²)^{1/2}·r.

  For a guarantee claimed only over a bounded T-range near 10¹⁰⁰, it stays HEURISTIC, because effective equidistribution at that
  scale is itself an effective-Kronecker input. Score "CLOSED BY VOLUME" as PROVED for the all-T form and HEURISTIC for a bounded
  range, or state which form step 2 would have read.
- **N2 (§3): who owns the restated priors.** The contrarian's 0.7 and 0.55 rows now name new events, and the lead wrote the
  restatement ("restatement per bb F1"). Registered expectations belong to their authors, so the contrarian confirms both restated
  events (relayed verbatim) before the W2 PREREG's G-6.

**Verdict on v1: FIT.** KT-RK6 is ready for the user's approval (§4). bb's FIT is technical; it is not an authorisation.

AI review by bb, NOT an operator read-back.

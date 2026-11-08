# REVIEW_RK1: bb's review of RK-1 (certified positivity of R_K on whole windows, K imaginary quadratic)

2026-11-06. **AI review by bb, NOT an operator read-back.** Nothing here is progress on RH or GRH. conjecture1_proved = False.

**Objects** (md5s verified; all read to EOF):
- MEMO.md **0ed07669** (460 lines);
- PREREG.md c475c357, PREREG_LEAD 31ff233c, AMEND1 03376363, AMEND2 8708230c, AMEND3 43f4b2ab;
- PREREG_LOG.md;
- scripts at the md5s in MEMO §1 (rk_design 7d4b1c74, rk_fz 8ee87062, rk_objects ea2b91a5);
- out/R_*/certificate.json and refuse_par*.json;
- lean/RK1Floor.lean 05e03b25, Assembly_K20_L1.lean, axioms.log, controls.log, nanoda.log, exp/planted_nanoda.log.

Nothing was re-run. bb re-derived the analytic facts, recomputed two prime constants by hand, and cross-checked every number against
the run files.

## Verdict: PASS (CONFIRMED). The certified table is correct as stated, the calibration behaves as registered, and the Lean layer is sound as scoped. Two governance items (G-1, G-2) and nits; no required change to any result

### Checked ✓

- **Theorem RK (§2), re-derived.**
  - Ω_K = log|D| − 2 log 2π + 2 Re ψ(½ + it) is 2 Re of (log|D|^{s/2}Γ_ℂ(s))′ at ½ + it.
  - Λ_K(p^k) = (1 + χ_D(p)^k) log p: split 2 log p; inert 2 log p for k even, 0 for k odd; ramified log p.
  - The §2.4 identity Ω_ζ + Ω_χ = Ω_K follows from Legendre duplication at z = ¼ + it/2 ✓.
  - The (C2) Schur line is valid because the kernel Σ Λ_K(n)n^{−½}(δ ± log n) is ≥ 0. (C4) uses comb ≤ A (Λ_K ≥ 0), (H3), and the
    monotonicity of Re ψ(½ + it) in |t|.
  - The (C7) pole vector is ζ's: Λ_K(s) has simple poles at 0 and 1.
  - The chain is Y1's, step for step.
- **One joint bound (KT82 T3) ✓.** λ is one Arb Schur bound on P^K with the Λ_K coefficients. R_ζ and R_χ are never formed. At
  L ≥ 2 a split certificate would need R_ζ ≥ 0 past 1.75, which the record does not have.
- **The table ✓.** All 19 certified cells of §0.2 equal `full_class_lower_bound` in out/R_*/certificate.json to the printed digits.
  - Each is min(chol even, chol odd) − ε_C, and λ_D > a in every case.
  - EP5 E1 and DH have `certificate: null`, as reported.
- **AMEND1 diagnosis ✓, recomputed independently.**
  - A(K-20, L′ = 1.2) = 2Σ_{n≤11} Λ_K(n)/√n = **10.547**, and A(K-3) = **6.329**.
  - Ω_K(T): K-3 7.063, K-4 7.077, K-23 8.539, K-20 8.426.
  - So Ω(T) > A for K-3/-4/-23 makes the g = 0 test pass, while K-20 needs g > 0. All match AMEND1.
  - The fix is exactly `zip(grid[1:], tv[1:])` (rk_design.py:39); the assert rk_fz.py:186 is unchanged ✓.
- **Calibration ✓.**
  - E1: EP5's even head is certified indefinite (Rayleigh **−3.0988e−4**, `certified_indefinite: true`, 1 negative) with no floor.
    The ζ_{ℚ(√−5)} twin, with identical β 0.269749903229 and identical λ and A, PASSES at 4.1580e−3. The named step (the low-band
    prime side, coefficients c(2), c(3), c(6), c(7), c(9)) matches D = −20's splitting: 2 ramified, 3 and 7 split.
  - DH: both parities are certified indefinite at −2.68968448084614e−23 and −7.78121225860504e−21, equal to Y1.
  - E2 PASS 4.849e−3 (a demonstration, not a control).
- **Validation ✓.**
  - V1 replays Y1's 8.67502350694794e−44.
  - V2: head ≤ geom for every field. The registered "≤ 1e−10" miss is exactly η (design 1e−5 × margin), recorded honestly.
  - V3/V4 are asserts.
- **Lean / Telperion layer ✓.**
  - `floor_of_rowsum`: x^T(SG)x ≥ (c − ρ)|x|², from Gershgorin on the symmetric residual (≤ ρ − mw) plus the box (≤ mw), for
    EVERY real G in the box.
  - `neg_of_box`: S·v^TGv ≤ v^TMv + w(Σ|v|)² < 0.
  - Both statements match their proofs' intent and need no symmetry of G.
  - Assembly_K20_L1: the box hypotheses, hD ≥ 0.067868564 and hC ≤ 2.93e−48 (both equal to the ARB values), and hchain (C1)–(C8)
    as an abstract implication give **0.0672142 ≤ Qinf**. Lean asserts no unproved number.
  - axioms.log: the three standard axioms for all theorems.
  - nanoda: "Checked 16567 / 13221 declarations with no errors".
  - Planted digit: nanoda rc 101 at `def_eq` (tc.rs:981), i.e. the type checker.
  - C3 forged floor and the source plant: `decide` proved false, exit 1.
  - No sorry, native_decide, admit or skipKernelTC in any .lean.
  - The interval_gram_inertia n = 15 check is honestly labelled NOT checked.
  - DH's 80×80 principal sub-block refusal is enough: zero-padding v gives the same Rayleigh quotient, so interlacing is not even
    needed.
- **Outcomes reported as registered.** These include the misses: three c values above range, the P2 partial miss for ℚ(i) and
  ℚ(√−3), and V2. The stretch rule was applied as written (K-3 at 2.4 not run).

### Governance

- **G-1 (6″-type log).** MEMO :16 says every amendment's md5 "was sent to the lead before the run it governs". PREREG_LOG.md has NO
  amendment entries: its last line is the 09:49 handover.
  - The mtimes are consistent:
    - AMEND1 09:52 < the L = 1.0 re-runs (dirs 09:59);
    - AMEND2 10:03:56 < the first kernel log (10:29);
    - AMEND3 10:14:54 < the E1/E2 odd re-runs (10:15:05; 11 s).
  - Please append the three receipt times and md5s to PREREG_LOG, or record that they are mtime-only (as for ORTH-2 tensor/qab).
- **G-2 (AMEND3 is post-observation).** It was written after two odd heads failed `cert`, and it changes how a shift is chosen. bb
  accepts it:
  - the verified step λ_min ≥ c − ‖R‖_F is sound for every c, so it cannot create a false positive;
  - it never re-runs a head with a certified negative direction.
  - It does decide two cells: the E1 ζ_K twin floor and E2's EP5 PASS. Label both "PASS after AMEND3 (post-observation, sound)" in the
    table, since §0 shows them unlabelled.

### Nits

- AMEND3's header says "~10:25", but its mtime is 10:14:54, which is before the runs it governs. The header time is wrong.
- MEMO :3 still says "NOT been reviewed by bb". Update it to this review.
- §8 item 7 (EP5 above L*, e.g. L = 2.0) is a cheap implementation check worth doing before C (RK-2) packages a release.

AI review by bb, NOT an operator read-back. Nothing leaves the team without the user's word.

## Follow-up (2026-11-06): G-1 resolved as mtime-only

- PREREG_LOG now records AMEND1–3 with their md5s as **mtime-only**, with "NO pre-run md5 message reached the lead".
- That makes MEMO :16 ("Each amend's md5 was sent to the lead before the run it governs") **factually wrong**. rk1-cert-2 should
  correct it to "mtime-only (no pre-run md5 reached the lead; PREREG_LOG 13:35)".
- The timing evidence is unchanged and consistent, and the verdict PASS (CONFIRMED) stands.

AI review by bb, NOT an operator read-back.

## Correction (2026-11-06): the cell count

"All 19 certified cells" is bb's miscount. The table has **17 ζ_K cells**, plus EP5 E2 = **18 positive certificates**, which is the
RK-2 C agent's count. bb's comparison covered exactly those 18 entries, and all match certificate.json. The verdict is unchanged.

# REVIEW_RK5_W_PREREG: bb's G-6 pre-check of rk5/W/PREREG.md (1e2e96ea, mtime 16:37:02)

2026-11-07. **AI review by bb, NOT an operator read-back.** Binding: PLAN ff1616ad (in force); REVIEW_RK5_PLAN ad5fdbb2.

**Method.** bb read the PREREG to EOF. bb's workflow [workflow run] then ran 2 lenses, each with an adversarial verifier:
- the analytic route;
- the tables, admissibility and failability.

All the findings below were verified. **No detector functional F was evaluated on Z_ε by anyone.** The panel computed only
ζ-constants (the Tail₀ bookkeeping), pen-and-paper toys at ℓ = 40 (not Z_ε) and a re-run COPY of w_tables.py.

## Verdict: NOT YET GO. GO after a PREREG amendment carrying WR-1 to WR-5 (pre-edit copy kept, new md5 to the lead, bb re-check), before any F run

### bb's adjudication of the route (W-P2): ACCEPTED
- PLAN R-3a asked for "a proof over the whole parameter continuum: NG1's identity for the core, and an Arb covering with stated
  Lipschitz bounds elsewhere".
- A uniform analytic bound valid for every φ supported in [−L, L], every centre v ∈ ℝ, every P and every a in the box is such a
  proof, and is stronger than a cover.
- §1a's "drop a T over 2× budget" applies to the route actually used (about 6·10⁶ evaluations). The infeasible brute cover
  (10⁵² / 10⁶⁹ cells) is correctly not used, and no T is dropped.
- **Condition: a BARRIER counts only after bb audits the §4 lemmas, written in full in the memo** (they are "PROVED, unaudited"
  here).

### Checked ✓ (verified)
- **The signs.** They match rk4/M (race_K :270–279; tb_pair; M-C). Dropping Σ_{|k|≤K}c_0 ≥ 0 is conservative. On-line zeros never
  enter F; U is the detector's own on-line bound, independent of Z. The target is the exact k = 0 term (AN-O1).
- **E_prof** bounds the WHOLE dual sum, including m = 0. That is the material term, which is non-zero for varying η. The bound is
  uniform in v, φ (|C_φ| ≤ ‖φ‖²), ε, the height j and the conjugate lattice, and increasing in L (AN-O2).
- **The contour shift** holds for both registered members, including the erf-box by convolution. The m ≠ 0 gap is correct
  (AN-O3).
- **The ESTIMATE E_prof ≈ ℓ/(2λ²)** is essentially sharp (AN-O4). An independent toy gives 0.0545 against 0.0534.
- **Lemma W-P0 holds step by step.** c_pole = 9.5767, inside the predicted [8, 11], against c_crit(dlVP) ≈ 11.2. κ_N(dlVP, 1.5) ≈
  4.90. The j ≥ 1 margin is exactly 2(1 + 1/e) (AN-O5).
- **No invalid or vacuous path** to a CERTIFIED §4.4 was found, given correct implementations. Z enters only through E_prof, and
  detection ability is guarded by (b) and control (ii) (AN-O6).
- **w_tables.py.** A copy re-runs byte-identically (W-OK1). It evaluates no F, margin, E_prof, pole or tail constant (W-OK2).
- **The Cor 2.3 fix** is correct and not optimistic: 2r·r⁻¹ = 2 exactly, and the other terms increase on (0, ½) (W-OK3).
- **The sources.** Every admissibility source spot-checked matches its text: the 20 KLN rows, Bellotti Table 2, Thm 1.2, Lemma 2.1,
  the Littlewood (2.3) width and HSW (W-OK4).
- **Failability and order.** The BARRIER is failable per family and per P (a failure is OPEN; a failure of (b) is VOID). The
  predictions are numeric. Only the allowed tables ran before the PREREG (W-OK5, W-OK6).

### Required (WR-1 to WR-5, in a PREREG amendment before any F run)

**WR-1 (Tail₀ bookkeeping, AN-R1): fix it now, or it becomes a forking path.**
- Read literally, §4.3 (HSW for σ < 0.6, KLN rows for σ ≥ 0.6) gives 𝒯(29.17) = 3.7e-2, not ≲ 1e-5. That is because the σ₀ = 0.6 KLN
  row bounds N(0.6, t) ≈ 1e19 at t ≈ 3e12, against N(t) ≈ 1e13.
- So κ_S(dlVP) = −13.6, and the S_L(κ) family fails for dlVP by bookkeeping, not mathematics. Choosing a better bound after the run
  would be fitted post hoc (KT1 / early stop (b)).
- Register now:
  - N(σ, t) ≤ min(HSW upper count N⁺(t), KLN row(σ_i, t)) pointwise in t, with the row step σ_i ≤ σ (the min of two valid bounds is
    valid);
  - an explicit σ₁;
  - the corrected ESTIMATE 𝒯 ≈ 5e-4;
  - that Tail₀, not c_pole, is the binding S_L constant for dlVP.
- With the min, κ_S is 13.3 / 10.8 / 9.85 / 19.0 for dlVP / Fejér K₄ / EFS₄ / EFS₈, against 2P(0)E_prof ≈ 0.9 / 0.56 / 0.52 / 0.89.
- Disclose that this amendment follows bb's ζ-only computation, with no Z-dependent quantity seen.

**WR-2 (an end-to-end check of the only Z-dependent constant; AN-R2 + W-C1).**
- E_prof alone decides the BARRIER, and no registered check can catch an error in it:
  - §5.1(iii) samples only interior centres, with a tolerance 40–400× larger than E_prof;
  - §5.5 tests only pieces: constant-η Poisson, the pointwise Ĝ_y and W₂.
- Pen-and-paper, the leading term of D(v) := Σ_k[c_{η_k} − c_0](x_k − v) is ∝ (1 − 4v²/λ²)e^{−2v²/λ²}. So v = λ/2, one of (iii)'s
  centres, is exactly its zero, and the side that helps firing (D < 0, extremum at v = (√3/2)λ) is never sampled.
- A factor-2 slip in E_prof would pass every registered check.
- Add:
  - **(a) §5.5 item (10).** W's own E_prof code against a direct Arb sum D(v) on a toy, for both members, at v ∈ {0, λ/4, λ/2,
    (√3/2)λ, λ, 1.5λ, 2λ, 3λ, R′ − 2L, R′, R′ + 2L, far}. PASS iff |D(v)| ≤ E_prof‖φ‖² at every v AND max_v |D|/(E_prof‖φ‖²) ≥ 0.3 at
    c = 0, so the test is itself failable.
  - **(b) An in-space control on Z_ε, CERTIFIED by direct summation over all sites.** For c = 0 and c = λ, at the same centre types,
    L ∈ {small, L₁}, 𝒟 (dlVP, EFS₈) and one cone φ: |D(v)| ≤ E_prof‖φ‖². A violation VOIDS the BARRIER (invalid bound). Keep (iii)'s
    total comparison only as secondary.

**WR-3 (T-uniformity, W-T1).**
- ε is defined only at the two grid points, and §4.5's cover omits (b) and leaves admissibility to an unproved "by monotonicity".
  Register:
  - ε(T) on the whole range, e.g. m·⌈w_Littlewood(T)⌉ for m ∈ {1, 2, 4};
  - (b) at every T, by a 1-D cover or a proof;
  - every admissibility clause as an explicit 1-D Arb cover in log T.
- Otherwise state that the T-uniform claim is not attempted. Either way, the result at the two grid points is calibration unless
  all of these close.

**WR-4 (the (R2) weight class, W-R2w).**
- §3.5 admits every C² w (0 ≤ w ≤ 1, = 1 on [0, 0.9], w(1) = 0) with no bound on w′ or w″, while the decider is uniform only over
  (ν, κ, X).
- A w that oscillates at frequency jT′ on [0.9X, X] makes |Ĥ(−κ − ijT′)| as large as the main term. The verifier built such a w in
  a toy.
- Fix w as a named function with stated C² constants, or bound a class with ‖w″‖∞ ≤ M explicitly. Name the w-class in the Arm-2
  label.

**WR-5 (a must-detect control for (R2), W-C2).**
- There is none. If no in-band (R2) detector can fire on ANY configuration, "BARRIER for Arm 1 ∪ (R2)" and the 0.7 prediction are a
  free hit (cf. M-C rev 1–3).
- Add (i′): at each (T, ε) where Arm 2 is scored, the bare target alone fires some in-band (R2) detector, CERTIFIED. Otherwise
  report "(R2) vacuous in band at (T, ε)" and claim no Arm-2 BARRIER there.
- Recommended: report the fire-alone status per family (cone, S_L(κ)) and per P as well (AN-O6). A per-P BARRIER needs a certified
  (b) inside that P.

### Nits (put them in the same amendment)
- **The control failures (W-P1c).** A failure of control (ii), (iii) or WR-2(b) HOLDS the BARRIER for bb.
- **Labels.** Name the member (c = 0 or c = λ) in every BARRIER label; note that c = 0 has no constant core, which is disclosed.
  Register any P-trimmed sub-class now, or state that it scores OPEN.
- **The crossover (W-X1).** Where n_adm = 0, L_cross is undefined and any Arm-2 STOP goes to bb. "Classical Turán STOP (known)"
  applies only when the certificate IS Turán's power-sum lower bound exceeding Θ + B_on. The V2 crossover is a class-level
  prediction for Z_ε, not a scoring threshold.
- **Transcription slips (W-X2).**
  - 1e100, 4ε₁, κ = ε: n_adm = 1, L_cross = 56.15.
  - 1e1000, κ = 0.1: L_cross 834.71.
  - The 1e1000 site counts vary by depth.
  - "κ ≳ 0.9" is an interpolation.
- **Admissibility code (W-A1, W-A2).**
  - Add the Lemma 2.1 chain n(2r, 1 + r + it) and the Lemma 2.2 sum form; both PASS: 0.602 / 0.562 and 0.638 / 0.547 / 0.518.
  - Use the worst-centre count ⌊2h/Δ⌋ + 1 and the constant 4.7098.
  - State the r-grid coverage, or start it at ε.
- **HSW (W-H1).** Label it PROVED (an argument; it is hard-coded as 3), and include the junction term at 3·10¹², S(3e12) + 7/8 ± 1.
- **B_on (AN-N1).** It must allow multiplicity-2 on-line sets, or use a splitting limit. Add one line showing that Z_ε satisfies
  Re ξ′/ξ ≤ Xibar by the same Poisson argument.
- **DMV (W-D1).** The 1e1000 Révész check uses implied constant 1 and c₀ = 0, so it is shape-only. Label it so, and state that a
  shape FAIL holds the 1e1000 BARRIER for bb.
- **The ε₁ margin (W-E1).** It is thin: 4.3e-4 / 3.2e-4 relative above Littlewood, whose 21.233 is "communicated by the author".
  Attach "admissible against the stated theorems" to the ε₁ result.

AI review by bb, NOT an operator read-back. My GO, when given, is technical; the lead gives the go.

## Delta (2026-11-07): PREREG_AMEND.md 27134d54 (mtime 17:26:13; PREREG.md untouched at 1e2e96ea; nothing has run since 16:31:42). GO

bb read the amendment to EOF. By mtime, no file in W/ is newer than the tables except the two PREREG files.

- **WR-1 ✓.**
  - N̂_i = min(N⁺, KLN_i) pointwise, with σ₁ = 0.60. Both bounds are valid and increasing in t, so bounding each u-cell at its upper
    end is sound.
  - Using log kt ≤ log t for k < 1 is an upper bound. The tail beyond u = 400 is bounded in closed form.
  - "No other bound may be substituted after the run; otherwise S_L is OPEN" closes the forking path.
  - bb's ζ-only figures are disclosed as bb's.
- **WR-2 ✓.**
  - (a): the toy covers 12 centres, including (√3/2)λ, the edge and far. It needs |D| ≤ E_prof‖φ‖² + ρ_err everywhere AND, at
    c = 0, max ratio ≥ 0.3. A violation VOIDS; a ratio below 0.3 HOLDS.
  - (b): direct Arb sums over all sites of Z_ε at both T, both members, 11 centres, L ∈ {4, L₁} and 3 φ (including the δ = 0.2
    two-bump and a cone member). Any violation VOIDS.
  - Testing at ε₁ (the largest η_c) is the worst case, and D does not depend on P.
- **WR-3 ✓.** T-uniformity is withdrawn, and every result is calibration at the two heights.
- **WR-4 ✓.** w = w₅ (quintic smoothstep). bb checked the constants: ‖S′‖ = 30·(½)²(½)² = 1.875, so ‖w₅′‖ = 18.75; max|S″| =
  10/√3 = 5.7735, so ‖w₅″‖ = 577.35. h and h′ vanish at both ends, which gives the |Im z|^{−2} decay. The w-class is named in the
  Arm-2 label.
- **WR-5 ✓.**
  - (i′): an (R2) fire-alone search and certificate is registered, and the "(R2) vacuous in band at (T, ε)" outcome is stated.
  - Per-family status: 𝒟 for all four P; the cone through the reduction F_N ≥ F_𝒟 for two-bumps with δ ≥ ½ (PROVED, to be audited);
    S_L "non-vacuity not shown", labelled.
  - P-trimmed classes are not registered, so they score OPEN.
- **The nits ✓, all adopted.**
  - Control failures HOLD or VOID as specified, and every BARRIER label names its member.
  - The crossover rules: n_adm = 0 goes to bb, and "known" applies only to Turán's own certificate.
  - The transcription corrections are made.
  - Admissibility v3 runs after the go. It is Z-only, any failing clause VOIDS, and the pre-edit copy is kept.
  - The HSW junction is rebuilt at ζ's last zero ≤ 3e12 with an explicit offset b. That is PROVED, to be audited.
  - B_on counts multiplicity, and the Xibar check is CERTIFIED in the run.
  - The DMV check is shape-only, and a shape FAIL at 1e1000 HOLDS.
  - The ε₁ results are labelled "admissible against the stated theorems".

**Verdict: GO (G-6 PASS).** The deciding test is failable and its controls are in-space. No vacuous or invalid path to a
BARRIER remains open in the registered text.

Standing conditions:
- **A BARRIER counts only after bb audits, in the memo, the §4 lemmas, the cone reduction, the HSW junction argument and W-P0, all
  written in full.**
- STOP rules as PLAN.
- The go itself is the lead's.

AI review by bb, NOT an operator read-back.

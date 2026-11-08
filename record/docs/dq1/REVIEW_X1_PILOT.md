# REVIEW_X1_PILOT: bb's independent re-run of X1's L = 1.0 full-class pilot (gate for the L = 1.15 run)

2026-10-31. **AI review by bb, NOT an operator read-back.** No Lean or lake was run. Every run was a copy of X1's code in bb's scratch directory,
with output to the scratch directory. No X1 file was written. BLAS was pinned to 1 thread, and each run used ≤ 4 workers and ≤ 2 CPU-minutes.

**Object.** X1/memo.md **58b92cf86612d85cfe26ff04c1076745** (§14, §0 item 00).
- Pilot script out/x1_pilot_as_run_L1.0.py 583c9eda, library out/x1_pilot_lib_as_run_L1.0.py baad6871, result
  out/pilot_L1.0/pilot_result.json 68a873ff.
- Current code (what the L = 1.15 run will use): scripts/x1_pilot.py dbbf0ef6, scripts/x1_pilot_lib.py 83476f99,
  scripts/x1_geom.py cdec1e14.
- Schur code: scripts/x1_schur_iter.py 6a720adf, x1_schur_exact.py 333aed95, x1_popnorm.py ea66c118.

## Verdict: **PASS** (the gate condition is met; L = 1.15 may proceed on the user's approval)

| check | result |
|---|---|
| (1) Re-run of the as-run pilot (583c9eda + baad6871), L = 1.0, 4 workers | **Bit-identical** to X1's result: all 108 non-timing fields equal. Certificate: full class ≥ **4.216965024183777e−30** (even), odd ≥ 1.0592537251762774e−26. 63 CPU-s |
| (2) Re-run of X1's iterated Schur at L′ = 1.3 (M = 1600, 600 iterations), X1's functions | schur_upper_arb = **3.2339700800620377**, matching x1_schur_iter_scan.jsonl. The pilot uses 3.233970080062038 (rounded up) ✓ |
| (3) **Independent** Schur evaluator (bb's own code, mpmath dps 50, no flint, no X1 code) on X1's final weight | sup (Pw)/w = **3.2339700800620374806**, which is ≤ (2) ✓. Λ(n) is computed independently (n ∈ {2, 3, 4, 5, 7, 8, 9, 11, 13}). All 30 400 sub-intervals are decided (minimum breakpoint gap 1.14e−5), and every cell assignment is decided with a 1e−40 margin. L is taken as double(1.3) ≥ 13/10, so by monotonicity this bounds λ_max(P_{13/10}) |
| (4) Verified Cholesky (lib.chol_floor), read | **Sound.** A midpoint Cholesky L of G − cI; LLᵀ is enclosed exactly in Arb; the residual R is G − cI − LLᵀ with ball entries. Weyl gives λ_min(G) ≥ c − ‖R‖₂ ≥ c − n·max\|R_ij\| for every symmetric matrix in the balls |
| (5) Re-run of X1's current H control (scripts/x1_pilot.py with obj = H, params 35513f7f), L = 1.14 | Reproduced. The pipeline **refuses** H (both parities fail every shift). The independent geometric evaluator certifies **Q^H(v)/‖v‖² = −0.17051388083 ± 4.26e−12 < 0**, and ζ on the same v gives +0.79137570650 ± 6.3e−12. Identical to X1's H_control block |
| (6) Re-run of the **current** code at L = 1.0 (default params identical to the as-run) | **Identical certificate** (4.216965024183777e−30 / 1.0592537251762774e−26). The current library's Bessel radii are 7.7e−121, against 8.5e−223 as-run; both are negligible. So the code the L = 1.15 run will use reproduces the pilot |

## Findings (none blocks the gate)

- **F1 (record correction, H control).** X1's *recorded* H-control result (out/pilot_Hcontrol/pilot_result.json) has
  quad_bessel_rad_max = **2.7e+57**, and its Lommel-vs-quadrature differences are ~1e−75. It was computed with a library version whose
  Bessel balls blew up in the quadrature tables. So the recorded *refusal* was made with uninformative diagonal entries.
  - bb's re-run with the current library (radius 7.7e−121, Lommel diffs ~1e−149) **also refuses**. So the refusal stands with sound
    tables.
  - The certified negativity comes from x1_geom, independent of the tables, and is unaffected.
  - X1 should replace the recorded H-control JSON with a current-library re-run (or cite this one) and note the reason.
- **F2 (library change between as-run and current).**
  - The analytic-ball switch threshold moved from 2^{−HIPREC/2} to 2^{−400}, and a switch was added for when the recurrence ball exceeds
    the analytic bound.
  - Both are valid enclosures: |j_n(x)| ≤ xⁿ/(2n+1)!! for real x ≥ 0, from the Poisson integral.
  - X is now computed at HIPREC. The script adds the H/FF branch and the F2(c)/F3 controls.
  - The ζ-certificate core (A assembly, ladder, tails) is unchanged, and (6) confirms equal output.
- **Scope of this PASS.**
  - It is reproduction (deterministic re-execution, as-run and current code), an independent Schur bound, the soundness of the
    verified Cholesky, and a working negative control.
  - It is **not** an independent re-derivation of every constant: E_off with Trudgian's N(T), E_pole, the Lommel band projection, the
    Liu A.4 disk remainder, and Zhu (13)'s tail/coupling bounds. Those rest on X1's §2 method, which REVIEW_X1 found sound in method.
    They are reproduced here, not re-derived.
  - The certificate remains same-session AI work in the Arb/FLINT trust class, with RH to 11 000 from the kernel ladder (h11000,
    GRANTED).

## bb's files (scratch directory; md5)

| file | md5 |
|---|---|
| x1pilot/run_bb/pilot_result.json (as-run re-run) | cffcf39fb32fa73949bda1cf0e01aad6 |
| x1schur/bb_run_iter.py; w_final_L1.3.npy | 5c6a374ddc98c222c02a33111bd84e89; c57fe20c21137f291bc1313dbc5c9712 |
| x1schur/bb_schur_eval.py (independent evaluator) | 955ecd0cbfea45a774df2e54146f24a8 |
| x1H/run/pilot_result.json (H control re-run) | 029cb85c667cdf47bc5f26c3f77c04a4 |

Not counted: the bb run x1pilot/run_bb_H (as-run script with H params). That script ignores obj = H, so it is not a valid replication of
the control, and it is excluded.

**Erratum (2026-10-31, later; REVIEW_X1_D13 item 6).** The "current code" hash on line 9 (x1_pilot.py dbbf0ef6) was taken before the copy bb actually ran. The copy used in checks (5) and (6) is scratch directory x1H/x1_pilot.py **7d4e6124**; X1 reports that file as dccdb9be at the time. It and the L = 1.15 as-run 33baaad5 differ only in the H-branch ff_matrix precision (2048 bits) and the F2(c)/F3 control branches, all inactive for ζ. So the PASS applies to the ζ path of 33baaad5.

conjecture1_proved = False. AI review by bb, NOT an operator read-back.

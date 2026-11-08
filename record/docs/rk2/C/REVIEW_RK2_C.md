# REVIEW_RK2_C: bb's check of RK-2 track C (the kernel-checked package)

2026-11-06. **AI review by bb, NOT an operator read-back.** Nothing here is progress on RH or GRH. conjecture1_proved = False.

**Objects** (md5s verified; read to EOF unless noted):
- rk2/C/MEMO.md **3d2c7e2a**;
- PREREG.md 0cb64570 (mtime 13:49:58; PREREG_LOG 13:50:15; the first kernel.log build is 14:02:48);
- PREREG_LEAD.md 7d21197e;
- package/MANIFEST.md c361a39f: **105/105 files match md5 AND size**;
- package/README.md;
- lean/RK2PGC.lean f1593203 (to EOF);
- the 18 Asm_*.lean files, the 5 Field files, Refusals.lean and T4_exp.lean;
- instance K23_L1_even (to EOF); the other instances by structure and literals;
- scripts pgc_emit.py, asm_emit.py, controls.py, exp_emit.py, run_export.sh, runplant.sh and leanrun.sh;
- logs kernel/nanoda/controls/Field_*/Refusals.

## Verdict: PASS (CONFIRMED). One required script fix (R-1) before release; nits below

### bb's independent checks

1. **The ARB seam is TRUE for every kernel head.** bb decoded Mz from the Lean literals of all **22** kernel instances (hex and `<<<`/`|||` trees) and compared them against rk1's Arb head pickles named in each instance header.
   - The test was |mid − Mz/S| + rad ≤ w/S for EVERY (i, j), with the upper ball used for the mirror entry.
   - Result: **0 missing entries, 0 violations.**
   - The worst dev/w is 0.17 for every head except the four K-3 and K-4 L = 2 heads. There the Arb radii dominate and dev/w reaches (w − 1)/w, which is correct by the emitter's construction w = 1 + max(⌈rad·S⌉ + ⌈err⌉).
2. **Assemblies (all 18).**
   - The hypothesis sets are exactly {hbe, hbo, hD, hC, hchain} for the 11 kernel cells and {hAe, hAo, hD, hC, hchain} for the 7 cells at L = 2.25 and 2.4. Nothing else is named.
   - Every named number is TRUE against rk1's certificate.json and chol_par*.json, checked as exact rationals:
     - d ≤ the lower end of λ_D;
     - e ≥ the upper end of ε_C;
     - a ≤ the lower end of Arb λ_A, for hAe and hAo.
   - published/full_class_lower_bound ∈ [0.999939, 1.0], matching the MEMO table.
   - The kernel floors are 0.999949–0.999950 of Arb λ_A (all 22 json files), and none lies above it.
3. **bb Lean replay** (plain `lean` v4.34.1 with LEAN_PATH on next1104/cal/lean_build, read-only; no lake; under leanlock).
   - Sources: RK2PGC, K23_L1_even/odd and Asm_K23_L1, copied with MANIFEST md5s.
   - All four compile with rc 0. `#print axioms RK2.Asm_K23_L1.rk_floor` gives the three.
   - lean4export: 71 MB (rc 0). nanoda 37cb87b7 reports "Checked 17114 declarations with no errors".
   - **Must-reject, source:** bb flipped one hex digit of K23_L1_even row 30. Only `blk D 30 10` fails ("decide proved … false"), rc 1.
   - **Must-reject, export:** bb changed a middle digit of K23_L1_odd row 70's literal (2461 digits, occurring ONCE; the new value is ABSENT). nanoda rc 101 at `tc.rs:981 assertion failed: self.def_eq(u, v)`, the type checker, not the parser.
   - The exports were deleted after the run.

### Checked ✓ (the lead's questions)

- **PGC soundness.** The proof in RK2PGC.lean is genuine, and its statement says what the MEMO claims.
  - `digits_unique` is an induction with an Int divisibility step.
  - `digOK_spec` gives digit < 2^b from the mask via testBit.
  - `colFacts` gives three things: the k low digits are exactly H (lower triangular), |L| ≤ 2^(bK−1), and column < X^m.
  - `rowOK_spec` has three parts:
    - accL computes Σ_j R_ij X^j exactly;
    - the a-priori bound |R_ij| ≤ H + cS + mK² < X/2 holds via `hpar`;
    - unique decoding against the offset digits then gives |R_ij| ≤ E.
  - `pgc_floor`: G = (cS·I + LLᵀ + R)/S + Err. The Gram part is ≥ 0, and the error is bounded by (Σ|x|)²·(w + E)/S ≤ m(w + E)Σx²/S. No symmetry of Mz is used.
  - **The max-entry ρ = m(w + E) replacing v1's Frobenius form is sound** (it is the Gershgorin-type bound above, kernel-checked), and it is disclosed.
  - Each instance's `floor` is `pgc_floor D hp hall w ρ (by decide +kernel)`, with hp and the blocks by `decide +kernel` and the blocks chained by the proved `blk_append`.
- **Static scan.** No native_decide / sorry / admit / skipKernelTC / implemented_by / extern / unsafe / initialize / run_cmd / elab / macro / attribute / axiom / opaque / IO anywhere in lean/ or controls/. The only hit is "instance" inside docstrings. The set_options (maxHeartbeats, maxRecDepth, exponentiation.threshold) are elaborator-only.
- **The controls are non-vacuous.**
  - Forged: 5/5 rejected (every block `decide` false).
  - Planted: 5/5 at def_eq tc.rs:981. controls.py asserts that the literal occurs once and that the new value is absent.
  - Exports are 64–281 MB with N = 13 851–21 997. The 16:17 Refusals export was EMPTY (rc 1, 0 bytes, nanoda "Checked 0 … rc 0"): it is disclosed, voided and redone (64 MB, 13 851).
  - Axioms are the three for all 18 rk_floor theorems, the 3 refusals and T4.
- **Refusals.** RK1Floor, EP5_E1_even_neg and DH_L175_{even,odd}_neg80 md5-match rk1/lean.
- **Timing.** Every final export postdates its sources and oleans. The K-4 L2 failed builds are disclosed in part; see N-5.

### Required

- **R-1 (scripts/run_export.sh: vacuous-pass hazard in a release script).** The script passes any export to nanoda and logs
  nanoda's rc.
  - The empty-export run shows the failure mode: rc 0, "Checked 0 declarations".
  - PREREG §3 required "export > 1 MB … N > 0". That was checked by hand, not by the script.
  - Before release, the script must ABORT when the export rc ≠ 0, when bytes < 1 MB, or when "Checked N" has N = 0, and print FAIL. The README's "How to check" should say the same.

### Nits

- **N-1.** The Asm_EP5_L145 docstring says "hchain = Theorem RK (C1)-(C8)". EP5's chain is **Theorem RK′** (rk1/MEMO :187, :238), as MEMO §1's table says. The asm_emit header is generic.
- **N-2.** The pgc_emit.py docstring is stale (v1): "rho = isqrt(2 sum R^2 + 2 m^2 w^2) + 1" and "the kernel re-derives sum R^2". The code and the Lean use ρ = m(w + E) and a per-entry bound.
- **N-3.** README / MEMO §4 on T4: the Lean text is generated by Telperion's Python emitter (unmodified) and uses Mathlib's `Real.exp_bound`. There is no Telperion Lean dependency. Say so, so that a reader does not look for one.
- **N-4.** README: "independent lean4export exports" → "per-field exports". "AI work; not reviewed yet" and MEMO :3 → update. "How to check" should give the build order and say that nanoda needs about 21 GB of RSS for the Refusals export. leanrun.sh points at the deleted lean_env.
- **N-5.** kernel.log shows K4_L2_odd **exit 143** (killed) at 15:46–15:47, after the even file's threshold failure. MEMO §2 mentions only the even failure. Add one line.
- **N-6 (optional).** The controls cover the L ≤ 1.45 instances only. The L = 2 instances use the split-literal encoding. The kernel is the same, so this is not a soundness gap. A forged L2 control (≈ 150 s) would show that the split-literal path is live.

**Final: PASS (CONFIRMED).** The trust classes are as stated:
- KERNEL head floors in 11/18 cells (22/36 heads), given the ARB box. bb verified the box for all 22 heads.
- NAMED-HYP ARB at L = 2.25 and 2.4.
- hD, hC and hchain named in every cell.
- The release candidate is fit once R-1 is done. Publication is the user's word.

AI review by bb, NOT an operator read-back. Nothing leaves the team without the user's word.

## Delta (2026-11-06): MEMO c486ca8d, MANIFEST ca7ebc7e (pre-edit copies in rk2/C/preedit/ verified by md5); PASS

- **R-1 ✓.**
  - `run_export.sh` (34e84201; identical copy in package/scripts) captures the lean4export rc right after the call. It then calls
    `check_export.sh` (c765b502; identical copies) BEFORE nanoda: FAIL on rc ≠ 0 or < 1 MB, with nanoda NOT RUN. After nanoda it
    checks again: FAIL on rc ≠ 0, or when "Checked N … with no errors" is missing or has N = 0. Each FAIL writes the XDONE file and
    exits 1.
  - test_export_guard.log shows 9/9 PASS. It includes real nanoda on an empty export ("Checked 0", rc 0), which the guard FAILs, and an
    end-to-end run on a module that does not export (nanoda.log: "NOT RUN: export guard FAIL").
- **N-1 ✓.** Asm_EP5_L145 differs from 225ab14b only in docstring line 6, which now says RK′. The kernel content is unchanged, so not
  regenerating the exports is fine. Field_EP5.rebuild.out gives the three axioms. asm_emit.py's change is that header string only.
- **N-2 ✓.** pgc_emit.py: docstring only (ρ = m(w + 2^(bE−1)), per-entry bound, full-length columns, chunked numerals); no code
  change.
- **N-3, N-4, N-5 ✓.** The T4 provenance is in the README and in MEMO §4. The README has the build order, the guard, the 21 GB RSS
  and the deleted-clone note. The exit 143 is disclosed in §2.
- **MANIFEST:** 109/109 files match. The diff from c361a39f is exactly the files above plus the guard test and logs.
- **Release nit (not blocking for the candidate).** run_export.sh and check_export.sh use absolute home-directory paths, and the guard is
  called at rk2/C/check_export.sh, outside package/. For a public release, resolve it relative to the script
  (`$(dirname "$0")/check_export.sh`) and parameterise the tool paths.
- **Final: PASS (CONFIRMED).** No open items for the release candidate. Publication is the user's word.

AI review by bb, NOT an operator read-back.

## Delta (2026-11-07): the relative-path cleanup (package MANIFEST 34c17910; pre-edit snapshot preedit/package_ca7ebc7e). PASS

- **No leaks.** bb's grep of package/ for `/Users/`, the username, `/private/tmp`, `claude-0` and UUID patterns finds 0 hits ✓.
- **Data unchanged.** Of 85 differing files, every JSON and Lean certificate/control (68 files) is identical to the pre-edit copy
  after normalising the old absolute prefixes (bb's script). No number or certificate changed ✓.
- **The 17 other differences** are the scripts, README, MANIFEST and two logs.
  - The scripts now source the new scripts/env.sh: PKG-relative paths, with LEAN_ENV, LEAN4EXPORT, NANODA and LEANLOCK from the
    environment. bb read the diffs of pgc_emit.py, check_export.sh and run_export.sh; they are path and message changes only.
  - The guard logic is unchanged.
  - nanoda.log gains the re-run guard test's e2e lines.
- **The guard test.** logs/test_export_guard.log reports "guard tests: 9 passed, 0 failed", from inside package/ ✓. Not re-run by bb:
  it invokes lean4export.
- **The MANIFEST.** All 110 rows verify (md5 and size), and every file except MANIFEST.md itself is listed ✓.
- **Nit.** NANODA and LEAN4EXPORT now default to PATH lookups. README :73 names nanoda 37cb87b7, but a replayer could pick up a
  different binary. Add a one-line check, e.g. print `$NANODA --version` or its md5 in run_export.sh's log header.
- **Publishing is the user's word.**

AI review by bb, NOT an operator read-back.

## Incident check (2026-11-07): rk1/out/R_K-{3,4,20,23}_L1.0, deleted and regenerated by the stalled agent rk1-cert (rk1/INCIDENTS.md)

- **The λ_A bounds reproduce.** All 8 restored Cholesky outputs (4 fields × 2 parities, chol_par{0,1}.json lambda_A_lower) equal the
  package JSONs' arb_lambda_A exactly, as strings ✓.
- **The ARB seam holds on the restored heads.** bb re-ran its own boxcheck.py (decode Mz from the package's Lean literals; check
  |mid − Mz/S| + rad ≤ w/S for every (i, j)) against the regenerated head pickles for all 8 L = 1 instances: 0 missing, 0 violations.
  - The 3 instances with an earlier bb record (K3 odd, K4 even, K20 odd) give digit-identical results.
  - The other 5 have no earlier line in box_all.jsonl. Their worst dev/w is 0.1666–0.1950, all within w.
- **No surviving copy** of the 11-06 head pickles exists, so byte-identity of the regenerated pickles cannot be checked. It is not
  needed: the kernel certificates are the Lean literals, which are unchanged (rk1/lean 11-06 mtimes, per the lead), and the seam and
  the λ_A values are re-verified against the regenerated data.
- **Record the provenance.** rk1/out/R_K-{3,4,20,23}_L1.0 are REGENERATED (13:59 on 11-07, AMEND1 designs), not the originals.
- **Verdict: no effect on RK-1 or the RK-2 C package.**

AI review by bb, NOT an operator read-back.

# RK-2 track C: the kernel-checked package for RK-1's certified cells

Track agent, 2026-11-06. AI work, same session; reviewed by bb (REVIEW_RK2_C.md 9fe25e97: PASS, CONFIRMED; R-1 and nits N-1..N-5
addressed in §10), NOT an operator read-back. Release candidate only: publication is the user's decision.

**conjecture1_proved = False.** Nothing here is progress on RH or on GRH. Track C is infrastructure (KT-RK2 §4, "Other
outcomes"), so it is scored as calibration, never as exclusion. Every statement covers one FIXED window.

**Binding files:**
- PREREG_LEAD.md 7d21197e
- PREREG.md 0cb64570, mtime 13:49:58, sent to the lead before any build. The first Lean build ran at 13:53.

**Labels:**
- KERNEL: checked by the Lean 4.34.1 kernel AND by nanoda 37cb87b7, with axioms ⊆ {propext, Classical.choice, Quot.sound}.
- ARB: python-flint ball arithmetic from RK-1.
- NAMED-HYP: carried into Lean as an explicit, undischarged hypothesis.
- PROVED: argued on paper (rk1/MEMO.md §2).

## 0. One screen

1. **The package:** rk2/C/package/ (MANIFEST.md, README.md, lean/, controls/, scripts/, json/, logs/).
2. **All 18 certified cells have a KERNEL assembly theorem** `RK2.Asm_<cell>.rk_floor : published ≤ Qinf`.
3. **The head floor is KERNEL in 11 of 18 cells (22 of 36 heads):**
   - every L = 1.0, 1.45 and 1.493945 cell (K-4, K-3, K-20, K-23, the K-20 twins and EP5 E2);
   - all four L = 2.0 cells, including K-3 at m = 983 with a floor of 7.1e−35.
   - In those cells each head floor is a theorem for every real matrix in the ARB box.
   - The 7 cells at L = 2.25 and 2.4 (14 heads, m = 1597–4179) keep their head floors as NAMED-HYP ARB (`hAe`, `hAo`), as
     PREREG predicted.
4. **The new kernel shape, PGC** (lean/RK2PGC.lean, Mathlib only, proved once), made m ≤ 983 feasible.
   - It checks packed rows: O(m) big-number operations per row.
   - The proof covers unique signed base-X decoding, the bit-mask digit bounds, and a residual bound with no symmetry needed.
   - The proof caught a sign error in my first computational draft (§2).
5. **Controls (PREREG §3) all behave as registered:**
   - forged certificate ×5 objects: rejected by `decide`;
   - planted digit ×5 objects: nanoda rc 101, `assertion failed: self.def_eq(u, v)` at tc.rs:981, the type checker;
   - axioms are the three standard ones; the forbidden-word grep is empty; every export is > 60 MB with N > 13 000
     declarations.
6. **Cost:** about 2.7 CPU-h of the 4 CPU-h cap (§9).

## 1. Cells and trust classes

Published = min(a, d) − e, rounded down to 6 significant digits, where:
- a is the common head floor, KERNEL or ARB, rounded down to 7 digits;
- d is the lower end of λ_D (ARB) to 8 digits;
- e is the upper end of ε_C (ARB) to 3 digits.

"rel" is published / certificate.json `full_class_lower_bound`. The prediction was ≥ 0.9999; all cells HIT.

| cell | m (even/odd) | head floors | published ≤ Qinf | rel | λ_D, ε_C | chain (C1)–(C8) |
|---|---|---|---|---|---|---|
| K-4 L1.0 | 124/124 | **KERNEL** (PGC; S = 2^94/2^80) | 4.64303e−6 | 0.999949 | NAMED-HYP ARB | NAMED-HYP (PROVED on paper) |
| K-3 L1.0 | 136/135 | **KERNEL** | 8.91971e−8 | 0.999949 | ARB | same |
| K-20 L1.0 | 116/115 | **KERNEL** | 6.72109e−2 | 0.999948 | ARB | same |
| K-23 L1.0 | 109/109 | **KERNEL** | 2.60475e−1 | 0.999946 | ARB | same |
| K-20 L1.45 (E2 twin) | 226/226 | **KERNEL** | 1.00434e−2 | 0.999939 | ARB | same |
| EP5 L1.45 (E2 demo) | 226/226 | **KERNEL** | 4.84873e−3 | 0.999948 | ARB | Theorem RK′ |
| K-20 L1.493945 (E1 twin) | 215/215 | **KERNEL** | 4.15778e−3 | 0.999948 | ARB | same |
| K-20 L2.0 | 583/583 | **KERNEL** (S = 2^124/2^104) | 2.28468e−9 | 0.999947 | ARB | same |
| K-23 L2.0 | 607/607 | **KERNEL** | 1.92494e−8 | 0.999949 | ARB | same |
| K-4 L2.0 | 798/798 | **KERNEL** (S = 2^258/2^234) | 2.23681e−29 | 0.999946 | ARB | same |
| K-3 L2.0 | 983/982 | **KERNEL** (S = 2^294/2^272) | 7.12343e−35 | 0.999949 | ARB | same |
| K-20 L2.25 | 1597/1597 | NAMED-HYP ARB (hA) | 2.66799e−14 | 1.000000 | ARB | same |
| K-23 L2.25 | 1626/1625 | NAMED-HYP ARB | 5.63727e−13 | 0.999998 | ARB | same |
| K-4 L2.25 | 1950/1950 | NAMED-HYP ARB | 3.75947e−40 | 0.999999 | ARB | same |
| K-3 L2.25 | 2091/2091 | NAMED-HYP ARB | 6.81721e−48 | 0.999999 | ARB | same |
| K-20 L2.4 | 3690/3689 | NAMED-HYP ARB | 2.69565e−17 | 0.999997 | ARB | same |
| K-23 L2.4 | 3242/3241 | NAMED-HYP ARB | 4.74807e−16 | 0.999999 | ARB | same |
| K-4 L2.4 | 4179/4178 | NAMED-HYP ARB | 4.00189e−48 | 0.999999 | ARB | same |

**Not a separate cell.**
- K-3 L2.4 was never certified in RK-1 (stretch rule).
- The lead file says "19 cells". On disk there are 18 positive certificates: the 17 ζ_K cells of rk1 §0.2 plus EP5 E2. The
  2 refusals are additional (§4).

**Per-head data:** json/<head>.json, giving m, S, B, bK, bE, w, the number of blocks, the kernel floor and floor/Arb λ_A.
- Every kernel floor lies in [0.999949, 0.999950] × Arb λ_A, by the design shift c′ = λ_A(1 − 5e−5).
- No kernel floor is above Arb λ_A (PREREG soundness alarm: not triggered).
- The box radius w is 3 units at L ≤ 2.0 for K-20 and K-23, and 1.5e7 to 6e19 units for K-4 and K-3. That is the Arb radius
  scaled by S, and it is accounted for in ρ = m(w + E).

## 2. PGC: what is proved, and how it was built

**Statements** (lean/RK2PGC.lean, f1593203; `#print axioms RK2.pgc_floor` = the three):
- `digits_unique`: if Σ_{j<n} d_j X^j = 0 and |d_j| < X, then every d_j = 0.
- `digOK_spec`: N < X^n and N &&& mask = 0 imply that every base-2^B digit of N is < 2^b. This is proved bitwise, through
  `testBit`.
- `colFacts`: `paramsOK` implies:
  - each packed column is < X^m;
  - its k low digits are exactly 2^(B−1), so L is lower triangular;
  - every entry satisfies |L_jk| ≤ 2^(bK−1).
- `rowOK_spec`:
  - accL computes T_i = Σ_j R_ij X^j exactly;
  - the mask test on T_i + E·U then forces |R_ij| ≤ E = 2^(bE−1), by unique decoding against the a-priori bound
    |R_ij| ≤ 2^(B−1) + cS + mK², which `paramsOK` keeps below X/2.
- `pgc_floor`: for every real G with |G_ij − Mz_ij/S| ≤ w/S and every x,
  ((cS − ρ)/S)Σx² ≤ xᵀGx whenever m(w + E) ≤ ρ.
  - The proof splits G into cS·I/S, plus the Gram part LLᵀ/S (≥ 0), plus an error with |entries| ≤ (E + w)/S.
  - The error is bounded by (Σ|x_i|)² ≤ mΣx².

**History, disclosed.**
- **v1 (lean/RK2PGC_v1.lean, not in the package).** It summed R² digit by digit (a Frobenius bound) and did not need the
  masks.
  - It kernel-checked K-20 L2.0 even in 597 s (exit 0, Lean only).
  - It was superseded for speed. The PREREG text describes a Frobenius ρ; the package uses the max-entry ρ = m(w + E), which
    is also sound. This is a disclosed deviation in method, not in claim: both prove the same floor statement.
- **v2, sign error.** In my first v2 draft, `rowOK` computed T = M − cI **+** LLᵀ. The soundness proof would not close,
  and the computational definition was fixed before any instance was emitted.
- **The emitter** (scripts/pgc_emit.py, 3bdf6b21):
  - The box comes from the Arb balls of the upper triangle, mirrored, at scale S = 2^(2s).
  - The factor is rk1's `rk_bchol.factor`, imported read-only and unmodified, applied to A − c′I at the head's precision.
  - The residual is exact (fmpz_mat).
  - Literals above 16 384 bits are split into a balanced `<<<`/`|||` tree, because Lean decodes a numeral in time quadratic
    in its length.
  - The emitter is untrusted: the kernel re-derives everything.

**Cost findings that shaped the run (measured):**
- **The kernel cache makes the cost superlinear in the rows per declaration.**
  - One 226-row block took 39 s; the same rows in 10-row blocks took 12 s in total.
  - K-20 L2 even took 1322 s in 125-row blocks and 154 s in 8-row blocks.
  - The package uses blocks of 8 to 10 rows, chained by the proved `blk_append`.
- **norm_num refuses 2^258 by default** (exponentiation.threshold 256), so the generated files set it to 2048. The first K-4
  L2 even build failed only at that `floor_pub` step; it was fixed and rebuilt.
- **Killed build, disclosed.** After that failure I killed the in-flight K-4 L2 odd build (same bug), so kernel.log shows
  K4_L2_odd **exit 143** at 15:46:27–15:47:01. It was rebuilt from the patched file at 15:56:55 (exit 0, 505 s).

## 3. Kernel runs (logs/kernel.log, logs/nanoda.log)

Lean is `lean -o` in an APFS clone of next1104/cal/lean_build (rk2/C/lean_env), with no lake command; every run went through
`ARDA_LEAN_SLOTS=1 leanlock.sh`.

| head(s) | Lean wall | RSS |
|---|---|---|
| L1.0, 8 heads | 7–9 s each (about 5 s of that is the Mathlib import) | ≈ 6 GB |
| L1.45/1.494, 6 heads | 15–17 s each | — |
| K-20 L2 even / odd | 154 / 199 s | 6.9 GB |
| K-23 L2 even / odd | 259 / 212 s | — |
| K-4 L2 even / odd | 516 / 505 s | 7.9 GB |
| K-3 L2 even / odd | 944 / 1189 s | 10.3 GB |

**nanoda 37cb87b7** (permitted axioms the three, `unpermitted_axiom_hard_error`):

| field export | bytes | md5 | declarations checked | nanoda wall |
|---|---|---|---|---|
| EP5 | 75 682 046 | bfb6453e | 17 654 | 9.7 s |
| K-23 | 127 990 768 | 84601bec | 20 015 | 68.8 s |
| K-20 | 127 186 009 | abf96ee7 | 21 997 | 82.6 s |
| K-4 | 198 480 317 | cde6a286 | 20 995 | 165.5 s |
| K-3 (with the kernel L2 cell) | 281 198 012 | 7eb5c75c | 21 922 | 273.3 s |
| Refusals + T4 | 64 256 916 | 04cd471a | 13 851 | 154.3 s (RSS 21.3 GB, the EP5 m = 215 refusal) |

All report "Checked N declarations with no errors", rc 0.
- An earlier Refusals export was empty: the module failed on a stray `#print axioms` of an unimported name. nanoda then
  "Checked 0 declarations", which is the vacuous-pass hazard. **That run is void**; it was rebuilt and re-exported.

## 4. Refusals and T4

- **RK-1's kernel refusals were rebuilt in this package's clone from verbatim copies** (md5 05e03b25 RK1Floor, 593ece94
  EP5_E1_even_neg, bfe2a698 / 048bfcd7 DH neg80).
  - EP5 E1 even neg: 284 s.
  - DH even / odd neg80: 26 / 26 s.
  - Their axioms are the three.
- **T4 (lean/T4_exp.lean).** It brackets e^{L²/8} at L ∈ {1, 1.45, 1.493945, 2, 2.25, 2.4}, using Telperion's
  `exp_enclosure_certificate` and `_exp_lemma`, imported read-only and unmodified.
  - Orders 12–18; 18-digit rational brackets; KERNEL. The Lean text is generated by Telperion's Python emitter (unmodified)
    and uses only Mathlib's `Real.exp_bound`; there is no Telperion Lean dependency.
  - This is the pole factor of K_2 inside ε_C. ε_C as a whole stays ARB.

## 5. Controls (logs/controls.log; package/controls/)

| object | forged (cS raised 1e−3 relative; claimed floor above Arb λ_A) | planted digit (export row literal, occurring once; the planted value is absent) |
|---|---|---|
| K-3 (L1 even) | claims 8.9286e−8 > Arb 8.9202e−8: `decide` proved false in every block; exit 1 | nanoda rc 101, def_eq tc.rs:981 |
| K-4 | 4.6477e−6 > 4.6433e−6: rejected, exit 1 | rc 101, def_eq |
| K-20 | 0.067302 > 0.067239: rejected, exit 1 | rc 101, def_eq |
| K-23 | 0.26074 > 0.26049: rejected, exit 1 | rc 101, def_eq |
| EP5 (L1.45 even) | 4.8536e−3 > 4.8490e−3: rejected, exit 1 | rc 101, def_eq |

- The planted digit is the leading decimal digit of the middle row's packed literal, changed by +1.
- These 1e−3 forgeries test that the block checks are live: forged claims are rejected, not passed.

## 6. Named hypotheses: can an existing emitter discharge them?

I read all six emitters (read-only).

| hypothesis | existing shape? | what is missing |
|---|---|---|
| hbe/hbo (the ARB box of each head) | no | Each entry is a Gauss–Legendre quadrature of spherical-Bessel products against Ω_K with Trefethen remainders. That needs a NEW quadrature-with-remainder shape plus Bessel and digamma enclosures. |
| hAe/hAo (L ≥ 2.25 head floors) | PGC exists | Only cost and disk stand in the way: m = 1597–4179 means 0.3–3 GB of literals per head. Without a new algorithmic idea, the kernel cost grows like m³B, at about 1.5 ns per bit-operation. |
| hD (λ_D = β − η − ‖C′_DD + POLE′_DD‖) | no | Ω_K(T♯) needs a digamma bracket (bohr_mollerup_gamma_ratio is a possible start); the Kaiser–Bessel tails need a new shape; the tail-block norm needs the Zhu (13) bounds. |
| hC (ε_C) | partial | exp_enclosure covers e^{L²/8} (T4, every L). Still missing: a rational ratio-test tail-series shape for the K_1/K_2 factorial series, and ω_max (digamma again). |
| hchain (C1)–(C8) | no emitter | It is the explicit formula for ζ_K. That is a formalisation job; there is no ζ_K Weil-form vocabulary in Mathlib. |
| psd_form, interval_gram_inertia, weil_form_enclosure, bracket, transcendental_enclosure | — | They do not fit the positive heads (as in rk1 AMEND2): a ring identity in m variables; an emitter that refuses definite boxes; an abstract seam; exp only; the log face only. |

## 7. Predictions (PREREG §2) against outcomes

| prediction | outcome |
|---|---|
| L1.0, 1.45 and 1.494 heads KERNEL PASS | **HIT**, 14/14 |
| L2.0 KERNEL for all four fields if the Stage-0 gate held | **HIT**, 8/8 |
| Stage-0 gate (all L ≤ 2.0 Lean + nanoda ≤ 2.5 CPU-h; RSS ≤ 24 GB) | **PASS on the outcome**: about 1.4 CPU-h for those runs, max RSS 10.3 GB. **Disclosed:** the gate was not run as a separate step before Stage 2. The first L2 measurement (v1, 597 s) served as the gate, and the plan went ahead on it. |
| Expected failure point (i): K-3 L2 over the 45-min cap | **MISS (it passed)**: 944 s and 1189 s |
| Expected failure point (ii): nanoda missing a Nat operation | **MISS**: nanoda has shiftRight/land/lor/pow/mod |
| L2.25 and 2.4 not kernel-checked | **HIT** (budget); they stay hA |
| Every kernel floor ≥ (1 − 1e−4) Arb λ_A | **HIT**: 0.999949–0.999950 |
| Assembly published within 1e−4 of certificate.json | **HIT** (0.999939–1.0) |
| Controls must reject | **HIT** 10/10 |

## 8. What is NOT shown

- Any window not in the table. R_K ≥ 0 on every window is GRH for ζ_K.
- Kernel checks of:
  - the head boxes (Bessel quadrature);
  - λ_D and ε_C (beyond the e^{L²/8} factor);
  - the Schur bound;
  - Theorem RK itself.
  These are ARB or PROVED-on-paper and enter Lean only as named hypotheses.
- Kernel head floors at L ≥ 2.25.
- interval_gram_inertia's count for the EP5 refusal: still not checked (rk1 §8.4).

## 9. Cost

- **Lean (user time):** about 7 400 s, including:
  - three K-20 L2 even builds (v1 597, v2 1322, final 154);
  - profiling runs (≈ 700 s);
  - the forged controls.
- **lean4export:** about 940 s.
- **nanoda:** about 730 s, plus the planted controls.
- **Python:** about 2 min.
- **Lean proof development:** about 5 min.
- **Total:** about 2.7 CPU-h of the 4 CPU-h cap.
- **Disk:** the floor was never approached (minimum free 45 GB). Exports were deleted after nanoda (md5s kept in MANIFEST),
  and the clone lean_env was deleted at the end.

## 10. After bb's review (REVIEW_RK2_C 9fe25e97)

Pre-edit copies are in rk2/C/preedit/ (NAME_<md5>).
- **R-1 (required), done.** `run_export.sh` now aborts, writing FAIL to the log and the XDONE file, when the export rc is
  non-zero, when the export is under 1 MB, or when nanoda's rc is non-zero or it reports "Checked 0" (`check_export.sh`).
  - `test_export_guard.sh`: 9/9 PASS (logs/test_export_guard.log).
  - It includes nanoda run on a real empty export (rc 0, "Checked 0 declarations"), which the guard FAILs.
  - It includes an end-to-end run on a module that does not export, where nanoda is NOT RUN.
- **N-1.** The Asm_EP5_L145 docstring now says Theorem RK′. Only the docstring changed; Asm_EP5_L145 and Field_EP5 were
  rebuilt (rc 0, axioms the three) in a fresh clone, which was deleted afterwards. asm_emit.py now writes RK′ for EP5 cells.
- **N-2.** The pgc_emit.py docstring now matches v2: ρ = m(w + 2^(bE−1)), the per-entry bound, full-length columns, chunked
  numerals.
- **N-3.** T4: the Lean is generated by Telperion's Python emitter and has no Telperion Lean dependency (§4, README).
- **N-4.** README:
  - "per-field exports";
  - bb's review noted;
  - build order;
  - nanoda's 21 GB RSS on Refusals;
  - leanrun.sh points at the deleted clone;
  - the guard.
- **N-5.** The exit 143 is disclosed in §2.
- No other changes: no kernel object or certificate changed, and the exports were not regenerated.

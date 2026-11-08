# RK-2 track C PREREG: the kernel-checked package (track agent, 2026-11-06; written BEFORE any Lean build, export or Python
certificate run of this track)

conjecture1_proved = False. Nothing here is progress on RH or GRH. Track C is infrastructure (KT-RK2 §4 "Other outcomes": scored as
calibration, never as exclusion). Binding: RULES.md, PLAN.md v1.1 (KT-RK2 §4 IN FORCE), PREREG_LEAD.md 7d21197e.

## 0. What was read (all to EOF unless noted)

RULES.md; PLAN.md; PREREG_LEAD.md; rk1/MEMO.md (trust classes §5, table §0.2); rk1/REVIEW_RK1.md (bb PASS); rk1/PREREG_AMEND2.md;
rk1/lean/: RK1Floor.lean, K20_L1_even.lean (head/tail), Assembly_K20_L1.lean, all logs (kernel_L1/T3, axioms, nanoda, controls);
rk1/scripts/rk_lean_emit.py; rk1/out/R_*/{params,chol_par*,certificate}.json and prod*.log (sizes m, radii); the six named emitters'
docstrings and interfaces (psd_form, interval_gram_inertia, weil_form_enclosure, transcendental_enclosure, exp_enclosure, bracket).

**Cell count.** The lead file says 19 cells. On disk there are **18 positive certificates** (`certificate.positive = true`): the 17
ζ_K cells of MEMO §0.2 (L = 1.0 ×4, 1.45 ×1, 1.493945 ×1, 2.0 ×4, 2.25 ×4, 2.4 ×3) plus EP5 E2 at 1.45 (a demonstration PASS), and
2 refusals (EP5 E1 at 1.493945, DH at 1.75; already KERNEL in RK-1). This track covers all 18 positive cells + the 2 refusals; the
discrepancy (19 vs 17/18) is recorded, not resolved by guessing.

Head sizes m per parity (chol_par*.json): L = 1.0: 109–136; 1.45: 226; 1.493945: 215; 2.0: 583 (K-20), 607 (K-23), 798 (K-4),
983 (K-3); 2.25: 1597–2091; 2.4: 3242–4179. 36 positive heads in total.

## 1. Why RK-1's encoding cannot reach L ≥ 1.45, and the registered method

RK-1's `floor_of_rowsum` instance is evaluated by `decide +kernel` over `Finset.sum`/`List.getD`: O(m³) kernel steps with every
intermediate retained in the kernel cache (DH at m = 320 reached 29.8 GB RSS). Extrapolated: m = 226 ≈ 12 min and ~10 GB per head;
m = 583–983 ≈ 3–15 h per head. psd_form (a `ring` identity in m variables) and interval_gram_inertia (refuses definite boxes; n = 15
did not finish in 45 min) do not fit positive heads of this size. So the Gram block needs a NEW kernel shape:

**PGC (packed Gram certificate), new, Mathlib only, proved once in rk2/C/package.**
- Data per head: the box centre M (m rows, each ONE Nat literal packing the row in base X = 2^B with offset digits) and a rounded
  Cholesky factor L (m columns, each one Nat literal, column k packing rows j ≥ k). Entries are DEFINED as digits:
  Mz i j = digit_j(row_i) − 2^(B−1), Lz j k = digit_{j−k}(col_k) − 2^(B−1) (k ≤ j), else 0.
- Kernel computation per row i (O(m) big-number operations, no O(m) inner loop per entry): T_i = pack(M_i) − cS·X^i −
  Σ_{k≤i} Lz i k · pack(col_k) (an exact ℤ identity: T_i = Σ_j R_ij X^j with R = M − cS·I − LLᵀ), then the digits of T_i give
  Σ_j R_ij². Range checks |Lz| ≤ K, cS + mK² < X/4 and the digit sum < X²/16 make the digit decoding unique (lemma proved once).
- Soundness lemma (proved once): if Σ_ij 2R_ij² + 2m²w² ≤ ρ² (Frobenius, so no symmetry of M is needed) then for EVERY real G with
  |G_ij − Mz_ij/S| ≤ w/S and every x: ((cS − ρ)/S)·Σx² ≤ xᵀGx.
- Rows are checked in blocks (one declaration per block, to bound the kernel cache) and chained by a proved append lemma.
- The box hypothesis `hbox` stays the ARB seam, exactly as in RK-1. L = 1.0 heads are RE-EMITTED with PGC for one uniform package;
  RK-1's bb-reviewed L = 1.0 files are kept as the prior independent check.

Fallback if PGC's soundness proof or its Stage-0 cost gate fails: RK-1's `floor_of_rowsum` for the m ≤ 226 heads only (≤ 12 min
each, one at a time, RSS watched), and every m ≥ 583 head stays ARB.

## 2. Predictions per cell (made now; each is failable)

| cells | heads | prediction (Gram block) | named hypotheses that stay |
|---|---|---|---|
| L = 1.0, K-4/K-3/K-20/K-23 | 8 | **KERNEL PASS (PGC)**; assembly floor within 1e−4 relative of certificate.json `full_class_lower_bound` | hbox ×2, hD, hC, hchain |
| L = 1.45: K-20 twin; EP5 (E2) | 4 | **KERNEL PASS** | same |
| L = 1.493945: K-20 twin (E1) | 2 | **KERNEL PASS** | same |
| L = 2.0, K-20 (583), K-23 (607), K-4 (798), K-3 (983) | 8 | **KERNEL PASS** for all four, IF Stage 0's gate holds; run in increasing m | same |
| L = 2.25, all four fields | 8 | **NOT kernel-checked in this round** (data 0.3–0.8 GB decimal per head; budget) | hA (Arb λ_A) + the above |
| L = 2.4, K-4/K-20/K-23 | 6 | **NOT kernel-checked** (m up to 4179; ~1.3 GB binary per head) | hA + the above |
| refusals EP5 E1, DH | — | RK-1 KERNEL files carried verbatim (md5-matched), rebuilt in the package clone if budget allows | hbox |

- Every kernel floor will be ≥ (1 − 1e−4) × Arb λ_A of its parity (s chosen per head from the certificate's own λ_A). A kernel floor
  ABOVE Arb λ_A (beyond its ball) would be a soundness alarm: STOP and report.
- Every assembly (all 18 cells) is a KERNEL theorem "published ≤ Qinf" from its named hypotheses; Lean asserts no unproved number.
- Expected failure points, stated in advance: (i) the K-3 L = 2.0 head (m = 983, 2^−114 floor, B ≈ 300 bits) may exceed the per-head
  cap below; (ii) nanoda may lack a GMP shortcut for one of the Nat operations used (shiftRight/mod/pow): then that head is Lean-kernel
  only and labelled so, NOT KERNEL.

**Named hypotheses: discharge forecast (to be confirmed by reading code in the memo).** No hypothesis of the chain can be fully
discharged by an existing emitter. exp_enclosure covers the factor e^{L²/8} in ε_C at every L here (L²/8 ≤ 0.72 < 1) but ε_C also
needs the Zhu (13) factorial/power tail series and ω_max (digamma); λ_D needs Ω_K at T♯ (digamma), the Kaiser–Bessel tails and the
tail-block norm; hbox needs Bessel quadrature with Trefethen remainders; hchain is the explicit formula for ζ_K (formalisation, not an
emitter). New shapes needed: a ratio-test tail series (rational), a digamma bracket (Bohr–Mollerup start), a KB-tail/quadrature
enclosure.

## 3. Controls (per object: K-3, K-4, K-20, K-23 and EP5)

- **Planted digit (must reject at the type checker).** In each object's exported PGC instance, a decimal substring of a literal that
  occurs ONCE in the export is changed so that the planted value is ABSENT from the export; nanoda must fail at `def_eq`, not with the
  parser's "duplicate Expr". The same plant in the .lean source must fail `decide`.
- **Forged certificate (must reject).** The same instance with cS raised so that the claimed floor exceeds the Arb λ_A must fail
  `decide`.
- **Sizes/axioms.** Each export > 1 MB and contains the instance names; nanoda "Checked N declarations", N > 0; `#print axioms` ⊆
  {propext, Classical.choice, Quot.sound}; grep finds no sorry / native_decide / admit / skipKernelTC.
- A control that passes when it must fail FAILS the package (stop, report).

## 4. Stages, budget and stop rules

- Stage 0 (cost gate, decides nothing about any cell): PGC soundness file + one synthetic and one real L = 1.0 head; measure kernel
  s/entry and RSS. Gate: extrapolated Lean + nanoda time for all L ≤ 2.0 heads ≤ 2.5 CPU-h and RSS ≤ 24 GB per declaration.
- Stage 1: L = 1.0, 1.45, 1.493945 (14 heads). Stage 2: L = 2.0 in increasing m. Stage 3 (only if ≥ 1.5× its estimate remains):
  K-20 L = 2.25. Then assemblies, controls, export + nanoda, MANIFEST.
- Budget: 4 CPU-h total (Python certificate generation + Lean + export + nanoda). Per-head cap: 45 min Lean kernel; over it, stop that
  head and label it ARB.
- Disk: free ≈ 47 GB, floor 40 GB. ONE APFS clone (`cp -cR` of next1104/cal/lean_build) at rk2/C/lean_env; plain `lean -o` with an
  explicit LEAN_PATH, no lake command at all; every lean / lean4export / nanoda run via `ARDA_LEAN_SLOTS=1 leanlock`.
  Before each build: estimate (source + olean + export ≈ 3× source); stop and report if it would cross 40 GB. Exports are deleted
  after their nanoda run (md5 kept); the clone is deleted at the end.
- No subagents, no git, nothing written outside rk2/C/. Telperion worktree read-only.

## 5. Output

rk2/C/package/: Lean sources (PGC soundness, instances, assemblies, controls), MANIFEST.md (md5 of every file), a per-cell trust table
(KERNEL / ARB / NAMED-HYP / PROVED; TPSD not used unless an emitter is), README draft (release candidate; publication = user's word),
and the emitter-discharge list. MEMO.md in rk2/C/ with every number and log reference.

# RK-1 PREREG_AMEND2: the Telperion phase (track agent, 2026-11-06; written before any Lean/Telperion run)

conjecture1_proved = False. PREREG_LEAD (31ff233c), PREREG (c475c357) and AMEND1 (03376363) stay binding. This file registers the
Telperion phase that the user asked for ("make sure RK-1 is capitalizing on Telperion fully"). Trust-class precedent:
dq1/X1/memo.md :7–19 (KERNEL / ARB / FLINT / TPSD labels) and :98 (a mixed-class chain is labelled step by step).

## 0. What was read, and what fits

I read seven Telperion emitters in src/telperion/ (read only; that worktree is not modified):
interval_gram_inertia, psd_form, window_form_floor, weil_form_enclosure, transcendental_enclosure, exp_enclosure and bracket.
- **psd_form** proves 0 ≤ xᵀMx for ONE explicit matrix, via a `ring` identity in n variables. The certified heads have
  n = m = 109–136 modes per parity at L = 1.0 and 583–983 at L = 2.0. A ring identity of that size is not feasible, so it is not used.
- **interval_gram_inertia** REFUSES definite boxes (p = 0 or q = 0) by design. It does not fit the positive heads.
  - It does fit the REFUSALS: a principal sub-block with a negative eigenvalue has an indefinite box.
  - The record kernel-checks it up to n = 8 (next1104/cal §5).
- **window_form_floor** is Zhu's ζ shape. It re-derives A_L from Λ(n) and β* from ζ's digamma envelope, so it would (rightly)
  refuse ζ_K data. Its DISCIPLINE is adopted here instead: a finite rational inequality is proved by the kernel, and the analytic
  content is carried as NAMED, UNDISCHARGED hypotheses.
- **weil_form_enclosure** has the same named-hypothesis seam (`henc`). There is no ζ_K Weil-form vocabulary in Mathlib or in
  the registry, so the seam here is an abstract Prop.
- **exp_enclosure / bracket / transcendental_enclosure** fit one scalar in the chain: e^{L²/8} in the pole part K₂ of the Zhu tail
  bound (C8). Ω_K (digamma), the KB tail and the Bessel / i_n values have no shape, so they stay ARB.

## 1. Environment (no lake at all)

- **Clone.** An APFS clone (`cp -cR`) of the already built next1104/cal/lean_build goes to rk1/lean_env.
  - That project is itself a clone of rec1/kr_build plus the RHLinalg island: Lean v4.34.1, Mathlib d13f23b, own .lake.
  - The kr_build clone made at 10:0x is deleted unused.
- **Compiling.** Lean files are compiled with plain `lean -o` under `ARDA_LEAN_SLOTS=1 leanlock`, with an
  explicit LEAN_PATH built from the clone's own build dirs. No `lake` command is run.
- **Second kernel.**
  - Export: lean4export from [local Comparator] (toolchain v4.34.1).
  - Checker: nanoda 37cb87b7 (`[nanoda 37cb87b7 binary]`), with the three permitted axioms,
    `unpermitted_axiom_hard_error: true` and the nat/string extensions (the nanoda_direct config).
- **Disk.** Free is now 51 GB, so the floor leaves 11 GB. The clone is near 0 until written; oleans and exports are < 2 GB.
  The clone is deleted at the end.

## 2. Units of work (each labelled with its trust class)

- **T1 (KERNEL, given an ARB box): head floors at L = 1.0.** This covers 4 fields × 2 parities = 8 heads.
  - Box. From each Arb head A (rk_fz head_par{p}.pkl), take an outward-rounded integer box at scale S = 2^{2s}:
    |A_ij − M_ij/S| ≤ w/S, with M symmetric.
  - Factor. L is the midpoint Cholesky factor of M/S − cI, rounded to integers at scale 2^s.
  - Generic lemma (new, Mathlib only, proved once): `floor_of_rowsum`. If the integer row sums satisfy
    Σ_j |M_ij − cδ_ij − (LLᵀ)_ij| + m·w ≤ ρ for all i, then for every real G in the box and every x,
    ((c − ρ)/S)·Σx² ≤ xᵀGx.
  - Instance obligations: the row-sum check and the symmetry of M, by `decide +kernel` on ℤ.
  - This is a NEW shape: a quantitative floor on an interval box, via a Cholesky residual and Gershgorin row sums. It is written
    in rk1/lean, not in the Telperion worktree.
  - Optional. One L = 2.0 head (K-20 even, m = 583) is attempted ONLY if the largest L = 1.0 instance (m = 136) checks in
    ≤ 60 s kernel time, so that (583/136)³ × 60 s ≤ 45 min.
- **T2 (KERNEL, given an ARB box): the refusals.** These are EP5 at 1.493945 (both parities) and DH at 1.75 (both parities).
  - Generic lemma `neg_of_box`. A rational vector v with vᵀMv + w(Σ|v_i|)² < 0 gives vᵀGv < 0 for every G in the box
    (by `decide +kernel`). This is the kernel version of y1_refuse's certified negative Rayleigh quotient.
  - Telperion's `interval_gram_inertia`, UNMODIFIED, is imported read-only from research-main/src. It is run on the smallest leading
    principal sub-block k ≤ 8 whose box is indefinite, if one exists, and kernel-checked against RHInertia + RHLinalg in the clone.
  - Paper step (Cauchy interlacing, PROVED): a negative eigenvalue of a principal sub-block gives one of the whole head. If no
    k ≤ 8 sub-block is indefinite, that is recorded and only `neg_of_box` stands.
- **T3 (KERNEL arithmetic + NAMED HYPOTHESES): assembly.**
  - For each L = 1.0 field: the two kernel floors of T1, plus `hD : λ_D ≥ d` (ARB), `hC : ε_C ≤ e` (ARB) and
    `hchain` (Theorem RK (C1)–(C8): PROVED on paper, carried as an abstract Prop). From these the kernel proves the published
    floor ≤ Q/‖g‖², by `norm_num` on rationals.
  - The other certified (field, L) pairs get the same assembly with λ_A also a named ARB hypothesis.
  - Lean never asserts an unproved number.
- **T4 (KERNEL, exp_enclosure UNMODIFIED): the bracket for e^{1/8}** (L = 1.0, the K₂ factor e^{L²/8}). This is the one
  chain scalar with an existing shape. ε_C as a whole stays ARB; T4 shows the shape, it does not change a trust class.

## 3. Controls (all must behave as stated, or the phase FAILS)

- **C1, planted digit.** In the K-20 L = 1.0 even instance, take a literal that occurs ONCE in that certificate's own data
  (ρ, the row-sum bound), and plant a value that is absent from the export and makes the check false.
  - nanoda must fail at the type checker (`def_eq` assertion), not with the parser's "duplicate Expr".
  - The same plant in the .lean source must fail `decide`.
- **C2, sizes and axioms.**
  - The export must be > 1 MB and contain the instance names.
  - nanoda must report "Checked N declarations", N > 0.
  - `#print axioms` must EQUAL {propext, Classical.choice, Quot.sound}.
  - The sources must contain no sorry and no native_decide (grep).
- **C3, a forged floor.** The same instance, with c raised so that c − ρ > the true λ_min (above the Arb λ_A), must fail `decide`.

## 4. Budget and stop

- Cap: 4 CPU-h for this phase, counting Lean, export, nanoda and the Python certificate generation.
  If T1 at m = 136 exceeds 20 min kernel time, the remaining L = 1.0 instances are run only for the smallest m of each parity,
  and the cost is reported.
- Every Lean, lean4export and nanoda run goes through `ARDA_LEAN_SLOTS=1 leanlock.sh`.
- Processes are killed and the clone deleted before reporting.

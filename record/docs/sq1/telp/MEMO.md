# SQ-1 track telp: the baseline negative, kernel-checked; and the scope of a positive window-Gram certificate

Round SQ-1 (2026-11-05), track telp. AI work, same session; reviewed by bb, REVIEW_SQ1_TELP 6a194b94 (status updated by the lead). RULES.md 22f84669 and PLAN.md 1dad7f4f
followed: everything written is under sq1/telp/ (plus the APFS clone kr_sq1 of rec1/kr_build, which
was not modified); Lean only through `ARDA_LEAN_SLOTS=1 leanlock.sh`; research-main not modified; no git anywhere; no
subagents. PREREG.md md5 759a5e83, written before any computation, unchanged (section 6 scores it).
conjecture1_proved = False. **Nothing here is progress on RH**: section 2 kernel-checks that a particular finite form is
NOT positive (a negative), and section 5 costs what a positive would take.

Labels: PROVED, CITED-RECORD (file:line), COMPUTED (floats), CERTIFIED (python-flint Arb balls, both endpoints),
KERNEL-CHECKED (Lean v4.34.1 kernel + nanoda 37cb87b7, standard axioms only), MEASURED (a recorded run), ESTIMATE.

## 0. One screen

1. **The negative is KERNEL-CHECKED.** The Habiro Gram of twoleg/W2 witt_surface.md §4.2 (row 1: labels {1..12},
   s = 1/25, world ζ; the record's cleanest failing window, inertia (11,0,1), λ_min = −0.2243 COMPUTED) was re-built as
   Arb balls (every entry, radius ≤ 4.6e-24; CERTIFIED), agrees with the record's float matrix to 2.1e-16 (max entry),
   and the Weil rule through the same code gives λ_min = +2.276e-4 (record +2.276e-4). The integer witness
   v = (−8303, −10000, −6436, −5717, −2966, −1685, 1353, 6590, 9025, 9793, 7276, 6793) has
   **vᵀ M v ∈ [−10940108.0588340232989748, −10940108.0588340232989672]** (CERTIFIED < 0), Rayleigh quotient
   vᵀMv / vᵀGv = −0.224272 = λ_min. Telperion's `rayleigh_gram` emitter (research-main, unmodified) emitted the
   certificate `cᵀJc − 7·cᵀc > 0` with J = −round(10¹²·M), and a 60-line bridge lemma of my own turns it into the
   kernel-checked theorem `SQ1Telp.habiro_w12_box_negative`: **every real 12 × 12 matrix within ρ = 5.01e-13 of
   round(10¹²·M)/10¹² entrywise has vᵀ A v < 0.** Axioms [propext, Classical.choice, Quot.sound] for all six
   declarations; lean4export 62 265 554 bytes / 1 174 755 lines (non-empty, size checked); nanoda exit 0; must-reject
   (the literal 22 941 627 140 = |Mint[0][1]|, occurring ONCE in the export, changed to the ABSENT 22 941 627 141):
   **nanoda exit 101, `assertion failed: self.def_eq(u, v)` at src/tc.rs:981** (type checker, not the parser); a
   second must-reject in Lean source (Mint[0][0] + 2·10¹¹) is kernel-proved FALSE, and the emitter refuses it.
   The trust seam (as in y1kc §3) has two parts: (i) the Arb enclosure (CERTIFIED) of (ii) the record's W2 §4.2 formula
   as coded in w2_2_harness_witt.py (section 2.1; t2 match 2.1e-16). The kernel result vᵀAv < 0 on the box already
   gives not-PSD; λ_min (COMPUTED) is only how v was found.
2. **What it establishes.** On this window the cyclotomic (Habiro) prime side grafted onto Weil's archimedean term and
   poles is NOT a positive form: one explicit integer vector refutes positivity, with a margin (0.22 of the L² norm)
   that is 10¹¹ times every enclosure radius. Any later "repair" (track habiro) is measured against this: its window
   Gram G′ on the same labels must have vᵀ G′ v ≥ 0 for THIS v before anything else (out/t3_instance.json holds v).
3. **Scope of a positive (section 5).** Two different objects hide under "positive window Gram": (A) PSD of the Gram on a
   FINITE label family (what W2's tables show for Weil) — a dual of this track's shape, seconds of kernel time at any K
   the harness used, one emitter (`chol_residual_floor`, y1kc's prototype) a day away; it says nothing beyond that
   subspace. (B) A FULL window floor (every test function supported in [−L, L]) — Y1's design, whose kernel costs y1kc
   measured: at L = 0.5, 0.02 CPU-h (head PSD, MEASURED) + 2–20 CPU-h (Gram assembly, ESTIMATE); at L = 1.0, 0.5–3 +
   1e2–1e3 CPU-h; and before any of it, months of new Lean (Bessel tables, quadrature remainders, kernel tails). For a
   square construction the prime side is a one-line change (the multiplicities r(m,k)), the archimedean term is the
   construction's own and is, in every design on record, a named hypothesis (the Arb seam), and the KT-SQ1 item-4
   requirement (entries DEFINED from Euler-product data) is met on the prime side by `enclosure_tree` atoms (exp, log)
   once that emitter is extended to exp at large negative arguments.
4. **Cost used.** Arb 15 s; Lean (user CPU, this clone) ≈ 2 min across all runs, dominated by the Mathlib import
   (3.3 s user per file; the 144-term certificate adds 0.2 s, the 576-term one 0.95 s, the bridge 0.8 s); nanoda 1.9 s; peak RSS 6.0 GB; the clone shares
   blocks (new oleans 2.8 MB). Well under the 6 CPU-h budget.

## 1. Inputs read (RECORD, md5 checked this session)

| file | md5 | read |
|---|---|---|
| sq1/RULES.md, sq1/PLAN.md | 22f84669, 1dad7f4f | all |
| twoleg/W2/witt_surface.md | 53157e30 | §4 (4.1–4.5) in full; headings of the rest |
| twoleg/W2/scripts/w2_2_harness_witt.py | — | all 300 lines (the Gram definition, section 2.1 below) |
| twoleg/C/harness.py | — | lines 1–160 (worlds, zeta_world coefficients, LOGPI, EULER, b = 1/4, logq = 0) |
| twoleg/W2/out/w2_2_harness_witt.txt | — | the N1-12 block (inertia, λ_min per rule) |
| next1104/y1kc/MEMO.md | e92234f1 | all 273 lines (§2 mapping table, §3 kernel recipe, §4 rates, §5 cost table, §6 levers) |
| next1104/y1kc/out/run_final.sh, kr_check/nanoda3.json | — | the lean4export / nanoda recipe of record |
| next1104/modp/ADDENDUM_planted_digit.md; memory reference_planted_digit_must_reject | — | the planted-digit rule |
| research-main emit_psd_form.py, emit_interval_gram_inertia.py, emit_window_form_floor.py, emit_enclosure_tree.py, emit_rayleigh_gram.py (full source), workflow.py, lean.py, examples/curvature_boundary/generate.py | — | docstrings, refusal lists, the emit API |
| rec1/kernel_route/README.md; rec1/kr_build/lakefile.lean, lean-toolchain (v4.34.1) | — | the kernel-route recipe |

## 2. The object and its Arb enclosure (CERTIFIED)

### 2.1 Definition (CITED-RECORD: w2_2_harness_witt.py:81–170, harness.py:106–108)

Labels n ∈ {1, …, 12}, s = 1/25, c_i = log n_i, D_ij = c_i − c_j, F_ij(x) = s√π exp(−(x − D_ij)²/(4s²)):

- G_ij = F_ij(0)  (the L² Gram of the smeared labels; positive definite);
- poles_ij = 2π s² e^{s²/4} (√(n_j/n_i) + √(n_i/n_j))  (= ell(i/2)ell(−i/2)ᵀ + transpose, harness lines 101–104);
- arch_ij = (−log π − γ) F_ij(0) + ∫₀^∞ [2F_ij(0) − e^{3t/2}(F_ij(t) + F_ij(−t))] / (e^{2t} − 1) dt  (b = 1/4, q = 1);
- prime_ij = Σ_{k = pᵃ} k^{−1/2} log p [ r(n_j) F_ij(log k) + r(n_i) F_ij(−log k) ],  r(m) = φ(m)/m (Habiro), 1 (Weil);
- **M = poles + arch − prime** (real symmetric: prime_ji = prime_ij because F_ji(x) = F_ij(−x)).

The record computes arch by composite Gauss–Legendre on [0, T], T = max|D| + 14s + 1, with the exact tail
−F(0) log(1 − e^{−2T}), and cuts the prime sum at log k ≤ max|D| + 12 s (COMPUTED).

### 2.2 The enclosure (scripts/t1_arb_habiro_gram.py 0ac3b731; venv314, flint 0.9.0, 256 bits; 1.5 s per rule)

Every entry is a ball with both endpoints rigorous:
- the integral on [δ, T], δ = 2⁻⁴⁰, T = 65/16 (≥ the record's 4.045; exact dyadic panel edges of width 1/64, Arb's
  rigorous `acb.integral` per panel: the small panels keep the Gaussian bounded off the real axis);
- on [0, δ] the removable singularity is handled at second order: with N(t) = 2F(0) − e^{3t/2}(F(t) + F(−t)),
  N(t) = t N′(0) + (t²/2) N″(ξ) and e^{2t} − 1 = 2t + 2t² e^{2η}, so the integrand is
  (N′(0) + (t/2) N″(ξ)) / (2 + 2t e^{2η}), evaluated on the ball [0, δ] (N′(0) = −3F(0); N′ and N″ formulas checked
  by sympy in the script), and the piece is δ times that enclosure;
- beyond T: the 2F(0) part exactly (−F(0) log(1 − e^{−2T})); the Gaussian part bounded by
  4 s√π e^{−a²/4s²} e^{−T/2}/(1/2), a = T − |D| ≥ 1.58 (from (t − |D|)² ≥ a² + 2a(t − T) and
  e^{3t/2}/(e^{2t} − 1) ≤ 2e^{−t/2} for t ≥ 1);
- the prime sum over all prime powers k ≤ K₀ = 60, with the tail Σ_{k>K₀} bounded via
  (log k − |D|)² ≥ u₀ (log k − |D|), u₀ = log K₀ − |D| > 0, r ≤ 1, log p ≤ log k, and the integral test
  (α = 1/2 + u₀/(4s²) ≈ 190; the bound is below 10⁻²⁰⁰).

A python-flint trap found on the way: `arb ** 2` returns nan on a ball that straddles 0 (D_22 = log 2 − log 2 is a
ball of radius 2e-78, not exact 0); every square is written as a product.

**Results (out/t1_gram_Habiro.json 7c5be394, t1_gram_Weil.json 6a55d786).** Max radius of M: 4.593e-24; of G:
4.4e-77. Generalised eigenvalues of the midpoints (COMPUTED, scipy): Habiro min −2.242718e-1, max 2.096714,
inertia (11, 0, 1); Weil min +2.276291e-4, max 2.352094, inertia (12, 0, 0). Against the record's own code re-run on
this window (scripts/t2_float_compare.py; out/t2_compare.log): max |M_arb − M_float| = 2.1e-16, max |G_arb − G_float| =
1.1e-16 (max |M| = 4.6e-2), i.e. the record's quadrature and cut were accurate to double precision; the record's
λ_min −2.243e-1 and inertia are reproduced exactly.

## 3. The witness and the rational box (scripts/t3_witness_emit.py 03154f5c; out/t3_instance.json 0f29d947)

- v = round(10⁴ · e/‖e‖_∞), e the generalised eigenvector of (M, G) at the negative eigenvalue (COMPUTED):
  v = (−8303, −10000, −6436, −5717, −2966, −1685, 1353, 6590, 9025, 9793, 7276, 6793).
- vᵀ M v = [−10940108.05883402329897476, −10940108.05883402329896721] (CERTIFIED: the ball of Σ v_i v_j M_ij with the
  entry balls, radius 3.3e-14); vᵀ G v = 48780587.1181408404188 (radius 2e-13); quotient −0.224272 (= λ_min to 6 digits:
  the rounding of e cost nothing visible).
- Box: S = 10¹², Mint = round(S · mid) (exact integers from the decimal strings; symmetric), ρ_exact = max radius +
  1/(2S) = 5.0000000000459e-13, rounded UP to ρ = 501/10¹⁵. Checked exactly on the decimal endpoints: every entry's
  Arb interval [lo, hi] lies inside [Mint/S − ρ, Mint/S + ρ] (ball domain). θ = ⌈S·ρ·12⌉ = 7 (6.012 ≤ 7).
- The emitter's arithmetic: cᵀJc = 10 940 108 058 961 802 478, cᵀc = 576 379 583, gap = cᵀJc − 7cᵀc =
  10 940 108 054 927 145 397 > 0; gap / (−S·vᵀMv) = 1.000000 (the box costs 4e-10 of the margin).

## 4. The kernel check (KERNEL-CHECKED; clone kr_sq1, Lean v4.34.1 / Mathlib d13f23b; out/kr_check/run.log)

**Emitter choice.** `rayleigh_gram` (dimension ≤ 25; J, I symmetric rationals, c, θ > 0; the kernel re-does both
contractions as spelled-out literal sums by `norm_num`; refuses a false inequality) with J = −Mint, I = identity, c = v,
θ = 7. Rejected alternatives: `psd_form` (PSD of one matrix: the wrong sign, and no interval); `interval_gram_inertia`
(would certify the full signature (11, 1) of every matrix in the box, which is the record's statement, but it imports
the ported `RHLinalg` block of a v4.32.0 island that kr_build does not contain, and it refuses p = 0 or q = 0 anyway);
`window_form_floor` (Zhu's L-window floor: positive-only, and its β* hypothesis is Zhu's); `enclosure_tree` (atoms
only: it could later certify the prime-side entries, section 5.3). The emitted file is the standard
`certify → validate → emit` output (out/lean/SQ1TelpRG.lean af5fbe0f, telperion 0.1.6, input-hash 148f5f650b8716ca;
copied byte for byte to kr_sq1/SQ1Telp/RG.lean).

**Bridge (kr_sq1/SQ1Telp/Bridge.lean 0cd0a928, 90 lines, Mathlib only, no sorry).**
`SQ1Telp.neg_form_of_box`: for M : Fin n → Fin n → ℚ, c, S > 0, θ, ρ ≥ 0 with S·ρ·n ≤ θ and
(Σ_ij (−M_ij) c_i c_j) − θ Σ c_i² > 0, every A : Fin n → Fin n → ℝ with |A_ij − M_ij/S| ≤ ρ has Σ c_i c_j A_ij < 0.
Proof: A = M/S + E; |cᵀEc| ≤ ρ(Σ|c_i|)² ≤ ρ n Σc_i² (`sq_sum_le_card_mul_sum_sq`, Mathlib Chebyshev.lean:144);
cᵀ(M/S)c = −X/S with X > θΣc² ≥ SρnΣc²; `linarith`. Compiled on the second attempt (the first had a redundant
`ring` after `field_simp`).

**Instance (kr_sq1/SQ1Telp/Instance.lean 52f58abf).** `Mint` and `v` as `!![…]` / `![…]` literals; `hker` derives the
Fin-12-sum form from the EMITTED theorem (`simp only [Fin.sum_univ_succ, …]; linarith [h.1]` — so the Telperion
certificate is load-bearing, not decorative); `habiro_w12_box_negative (A) (hA : ∀ i j, |A i j − Mint i j / 10¹²| ≤
501/10¹⁵) : Σ_ij v_i v_j A_ij < 0 := neg_form_of_box …`.

**Controls (kr_sq1/SQ1Telp/Control.lean d92869f9; scripts/t4_lean_files.py 09a143b3).** Mint[0][0] + 2·10¹¹ (M₀₀ + 0.2,
which makes vᵀMv positive): the emitter refuses (`rayleigh_gram REFUSED: cᵀJc − θ·cᵀIc = −2847853745072854603 ≤ 0`),
and `SQ1TelpControl.tampered_is_false : ¬(tampered statement) := by norm_num` is kernel-proved (imported by nothing).

**Run of record (scripts/run_kernel.sh 0aa51aab; one leanlock slot; 11:37–11:39 EST).**
- `lake build SQ1Telp.Instance SQ1Telp.Control`: rc 0, "Build completed successfully (8927 jobs)" (build.log 0a73d485;
  first build: Bridge 33 s, RG 33 s, Control 33 s, Instance 5.2 s wall, in parallel).
- `#print axioms` (axioms.out 47e6922e): all six — `SQ1TelpRG.habiro_w12_s004_negative_witness`, `SQ1Telp.sq_sum_abs_le`,
  `SQ1Telp.neg_form_of_box`, `SQ1Telp.hker`, `SQ1Telp.habiro_w12_box_negative`, `SQ1TelpControl.tampered_is_false` —
  depend on exactly [propext, Classical.choice, Quot.sound]; no `native` anywhere.
- lean4export 3.1.0 (the comparator binary) of those six: rc 0, **62 265 554 bytes, 1 174 755 lines, 820 Nat literals**
  (export.ndjson 373f7fce); the six names present.
- nanoda 37cb87b7 (nat + string extensions, permitted = the three axioms, hard error): **rc 0**, 1.9 s user, 171 MB
  (nanoda.out 5d2b3615; this build prints nothing on success — the size check and the must-reject are what make the
  pass non-vacuous).
- Must-reject: the natVal line of 22 941 627 140 (= |Mint[0][1]|, the certificate's own data) occurs ONCE in the export
  and 22 941 627 141 occurs ZERO times (both grep-counted in run.log); changed (one line, line 340 059):
  **rc 101, `thread 'main' panicked at src/tc.rs:981:71: assertion failed: self.def_eq(u, v)`** (nanoda_tampered.out
  a14b916f) — the type checker, not src/parser.rs.

**Label.** `habiro_w12_box_negative` is KERNEL-CHECKED (Lean kernel + nanoda). The statement about the actual Habiro
Gram ("M is not PSD, witnessed by v") is KERNEL-CHECKED + CERTIFIED: the kernel quantifies over the box, the Arb
balls (section 2.2) put M in the box. The seam has two parts: (i) the Arb enclosure (CERTIFIED) of (ii) the record's
W2 §4.2 formula as coded (section 2.1, matched to the record's own code to 2.1e-16 by t2). vᵀAv < 0 on the box is
the whole claim; λ_min = −0.2243 is COMPUTED and served only to find v. That seam is the same `hA` seam as y1kc §3
and the `emit_window_form_floor` discipline. Nothing about zeros; no RH content.

## 5. Scope: what a POSITIVE window-Gram certificate for a square construction would need

### 5.1 Two objects, not one

- **(A) Finite-subspace PSD.** "The Gram of the construction's pairing on the K smeared label classes is PSD (λ_min ≥
  floor > 0)". This is what W2 §4.2 reports for Weil (λ_min 2.3e-4 at K = 12, 3.1e-5 at K = 24) and what a repaired
  Habiro Gram would first have to show. It is a statement about a K-dimensional subspace of test functions whose
  autocorrelation support reaches ≈ log K (2.5 at K = 12, 3.2 at K = 24), i.e. far beyond any full-window record
  (Y1's L = 1.495), precisely because it is a subspace: it proves nothing about the window.
- **(B) Full window floor.** "Q(f) ≥ λ ‖f‖² for every f supported in [−L, L]" — Zhu's / Y1's object, the one whose
  positivity is RH-shaped on a window. Its kernel cost is y1kc's table.

### 5.2 Shape (A): emitter, sizes, cost (MEASURED here; ESTIMATE beyond K = 24)

| piece | shape | status |
|---|---|---|
| entries as balls | the section-2.2 code with the construction's r(m,k) and archimedean term | poles and prime side: closed-form Arb, trivial; archimedean: one 1-D integral per pair if the construction's term is an integral of elementary functions (as Weil's), to be rebuilt otherwise |
| PSD floor of the box | `chol_residual_floor` = y1kc's `Y1KC.Residual` (`certOK`, `floor_of_certOK`: for all A within ρ of M/S, xᵀAx ≥ (c − n(W/S² + ρ))‖x‖²) — the exact dual of this track's bridge; prototype + y1kc_emit.py exist, not yet a Telperion kind (y1kc §6 L10) | one day of emitter work |
| negative direction (the sign test) | `rayleigh_gram` + `SQ1Telp.neg_form_of_box` (this track) | built; reusable for any K ≤ 25 (the emitter's cap; `chol_residual_floor` has none) |

MEASURED sizes and times: K = 12: 78 distinct entries, 11-digit integers, 144 literal terms, Arb 1.5 s, Lean
elaboration 0.2 s user above the 3.3 s import (RG.lean alone: 40 s wall, 3.49 s user, 32.6 s sys — the sys time is the
olean mmap of the 24 GB clone; import-only probe 3.31 s user; out/timing/timing.log); K = 24 (W2 row 3, s = 1/40, record λ_min −0.33, inertia (22,0,2)): 300 entries, 576
terms, Arb 5.1 s, λ_min −0.334091 reproduced, witness certified (vᵀMv = −15822894.6934 ± 5e-14; out/t5_instance.json
7eb14366, lean24/SQ1TelpRG24.lean 8737ffbb), Lean elaboration 0.95 s user above the import (4.26 s total; MEASURED).
**The K = 24 probe is Lean-elaborated only (no nanoda, no export, no must-reject, no bridge instance): a timing probe,
not a kernel-checked result.** y1kc's residual checker: m = 116 at 14
digits, 39 s kernel (1.3e4 multiply-adds/s). So shape (A) at any K the W2 harness used (≤ 200, §4.5) is seconds to
minutes of kernel time, at 12–20 digits (the subspace margins are 1e-4…1e-5 of the norm, so 12 digits leave 7 to
spare). It is cheap because the subspace is small, not because the problem is.

### 5.3 Shape (B): what Y1's design costs for a square construction (ESTIMATE from y1kc §5, MEASURED where it says)

y1kc's table transfers row by row; the only changes for a square construction are the archimedean term and the prime
multiplicities, which do not change the operation counts at a given (m, digits):

| window | head m per parity | digits | head PSD check | Gram assembly (nodes × m²) | new Lean before any of it |
|---|---|---|---|---|---|
| L = 0.5 | 116 | 14 | **0.02 CPU-h MEASURED** (78 s + nanoda 81 s) | 6.5e7 multiply-adds at 50 digits: 2–20 CPU-h | Bessel tables, Gauss–Legendre with Bernstein-ellipse remainder, kernel tails, rectangle bounds, Schur bound: months (y1kc §2 rows 5–10, 12, 14) |
| L = 1.0 | 375 | 35 | 0.5–3 CPU-h | 9251 × 2 × 375² = 2.6e9: 1e2–1e3 CPU-h | same |

Beyond the table, a square construction adds:
- its own archimedean term in place of Re ψ(¼ + it/2) − log π: Y1's envelope lemmas (island `ZhuEnvelope`, `psiR_mono`)
  are specific to digamma; a Green's-function term on a surface needs its own enclosure (new Arb code, and in Lean a new
  module); until then it is a named hypothesis exactly as `hA` is here;
- the prime multiplicities r(m,k): a one-line change in the assembly, and — this is where KT-SQ1 item 4 bites — the
  kernel can SEE that the finite part is defined from Euler-product data only if the entries are assembled in-kernel
  from Λ(k), r(m,k) and the smearing: for Gaussian smearing the prime-side entry is a finite sum of
  k^{−1/2} log p · r · s√π exp(−(log k − D)²/4s²), i.e. `enclosure_tree` atoms (log of rationals by Taylor/factorisation,
  exp by `Real.exp_bound`) — except that `node_exp` refuses |x| > 1 and `node_pow` caps the exponent at 8, so exp(−39)
  (the (1,2) entry at k = 2) needs an extension (exp(x) = exp(x/2ʲ)^(2ʲ) by repeated squaring, or a Taylor box at the
  reduced argument); ≈ 3 600 atoms for K = 12. Sizes: K² × #{k ≤ K₀} atoms, each a few hundred bytes of Lean; kernel
  cost of `norm_num`/`linarith` closes per atom ≈ 0.1–1 s (ESTIMATE from the enclosure_tree audits): ≈ 1 CPU-h at
  K = 12. The archimedean integral has no kernel primitive in either shape (y1kc rows 6, 9): it stays a hypothesis.
- the Landau–Widom collapse of the margin (Y1 §; y1kc §6 L5): if the construction's Gram converges to R on windows (the
  tower track's limit theorem), its full-window floor collapses at R's rate and the digit counts above are the floor of
  the cost, not a ceiling; a construction whose archimedean term differs from Weil's has its own λ*(L), unknown until
  computed — the first thing to compute for any candidate is λ_min of shape (A) at K = 12 and 24 (seconds) and then
  the floor of shape (B) at L = 0.5 in Arb (Y1's smoke rung, 3 s), before any kernel work.

### 5.4 The hand-off

For track habiro (and any construction): the witness vector v (out/t3_instance.json) and the labels/s are fixed; a
candidate Gram G′ on the same window is first tested by vᵀG′v (one Arb evaluation). If it is negative, the candidate
fails on the record's own window with the record's own witness; if positive, shape (A) with `chol_residual_floor` is the
next step, and only then shape (B). The negative here is the yardstick: a positive at K = 12 costs the same kernel
time as this negative did.

## 6. PREREG scoring (759a5e83)

| # | prediction | outcome |
|---|---|---|
| P1 | Arb midpoints vs record floats < 1e-9; Weil λ_min > 0 | HELD: 2.1e-16; Weil +2.276291e-4 |
| P2 | λ_min ∈ [−0.2250, −0.2236] | HELD: −0.2242718 |
| P3 | integer v, max 10⁴, vᵀMv certified < 0, relative radius < 1e-8 | HELD: radius 3.3e-14 on 1.1e7 (3e-21 relative) |
| P4 | radii < 1e-20; ρ set by S; kernel margin ≥ 0.9 of −S·vᵀMv | HELD: 4.6e-24; ρ = 5.01e-13; ratio 1.000000 |
| P5 | build 0; standard axioms; export > 1 MB; nanoda 0; must-reject tc.rs | HELD: 62 MB; tc.rs:981 def_eq |
| P6 | < 0.5 CPU-h Lean | HELD: ≈ 2 min user |
| P7 | scope estimate | unfalsifiable by this track; stated with y1kc's bands (5.3) |

No PREREG_AMEND.md was needed.

## 7. Four certifier checks (the B1–B4 kinds)

- **Ball domain.** ρ = 501/10¹⁵ ≥ max radius (4.593e-24) + rounding (5e-13), checked exactly entry by entry on the
  decimal endpoints [lo, hi] against [Mint/S ± ρ]; the kernel theorem quantifies over the whole box; no float enters
  the Lean data (Mint from decimal strings by `Decimal.quantize`, v integers).
- **Bound direction.** The claim is "< 0", so the witness value's UPPER endpoint is what matters: −10940108.0588…672 < 0;
  the box widens M in both directions and the bridge subtracts ρ n Σv² (an absolute bound, both signs); θ = 7 ≥ 6.012
  rounds UP; ρ rounds UP; the integral tails and the prime tail are two-sided balls [−tail, +tail].
- **Tail integrability.** Both tails are explicit closed-form bounds (section 2.2), below 1e-150; the [0, δ] piece is a
  two-sided second-order enclosure with the derivative formulas verified by sympy; T and δ are exact dyadics.
- **Split consistency.** One script (t1) produces both rules from the same code; the Weil rule reproduces the record's
  positive λ_min; t2 compares against the record's OWN LabelFamily on the same labels and s; the Lean literals are
  t3's output with md5s recorded; the planted literal is Mint[0][1] of that same object; RG.lean is byte-identical to
  the emitted file (`cmp`).

## 8. Files and md5s (all under sq1/telp/; out/MD5SUMS.txt)

Revision S1 (lead, after bb PASS REVIEW_SQ1_TELP 25a38162): seam stated in two parts (§0.1, §4 Label); K = 24 probe
labelled Lean-elaborated only. Pre-edit copy MEMO_pre_S1.md (77fb2a69).

| file | md5 (8) | role |
|---|---|---|
| PREREG.md | 759a5e83 | predictions, unchanged |
| MEMO.md | (this file) | |
| scripts/t1_arb_habiro_gram.py | 0ac3b731 | the Arb enclosure (after the run of record it was parametrised by SQ1_K / SQ1_S for the K = 24 probe; the K = 12 output re-generated byte-identically: `cmp` passed) |
| scripts/t2_float_compare.py | 5055273e | comparison with the record's code |
| scripts/t3_witness_emit.py | 03154f5c | witness, box, Telperion emission |
| scripts/t4_lean_files.py | 09a143b3 | Instance / Control / Axioms generation, emitter refusal control |
| scripts/t5_probe24.py | 1f23a36f | K = 24 probe (t3 by sed; Lean-elaborated only, no nanoda) |
| scripts/run_kernel.sh, run_timing.sh | 0aa51aab, — | the kernel run of record; timings |
| out/t1_gram_Habiro.json, t1_gram_Weil.json, t1_gram_Habiro_K24.json | 7c5be394, 6a55d786, 41b77d9a | the balls |
| out/t3_instance.json, t5_instance.json | 0f29d947, 7eb14366 | witness, Mint, θ, ρ, certified values |
| out/lean/SQ1TelpRG.lean, out/lean24/SQ1TelpRG24.lean | af5fbe0f, 8737ffbb | emitted certificates (K = 24: Lean-elaborated only, no nanoda) |
| kr_sq1/SQ1Telp/{Bridge,RG,Instance,Control,Axioms}.lean | 0cd0a928, af5fbe0f, 52f58abf, d92869f9, adb944e5 | the Lean of record |
| kr_sq1/lakefile.lean | clone + `lean_lib SQ1Telp` | |
| out/kr_check/{run.log, build.log, axioms.out, export.ndjson, nanoda.json, nanoda.out} | —, 0a73d485, 47e6922e, 373f7fce, —, 5d2b3615 | the run of record |
| out/kr_check/{export_tampered.ndjson, nanoda_tampered.out} | 033f4be2, a14b916f | must-reject |
| out/bridge_check1.log, build1.log, t1_run.log, t2_compare.log, timing/ | — | development runs |

Proposed edits outside this directory (none made): KT_INDEX — none (no new kill test; KT-SQ1 v1 item 6 could cite
`SQ1Telp.habiro_w12_box_negative` as the baseline negative a repaired Habiro Gram must beat); twoleg/W2 §4.2 row 1
could carry the label "λ_min < 0 KERNEL-CHECKED (sq1/telp)".

conjecture1_proved = False. Nothing here is progress on RH.

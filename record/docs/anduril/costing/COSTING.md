# ANDURIL ladder costing: 10^6, 10^9, 10^13 on the current kernel-checked RS5 route

ladder-costing agent (second pass, 2026-10-17; the first pass, 2026-10-15/16, ran the probes). Everything is under
`anduril/costing/`. One diagnostic Lean build this pass (section 4.3).

**conjecture1_proved = False.** This is finite-height verification engineering. Nothing here bears on RH, and no
numerical chase of Lambda was made.

Labels: **MEASURED** = a timing or size measured in this pass (Lean v4.32.0),
with a `file:line` pointer into `logs/` or `probes/`. **COMPUTED** = produced by a script in `tools/` or `census/` from
measured inputs (untrusted Python). **ESTIMATE** = a modelled or extrapolated number; each says what it rests on.
"Kernel" means the `lean` process that checks a module (elaboration + `decide +kernel`); "emitter" means the untrusted
Python pipeline that produces the certificate (`tools/emit5h.py`), which itself runs one Lean `#reduce` per chunk.

---

## 0. One-screen summary

- **Unit costs are now MEASURED at 10^5, 5x10^5 and 10^6** (RS5 `bandOK'` chunks of 157-164 samples). Kernel cost per
  sample is a fixed part plus a part linear in the number of Dirichlet terms N(t) = floor(sqrt(t/2pi)) (refit in
  section 3.1). The emitter costs as much as the kernel (it re-runs Lean). One sample per zero plus one per chunk.
- **Lines to 10^6 (COMPUTED from the fit): 1.736e6 zeros, one kernel check and one emitter run per sample, plus a fixed
  cost per chunk.** This agrees with the earlier rough sizing and with `amortised/DESIGN.md` section 6.3.
- **The blocker for 10^6 is not the line, it is the top edge.** The Turing band needs a horizontal edge at T = 10^6,
  certified by the Euler-Maclaurin evaluator with cut N = 0.3 T = 3e5 terms per piece. The evaluator is linear in
  N per run up to N = 36000 (MEASURED, T up to 1.2e5), but a single `decide` run at N = 60000 ran
  36x over the linear law and was stopped at the time cap (MEASURED, T = 2e5), and a sequential re-run of the same kind of piece
  died with a hard kernel **stack overflow** (MEASURED, section 4.3). Independently, the two endpoint boxes at
  T = 1.2e5 cost 18x the linear law (MEASURED) at the very N where a piece is normal. Diagnosis (section 4): the kernel's
  lazy evaluation of one `Nat.rec` run of N steps, not arithmetic and not the height. Fix: checkpointed evaluator runs
  (state emitted every <= 2e4 terms, re-checked by `StO.beq`), a small Lean change with no new mathematics. With it the
  10^6 edge (N = 3e5 per piece run, ~84 pieces) is within reach (ESTIMATE).
- **10^6 verdict: feasible on the current RS5 route** after (i) the chunked edge evaluator, (ii) a pin choice in
  `H11K_Turing` (the shipped 6-digit pi pins cap a band at ~1.7e6 zeros (ESTIMATE), one zero count short of the rung;
  Mathlib ships `Real.pi_gt_d20`/`pi_lt_d20`, which lifts the cap), and (iii) running the emitter's `#reduce` and the
  kernel checks in parallel; today they are serialised.
- **10^9: not on this route.** The lines need one per-sample certificate for each of 2.845e9 zeros, at up to
  12615 terms per sample (COMPUTED), and the top edge needs N = 3e8 terms per piece run (ESTIMATE). The amortised
  design (`amortised/DESIGN.md`, not redone here) is feasible for the lines, gated on its M0 micro-benchmark;
  the edges still need a non-EM off-line evaluator (the 1e9 design memo's fourth brick).
- **10^13: no kernel route** (4.312e13 zeros, about 1.4e11 chunks, on this route; out of reach even amortised per
  DESIGN.md). This is the external-compute sibling island's rung.

---

## 1. What is being costed

The current hypothesis-free route is the H11K template (`H11K_h11000.lean`, granted at height 11004): the on-line zeros
come from RS5 Riemann-Siegel sign-change chunks (`RS5.bandOK'`, one `decide +kernel` per chunk of ~160-300 dyadic
samples), and the zero count is closed by ONE Turing band per rung: two horizontal edges (`Arb4.edgeOK`, checked per
piece via `H11K_EdgeSplit`), two slabs (`slabOK`), the K6a/K6b/pin side conditions in one `decide`, and the band glue.
A rung [T0, T1] therefore costs

    lines(T0, T1) + edges at the band tops + slabs + glue,

with the bottom edge and slab of the first band reused from the rung below. The lines scale with the number of zeros
(per-sample cost ~ sqrt(t)); the edges scale with T (EM cut N = 0.3 T) and with the number of bands.

---

## 2. Measured table

### 2.1 Lines: RS5 `bandOK'` chunks (lane H11K format, sharp margin 3/5, mesh 2^-6)

| Chunk | Band [T0, T1] | Samples / zeros | N terms | Provenance |
|---|---|---:|---:|---|
| Q1e5 | [100109.375, 100210.625] | 157 / 156 | 126 | `logs/probes_150.log:8-10`, `probes/Q1e5/emit.err:1-4` |
| Q5e5 | [500104.547, 500195.203] | 164 / 163 | 282 | `logs/probes_150.log:25-27`, `probes/Q5e5/emit.err:1-4` |
| Q1e6 | [999004.516, 999086.453] | 157 / 156 | 398 | `logs/probes_150.log:42-44`, `probes/Q1e6/emit.err:1-4` |
| [internal operating detail omitted from this copy] |

All MEASURED. Sample counts equal the mpmath zero count plus one in every chunk
(`probes/Q*/write.out`), so samples per zero = 1 + 1/chunk. Every chunk is sharp (`sharp_margin: true`, k = 3/5,
`bandOK'`).

### 2.2 Edges: Arb4 `EdgeD` at T = 3e4 .. 2e5 (EM cut N = 0.3 T)

`CE_*` = whole edge in one file (edgeRest + every piece + the `_pieces`/`_hAH` glue). `CP_*_rest` = `edgeRest` alone
(the two endpoint boxes `boxOK` and the scalar conjuncts). `CP_*_p<j>only` = `pieceJ E j` alone. `CP_*_p<j>` = rest +
piece j. The evaluator run (`ArbEcon.Off.runO`, N-2 steps) is recomputed inside every piece and every box.

| Module | T | N | pieces | Content | Outcome | Provenance |
|---|---:|---:|---:|---|---|---|
| h11000 read-back | 11004 | 3302 | 25 | whole edge | ok | `governance/h11000/READBACK_AND_ladder_h11000_kernel_A1.md:264` |
| CE_T30003 | 30003.25 | 9001 | 25 | whole edge | ok | `logs/builds_1.log:32-33` |
| CE_T59999 | 59999.75 | 18000 | 26 | whole edge | ok | `logs/builds_1.log:41-42` |
| CE_T119999 | 119999.25 | 36000 | 36 | whole edge | **stopped at the time cap** | `logs/builds_1.log:50-51`, `logs/watchdog.log` |
| CP_T59999_rest | 59999.75 | 18000 | 26 | two boxes + scalars | ok | `logs/builds_diag.log:5-6` |
| CP_T59999_p0only | 59999.75 | 18000 | 26 | piece 0 (sigma = 2) | ok | `logs/builds_diag.log:14-15` |
| CP_T59999_p0 | 59999.75 | 18000 | 26 | rest + piece 0 | ok | `logs/builds_pieces.log:5-6` |
| CP_T59999_p12 | 59999.75 | 18000 | 26 | rest + piece 12 | ok | `logs/builds_pieces.log:14-15` |
| CP_T59999_p25 | 59999.75 | 18000 | 26 | rest + piece 25 (sigma = -1) | ok | `logs/builds_pieces.log:23-24` |
| CP_T119999_rest | 119999.25 | 36000 | 36 | two boxes + scalars | ok | `logs/builds_diag.log:23-24` |
| CP_T119999_p0only | 119999.25 | 36000 | 36 | piece 0 | ok | `logs/builds_diag.log:32-33` |
| CP_T119999_p0 | 119999.25 | 36000 | 36 | rest + piece 0 | ok | `logs/builds_pieces.log:32-33` |
| CP_T119999_p23 | 119999.25 | 36000 | 36 | rest + piece 23 | ok | `logs/builds_pieces.log:41-42` |
| CP_T200000_p0only | 200000 | 60000 | 48 | piece 0 | **stopped at the time cap (exit 142)** | `logs/builds_diag.log:41-42` |
| DIAG_Ncliff | 200000 then 119999.25 | 36000 then 60000 | 48 / 36 | piece 0 at a forced N, two theorems, sequential | **"Stack overflow detected. Aborting." (exit 134)** | `logs/builds_diag2.log:4-6`, `probes/DIAG/build_DIAG_Ncliff.out:2-3` |

All MEASURED. The slow runs did 20-70x more instructions than the normal ones at a steady rate, so they were
computing, not waiting.
Piece counts and EM cuts: `probes/*/plan.out:1`.

### 2.3 Derived per-run unit costs (COMPUTED from 2.2)

One "run" = one evaluator pass over N terms. A piece is one run plus its side checks; `edgeRest` holds two runs (the
endpoint boxes, which force only the head accumulator).

| Source | T | N | Note |
|---|---:|---:|---|
| h11000 top edge, whole file / (25 + 1.1 runs) | 11004 | 3302 | on the linear law; whole-file figure |
| CP_T59999_p0only | 59999.75 | 18000 | on the linear law |
| CP_T59999_p12 - rest | 59999.75 | 18000 | on the linear law |
| CP_T59999_p25 - rest (sigma = -1) | 59999.75 | 18000 | on the linear law |
| CE_T59999 whole / (26 + 1.1) | 59999.75 | 18000 | on the linear law |
| CE_T30003 whole / (25 + 1.1) | 30003.25 | 9001 | whole-file; includes `interval_cases`/`norm_num` glue; upper bound |
| CP_T119999_p0only | 119999.25 | 36000 | on the linear law |
| CP_T119999_p23 - rest | 119999.25 | 36000 | on the linear law |
| CP_T59999_rest, as two runs | 59999.75 | 18000 | a box is about 0.55 of a piece run |
| **CP_T119999_rest, as two runs** | 119999.25 | 36000 | **18x the law at the same N where a piece is normal** |
| **CP_T200000_p0only** | 200000 | 60000 | **killed; > 36x the law** |

The linear regime holds per piece run from N = 3302 to 36000 and T = 1.1e4 to 1.2e5.

---

## 3. The cost model and its fit

### 3.1 Lines (COMPUTED; `costmodel_line.py`, refit in this pass)

[internal operating detail omitted from this copy]

### 3.2 Edges (ESTIMATE on the MEASURED per-run law; `tools/costmodel_rungs.py`)

    edge(T) = 0.3 T terms x (cost per term) x (pieces(T) + 1.1 runs)          [chunked-evaluator regime only]

pieces(T) MEASURED 25 / 25 / 26 / 36 / 48 at T = 1.1e4 / 3e4 / 6e4 / 1.2e5 / 2e5 (`probes/*/plan.out`), fitted as
48 (T/2e5)^0.35 above 2e5 (a weak extrapolation; `DESIGN.md` 6.4 uses pure linearity in T from the edge at 11004, which
is the low end of the range I quote). The law is valid only if each evaluator run is split into checkpointed segments
(section 4.4); a single run of N >= 60000 terms does not follow it (section 4).

### 3.3 Bands

`H11K_Turing` pins pi with `Real.pi_gt_d6`/`pi_lt_d6` (`H11K_Turing.lean:65-66`). Its header derives a ~700-zero cap for
the older `3.14 < pi` pins from a loss of 2 (pi - 3.14) N against the K6a slack; the same slack (2.23 rad) with the
6-digit pins gives **~1.7e6 zeros per band (ESTIMATE)**. Mathlib in this island ships `Real.pi_gt_d20`/`pi_lt_d20`
(`Mathlib/Analysis/Real/Pi/Bounds.lean`), under which the pin loss is negligible and a rung is one
band; `DESIGN.md` 6.4 says the same. Whether the K6b/Gamma vertical-edge brackets stay in budget over a band 10^6 or
10^9 units high is UNVERIFIED (flagged in DESIGN.md 6.4; the untrusted planner can answer it before any Lean is written).

---

## 4. The T = 200000 diagnosis

### 4.1 What the edge split means

`emit_edge.py` writes one `EdgeD` (`tn`, `tq`, EM cut `N`, log bound `L`, `m` pieces with their `PieceD` data, two
endpoint boxes, `Lo`/`Hi`) and one theorem per conjunct of `Arb4.edgeOK` (`H11K_EdgeSplit.lean`):

- `pieceJ E j` = `pieceOK` for octant piece j (`Arb4_Side.lean:308`): run the off-line evaluator for N-2 steps from
  `StO.init c 5` (six accumulators), one more step, then `checkOct`, `geomOK`, `gOK`, `remOK`, `budgetOK`;
- `edgeRest E` = everything else: label steps, endpoints, the two endpoint boxes `boxOK` (`Arb4_Edge.lean:96`; each
  box re-runs the same evaluator at the centre of piece 0 and of piece m-1 and reads only the head accumulator), the
  final pi/arctan inequalities.

`p0only` = piece 0 alone, `rest` = `edgeRest` alone, `p0` / `p23` = rest plus that piece.

### 4.2 What the source rules out

I read the evaluator end to end for anything whose op count or size grows with T:

- `stepO` (`EMZetaOfflineEval.lean:110`): per term one `logInc` (fixed-length series, fast path from n = 256), one
  `ampl` (integer Newton `rootLoop`; for q = 1 it is one division and stops at the first non-decrease), one `trig` with
  the angle reduced by `Nat.div` (`Probes/ArbEconomics_Eval.lean:152-167`, Horner kernels of fixed length 9), and one
  `addChain` over the accumulators. Every primitive is `Nat.add/sub/mul/div/mod/pow/shiftLeft/shiftRight/ble/beq`,
  which the kernel evaluates with GMP on literals. The op count per term is a constant.
- Operand sizes: the angle is `tn * llo >> tq` at 64 fractional bits, about 2^86 at these heights. At T = 200000 the
  data are `tn = 200000, tq = 0`; at T = 119999.25 they are `tn = 479997, tq = 2`. The T = 200000 numbers are smaller.
- Side checks (`checkOct` `H1000Octant.lean:521`, `remOddG` `EMZetaOfflineCheck.lean:207`, `checkG` `:443`, `remOK`,
  `geomOK`, `budgetQ`, `Q.npow`/`pochQ`): closed forms with fixed small exponents (K = 6, p = 5, degree 13); nothing
  recurses over N or `tn`. `Q` is unnormalised rationals with `Int` comparisons.
- The certificate data of the two slow pieces (`CP_T200000_p0only.lean:17-21,95` against `CP_T119999_p0only.lean`)
  differ only in `N` (60000 vs 36000), `tn/tq`, the budget `FN/FD`, `Qr` (= t^13, as `remOK` requires), `E`, `U`,
  `aQ`; piece 0 has `a = 2, b = 0, q = 1, kk = 0` at every height.

So arithmetic does not explain a 36x jump, and the height does not enter the op count. Two facts point at the kernel's
evaluation strategy instead: (i) `edgeRest` at T = 1.2e5 is 18x over the law while a piece at the **same N = 36000** is on
the law, so N alone is not the trigger either; the box forces the state through a different projection path
(`!s1.acc.isEmpty`, then `headD`, then the real part) than the piece (`checkOct`'s `match`, then `ys1.length`, then the
accumulator values); (ii) the slow runs reached a lower memory peak, after far longer, than the fast N = 36000 run, so they were not simply
further along a linear computation.

`runO c o count` is `Nat.rec` on `count`, so the kernel first unrolls a nested term `stepO (stepO (... init))` of depth N
and then forces it from the top; the first projection that is forced descends N levels of `whnf` on the C++ stack
before any literal exists. Every cost of that shape (recursion depth, whnf-cache behaviour, `let`-instantiation sharing)
depends on N and on the forcing order, not on t. That matches (i) and (ii) and is consistent with the diagnostic below.

### 4.3 The one diagnostic build (MEASURED)

`probes/DIAG/DIAG_Ncliff.lean`, built 2026-10-17 00:16
(`logs/builds_diag2.log:1-8`): two theorems, `set_option Elab.async false` and `profiler true` so the two would run
sequentially with separate timings. Theorem 1: the T = 200000 piece 0 with N forced to 36000. Theorem 2: the T = 119999.25
piece 0 with N forced to 60000 (the side checks after `checkOct` may be false at a forced N; the evaluator run, which
`&&` forces first, is what is timed).

Outcome: **"Stack overflow detected. Aborting."**, exit 134, after one full evaluator run's worth of work
(`probes/DIAG/build_DIAG_Ncliff.out:2-6`). The only profiler line printed before the abort is `linting took 113ms`
(the lint of the first `def`); no `type checking took` line for either theorem.

Reading. Its time, memory and instruction counts match one full N = 36000 evaluator run (compare
`CP_T119999_p0only`). The missing profiler line for theorem 1 favours "theorem 1 itself overflowed the stack
at the end of its run" over "theorem 1 finished and theorem 2 overflowed at its first depth-60000 descent"; the memory
and instruction counts fit both. Either way the facts established are:

1. The single-`decide` evaluator run has a **hard kernel limit between N = 36000 (fine, three heights) and
   N = 60000** (36x slowdown in the asynchronous default run, stack overflow in the sequential run).
2. The limit is **evaluation-shape dependent, not height dependent**: the same N = 36000 is on the law for a piece and
   18x off for the boxes at T = 1.2e5, and the T = 200000 data are numerically smaller than the T = 1.2e5 data.
3. My `Elab.async false` setting confounds the T question for theorem 1 (the earlier normal runs were asynchronous, and
   the main-thread and worker stacks may differ; `lean --tstack` exists, the C++ sources are not shipped, so I could not
   check). **One asynchronous re-run of theorem 1 alone (T = 200000, N = 36000, default options) would settle whether
   T = 200000 at N = 36000 is on the law.** I did not spend a second build on it.

### 4.4 What fixes it

Checkpointing, not new mathematics. The on-line lane already carries chunk-boundary states and compares them with
`StO.beq` ("kernel-cheap `Nat.beq`", `EMZetaOfflineEval.lean`). For the edges: the emitter writes the evaluator state
`StO` after every <= 2e4 terms (for N = 3e5 at T = 10^6 that is 15 states of a few KB each per piece centre), each
segment is one `decide +kernel` of `StO.beq (runO c o 20000 s_k) s_{k+1}`, and one small lemma
(`runO c o (m + n) = runO c o n ∘ runO c o m`, a `Nat.rec` induction) glues the segments into the `s1`/`sN` that
`pieceOK` and `boxOK` consume. The piece decides then stay in the 0.77-0.91 ms per term regime measured up to N = 36000.
The box path should be re-timed after the change, since its 18x anomaly at N = 36000 is not understood.

---

## 5. Per-rung totals (COMPUTED from sections 3.1-3.3; `tools/costmodel_rungs.py`, `costmodel_line.py`)

Zero counts from the Riemann-von Mangoldt main term: N(1e6) = 1.747e6, N(1e9) = 2.847e9, N(1e13) = 4.312e13;
N(11004) = 1.133e4 is already certified.

| | [11004, 10^6] | [10^6, 10^9] | [10^9, 10^13] |
|---|---:|---:|---:|
| Zeros to certify | 1.736e6 | 2.845e9 | 4.312e13 |
| [internal operating detail omitted from this copy] |
| Chunks (300 samples) | 5.8e3 | 9.5e6 | 1.4e11 |
| [internal operating detail omitted from this copy] |
| Bands with d6 pins / with d20 pins (ESTIMATE) | 2 / 1 | 1668 / 1 | 2.5e7 / 1 |
| Top edge: N, pieces (ESTIMATE, chunked evaluator) | N = 3e5, ~84 pieces | N = 3e8, ~950 pieces | N = 3e12; no route |
| [internal operating detail omitted from this copy] |

Notes on the table.
- The 10^6 line figure reproduces the lead's and DESIGN.md's; the new information is the emitter doubling it, the
  chunk overhead, and the edge, pin and parallelism conditions below.
- The 10^9 edge range: the low end is DESIGN.md's linear scaling from the edge at 11004; the high end is my pieces(T) extrapolation. Both assume a chunked evaluator; a single-run evaluator cannot
  do N = 3e8 at all (section 4). With d6 pins the edges at 10^9 (1668 bands) cost more than the lines; with d20 pins
  they are one edge, but N = 3e8 terms per piece run x ~950 pieces is still out of reach for one horizontal segment,
  which is why the 1e9 design memo names a non-EM off-line evaluator as a gating brick.
- Memory: at 10^9 a line sample has 12615 terms against 398 at 10^6, and per-chunk memory grows with N, so chunks
  must shrink at 10^9. UNMEASURED; relevant to the amortised design's M0 as well.
- Census and rescues (COMPUTED, `census/`): five windows, 288,665 consecutive gaps between t = 1.1e4 and 1e6, tested
  exactly as the emitter and kernel see them. At the production mesh 2^-6 with k = 3/5: **one** refusal
  (`census_w2p6e5`, mesh-refused, cured at 2^-7); **zero** margin-refused pairs at any mesh down to 2^-10. The GUE
  small-gap model (`census/fitlaw.json`, "uncurable_per_gap", ratio35) predicts 2.5e-6 pairs per gap at t ~ 4e4 falling
  to 7.4e-8 at t ~ 1e6 that no mesh cures; integrated, about 0.6 such pairs on [1.1e4, 10^6] (ESTIMATE, GUE, x2), of
  order 1-10 on [10^6, 10^9], 1e4-1e5 on [10^9, 10^13]. A margin-bound pair needs a different certificate (a higher-order
  RS remainder or a derivative argument), not a finer grid; none has been needed so far.

---

## 6. Staged plan

### Rung 10^6: feasible on the current RS5 route, with three conditions

- **Stage A, lines [11004, 10^6]** (no new mathematics; emitter and chunk writer exist and were exercised at 10^5, 5x10^5,
  10^6): 5.8e3 chunks. **Condition 1:** today the emitter's `#reduce` and every kernel check run one at a time; run
  them in parallel for this campaign.
  Expect ~6 mesh refusals at 2^-6 (census rate 1 per 2.9e5 gaps), cured by local mesh 2^-7..2^-10, which the emitter
  supports (`tq`).
- **Stage B, the top edge at 10^6** (blocking): N = 3e5, ~84 pieces. **Condition 2:** implement the checkpointed
  evaluator run of section 4.4 (a few hundred lines of Lean plus an emitter change; the Lean is a glue lemma and a
  `StO.beq` segment theorem, no analysis). Then the edge is within reach (ESTIMATE), parallel over pieces. Without it
  there is no edge above T ~ 1.2e5 on this route (MEASURED cliff). Also re-time `edgeRest` after the change.
- **Stage C, the Turing band(s)**: with d6 pins the rung is 2 bands (cap ~1.7e6 zeros against 1.736e6; the cap is an
  ESTIMATE, so budget for 2). **Condition 3:** either accept the extra band (one more edge at ~3e5 and one more slab,
  cheap) or switch `H11K_Turing` to `Real.pi_gt_d20`/`pi_lt_d20` (a constant change in a proof that was already copied
  once for the d6 pins). Check the K6b/Gamma vertical-edge brackets over a 10^6-high band with the untrusted planner first
  (UNVERIFIED, DESIGN.md 6.4).
- **Stage D**: slab above 10^6 (`slabOK`; uncosted, small at 11004),
  `H11K`-style compose and AxiomGuard, the Comparator/judge plan for ~5.8e3 chunk modules (a compose judge, as DESIGN.md
  M7 notes).
- The amortised route would cut Stage A sharply, but it does not exist yet (milestones M0–M7 per
  DESIGN.md) and does not touch Stages B-D. For 10^6 the current route is the shorter path.

### Rung 10^9: needs amortisation AND a new edge evaluator

- Current route: one per-sample certificate for each of 2.845e9 zeros (9.5e6 chunks), and either 1668
  edges (d6) or one edge of 3e8 terms per piece run (d20). **Not a plan.**
- Amortised lines (DESIGN.md): feasible, gated on M0 (the kernel cost and memory of a 2^16-leaf fixed-point FFT under `decide +kernel`). The N-cliff of
  section 4 is a direct warning for M0: a 2^16-deep lazily forced tree is the same shape that failed here at 6e4.
- Edges: the EM evaluator with N = 0.3 T (3e8 terms per piece run, ~950 pieces) is out of reach for the single edge at
  10^9 even when chunked; the 1e9 design
  memo's fourth brick (an off-line evaluator with sqrt(T) terms: an off-line Riemann-Siegel remainder, or Trudgian's
  integral-of-S Turing variant) is required. Unauthored; a major formalisation.
- Rescues: of order 1-10 margin-bound pairs (ESTIMATE) need a certificate that does not exist yet.

### Rung 10^13: no kernel route

4.312e13 zeros on this route, out of reach even with amortisation and interpolation (DESIGN.md). Platt-Trudgian's
native Arb run to 3e12 took ~856 core-years. The charter's external-compute sibling island (the same verified evaluator
under `native_decide`, trusting the compiler, GMP and the hardware; DESIGN.md's ESTIMATE) is the only named
route, and it additionally needs the verified FFT-amortised evaluator (the 1e13 plan's A5). Keep `draft`.

---

## 7. Open risks

1. **Kernel N-cliff / stack overflow** on long lazily-forced `Nat.rec` runs (section 4): MEASURED at N = 60000, shape
   dependent, unexplained for the boxes at N = 36000. Every new `decide` shape needs a timing probe at scale before a
   campaign; this also applies to the amortised FFT tree.
2. **T-dependence not fully excluded** for the edges (section 4.3, point 3); one asynchronous re-run of
   `DIAG_Ncliff` theorem 1 settles it.
3. **Band cap and vertical brackets**: the ~1.7e6 cap is an ESTIMATE from a header comment; the d20 pin switch is
   mechanical but the K6b/Gamma budgets over wide bands are UNVERIFIED.
4. **Serial kernel and emitter runs**: serialise the campaign (Stage A condition 1).
5. **Fit basis**: three chunks, 157-164 samples each; the 300-sample chunk overhead share is assumed.
   Extrapolation beyond 10^6 carries a factor [1, 2].
6. **Memory growth with N** per chunk is extrapolated, not measured, above 10^6.
7. **Margin-bound (Lehmer-type) pairs**: zero seen in 288,665 gaps; ~0.6 expected to 10^6 under a GUE model, so the
   rung may complete without a rescue certificate, or may need one.
8. **Emitter trust seam is unchanged**: untrusted Python plus one Lean `#reduce`; the kernel re-checks everything, but
   the emitter's CPU equals the kernel's and is part of every total above.
9. **Artefact volume** at 10^6 (5.8e3 modules) needs a compose-mode judge plan; at 10^9 the current route's 9.5e6
   chunk modules are themselves disqualifying.

---

## 8. Files

- `COSTING.md` (this file). `costmodel_line.py` (first pass; line totals). `tools/costmodel_rungs.py` (this pass;
  per-rung totals, edges, bands). `census/census.py`, `census/fitlaw.py`, `census/*.json|.log` (first pass).
- Probes: `probes/Q1e5|Q5e5|Q1e6/` (RS5 chunks: band JSON, `.lean`, `.olean`, `build_*.out`, `emit.err`);
  `probes/E3e4|E_239999_4|E_479997_4|E_200000/` (edges: `plan.out`, `CE_*.lean`, `CP_*.lean`, `build_*.out`);
  `probes/lib/H11K_EdgeSplit.olean`; `probes/DIAG/DIAG_Ncliff.lean` and `build_DIAG_Ncliff.out` (this pass).
- Logs: `logs/builds_1.log`, `logs/builds_pieces.log`, `logs/builds_diag.log`, `logs/probes_150.log`,
  `logs/probe_P1e5.log`, `logs/probe_P5e5.log`, `logs/rss_E1p2e5.log`, `logs/watchdog.log`, `logs/builds_diag2.log`
  (this pass).
- Drivers: `probes/run_rs5_probe.sh`, `probes/build_scratch.sh`, `probes/build_capped.sh`,
  `probes/watchdog*.sh`, `probes/pick*.py`. Emitters (scratch copies, untrusted): `tools/emit5h.py`,
  `tools/rs4_certgen.py`, `tools/write_band.py`, `tools/write_chunk.py`, `tools/plan_edge.py`, `tools/emit_edge.py`,
  `tools/emit_slab.py`.
- Referenced, not modified: `anduril/amortised/DESIGN.md`;
  `governance/h11000/READBACK_AND_ladder_h11000_kernel_A1.md`;
  `telperion/examples/zeta_reflection/lean/{Arb4_Side,Arb4_Edge,Arb4_Q,EMZetaOfflineEval,EMZetaOfflineCheck,EMZetaHighCfg64,H1000Octant,H11K_EdgeSplit,H11K_Turing,H11K_Line,H11K_h11000}.lean`,
  `Probes/ArbEconomics_Eval.lean`; `telperion/docs/{COMPUTE_PLAN_AND_ladder_1e6,DESIGN_AND_ladder_1e9,COMPUTE_PLAN_AND_ladder_1e13}_2026-09-22.md`.

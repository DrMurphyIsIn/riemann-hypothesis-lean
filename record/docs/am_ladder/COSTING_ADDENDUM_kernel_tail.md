# Proposed addendum to COSTING.md (f81d763b): the heavy tail of kernel segment cost

am-ladder agent, 2026-11-07; corrected by the lead 2026-11-08 after bb L-2 (pre-edit copy COSTING_ADDENDUM_kernel_tail_65fbfeae.md).
This is a proposal only. COSTING.md is not edited. The tables under "What was measured" are MEASURED on this
host (Apple M3 Ultra, Lean v4.32.0, plain `lean`, under leanlock). Raw data is in `am_ladder/g4/` and
`g0/`. conjecture1_proved = False.

## What was measured

Each decide is `StO.beq (ArbEcon.Off.runO c oc L s_i) s_(i+1) = true`, one `decide +kernel` per segment of L terms.
The test case was the chunked top edge at T1 = 280018.5: 44 pieces, N = 84006.

| SEG (terms) | Segments | Median user s | Outliers (> 3x median) | Worst | Peak RSS |
|---:|---:|---:|---|---|---:|
| 5000 | 32 (8 slow regions x 4) | 6.0 | 0 | 6.24 s | 5.96-6.39 GB |
| 10000 | ~70 (piece 0, p18, p10, p28 re-split, the T1 slab's 54) | 10.5 | 0 | 11.7 s | 7.0-7.2 GB |
| 20000 | 176 (plus 44 tails of 4004 terms) | 20.7 | **6 (3.4%)** | > 4311 s (killed) | 8.3-8.6 GB |
| 30000 | 2 (plus 1 tail) | 29.4 | 1 (the 24004-term tail: 110 s, 4.6x) | 110 s | 9.7 GB |
| 40000 | 2 | 48 | 0 (57 s, 1.4x) | 57 s | 11.0 GB |
| 60000 | 1 | - | 1 | killed at 1200 s (the law gives ~52 s) | - |

**The outliers at SEG 20000:**

| Segment | User s | Instructions retired | Ratio to median |
|---|---:|---:|---:|
| p28_s4 | > 4311 | > 3.2e13 | > 208x |
| p10_s3 | 3510 | 2.76e13 | 169x |
| p31_s2 | 3472 | 2.78e13 | 168x |
| p18_s1 | 2085 | 1.68e13 | 101x |
| p26_s3 | 460 | 3.75e12 | 22x |
| p32_s4 | 127 | 1.08e12 | 6x |

A normal segment retires 1.4e11 instructions.

## Properties

1. **Deterministic.** A byte-identical re-run of p18_s1 took 2104 s and retired 1.6809e13 instructions, against
   2085 s and 1.6816e13 originally.
2. **Not the arithmetic.** The bit-exact Python mirror (`offline_model`) runs every slow region in 0.54-0.62 s,
   the same as its neighbours, so the work per term (the Newton steps of `ampl`, `logInc`, `trig`) is uniform.
3. **Not tied to a piece's parameters.** The slow pieces have q = 8 or 32, and many pieces with the same q are
   normal. Within a slow piece only one segment is slow. While slow, RSS is lower (5.7-7.1 GB) than in a normal
   segment (8.3 GB).
4. **It depends on the depth of one run.** The same terms at SEG 5000 (all 6 outliers) and at SEG 10000 (2 tested)
   are on the 0.82-0.86 ms/term law. The tail appears from 20000 on (and at a 24004-term tail inside the 30000
   run), and a 60000-term segment does not finish.
5. **It is the same signature as COSTING §2.2 and §4:**
   - CP_T200000_p0only was killed at 1800 s after 1.60e13 instructions;
   - CE_T119999 was killed after 1.46e13;
   - the box path ran 18x the law at N = 36000;
   - the slow runs sat at lower RSS.

   So §4.3's "hard kernel limit between N = 36000 and 60000" is better read as two effects:
   - a stack-depth abort, which is real (DIAG_Ncliff);
   - **plus** this data-dependent slowdown, which already occurs at 20000 with a probability of about 3% per segment.

   The mechanism inside the kernel is not identified. The likeliest suspect is whnf caching or sharing on a deep,
   lazily forced `Nat.rec` term, but the C++ sources are not shipped.

## What it changes in COSTING

**§3.2 (edges).** The per-run kernel law (0.81-0.84 ms/term, MEASURED) holds at SEG ≤ 10000 once a per-module import
cost of about 2.0 s is separated out: the SEG 10000 median of 10.5 s is 8.5 s of kernel work (0.85 ms/term) plus
the import, i.e. 1.05 ms/term ALL-IN per module (MEASURED, 1 to 3 slots). The pilot (PILOT_REPORT 3b732d76) found the
per-term rate 33% higher at 4 slots for line chunks; budget for that. The edge cost formula (a PROJECTION) is:

    edge(T) = 0.3 T x 0.84 ms x (pieces + 1.1) + (pieces x ceil(0.3 T / SEG) + 3) x 2.0 s

| T | Pieces | SEG | Formula (PROJECTION) | Measured |
|---|---:|---:|---:|---|
| 280018.5 | 44 | 10000 | **1.11 CPU-h** (0.88 runs + 0.22 imports) | 1.09 CPU-h on the law at SEG 20000, before the outliers |
| 10^6 | ~84 | 10000 | **7.36 CPU-h** (5.96 + 1.40) | - (never run; a scale probe at 1e6 is owed) |

The earlier "~1.3 CPU-h" at T1 did not follow from the formula (bb L-2); add up to 33% for 4-slot contention.

At SEG 20000 the measured T1 edge cost **4.96 CPU-h**, with the tail.

**§6, Stage B (PROPOSED rule; see STAGE1_RULES.md for the binding form).** Use SEG = 10000. Set a per-module timeout of about 60 s, and on a timeout run
`emit_edge_chunked.py --resplit` at SEG 5000 (branch anduril/h280000-stage0, 173c644a0). Repeat the SEG sweep at
T = 10^6 before the campaign, because the literals there are larger.

**§7, risk 1.** Add the heavy tail to the N-cliff risk.
- Every `decide` shape needs a tail pilot, with dozens of samples rather than 3, before a campaign.
- The RS5 line chunks (`bandOK'`) have not been sampled for it. A 60-chunk pilot is recommended before h280000's
  Stage 1.
- The amortised M0 FFT tree is a deep lazily forced term too, so the same caution applies.

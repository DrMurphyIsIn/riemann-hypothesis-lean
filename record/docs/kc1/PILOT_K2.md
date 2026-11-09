# PILOT_K2: the KC-1 kernel-cost pilot on the binding band [548, 550]

*AI review by bb, NOT an operator read-back.* Day 1 (Wed 2026-10-28). Plan of record: WEDNESDAY_PLAN.md v11 (04e3f550), KC-1 PLAN
v1.3 (a1703808), section 4, K2.
- **Frozen inputs:** code_frozen, read only; bands_v2/modern_548_550.json 69064b78; modern_profile 416022ec. The frozen F0 (558248cd)
  was not touched.
- **Lean:** only through `ARDA_LEAN_SLOTS=1 leanlock.sh`, with plain lean v4.34.1 against the read-only CN-1/Mathlib build
  (lean/bblean.sh 4bbd2c9b). No lake was run.
- **No subagents** (COMMON.md).

## Verdict

**K2 PASSES, by about two orders of magnitude.**

**The kernel cost.** For a per-band verifier in the recommended design (band data plus a generic Bool checker, Int fixed point,
decided by `decide +kernel`), the extrapolated per-band kernel cost is:
- about **8-10 minutes at the frozen configuration** (8 cells, degree 24);
- about **2.5 minutes in a lean configuration** (degree 10, a short X1 tail).

The peak memory of any single unit is **9.6 GB**, against the K2 limits of 24 h and 64 GB.

**How the units measure up:**
- **§8.1 is the dominant unit, as I expected,** but it does not bind: 52 s per cell at degree 24, 11 s at degree 10.
- **The precision budget is set by the gap obligation:**
  - Arb's working-precision threshold is **204 bits** (COMPUTED);
  - the verifier itself needs only **about 112-bit enclosures** (COMPUTED);
  - S = Σ|c_j|F_j = **1.63e30**.
- **Exact rational ℚ is the wrong number type.** It is about **21× slower** than Int fixed point on the identical computation.
- **In-kernel exact θ by trial division** works at 10⁴ (8.8 s) but **times out at 10⁵ (over 132 s, 23 GB)**.

**Where the real cost of KC-1 sits.** In the NEW LEMMAS the moment-side enclosures need, and in the verifier's soundness proof, not
in kernel time:
- higher-order Euler-Maclaurin for ζ and ζ';
- Stirling/Binet for log Γ and ψ;
- high-precision π and log;
- the K-Bessel mode bound;
- K(1/9).

CN-1's existing ζ and Γ enclosures (first-order EM, Bohr-Mollerup) are far too coarse at 2^-112.

**Recommendation to the user (go/no-go is the user's):** GO on kernel cost. Price the new-lemma work separately, about 10-16
agent-days (INFERRED). It is the real KC-1 risk.

## 1. Precision budget (COMPUTED)

- **Arb bisection** of the full frozen certificate (gap, the 8 §8.1 cells, H-monotonicity), with ctx.prec forced after import
  (prec/prec_run.py e60897ec):
  - CERTIFIED at p >= 204 bits; FAILS at 202. The gap ball radius is 2.2e-3 at 202 bits and 5.8e-4 at 204, against the margin
    1.33e-3.
  - §8.1 already holds at 196 bits, so **the gap obligation binds**.
  - At 512 bits the frozen gap reproduces exactly: [0.00132803252298 ± 2.2e-15].
  - Outputs, by p: 196 b3d889de; 200 c28e931d; 202 8cc4bd68; 204 2334ef0f; 206 9571eb90; 208 8a56a3bb; 212 a11faecf; 224 6e7a7021;
    256 ef89ffd8; 512 7ac19d17.
- **S and the cancellation** (struct/counts.py 13443c92, output 1548837d):
  - S = Σ|c_j|F_j = 1.63e30; max|c_j| = 4.8e29.
  - The moment cancellation is S/|main| = 1.53e29, about 2^110 against the margin.
  - The structure: 35 envelope segments, 69 cells, 98 integration nodes, 41 moments.
- **Kernel enclosure precision** (u1/emit_u1.py fd8e8753, output 82a9a72f). The exact-arithmetic gap after rounding every moment
  enclosure outward:
  - 128-bit: 0.0013280325 (loss 1.3e-12);
  - **112-bit: 0.00132798 (loss 5e-8; still certifies)**.

  Exact or fixed-point arithmetic loses no bits in combination, so the verifier's requirement is the 2^-110 cancellation plus
  safety. Arb's 204 bits is not that requirement.
- **My earlier estimate is corrected.** I estimated "165-200 bits". The Arb threshold is 204 bits; the verifier needs about 112.

## 2. Kernel units (COMPUTED unless labelled)

All units passed. Each unit is one file, with times from /usr/bin/time -l under leanlock. The baseline Mathlib.Data.Rat import is
about 1 s wall and 1.26 GB.

| Unit | What the kernel does | Wall | Peak RSS | Axioms | Files (md5) |
|---|---|---|---|---|---|
| U1 (final inequality) | Σ_j w_j m_j / Z - err - ram > 0 from 41 moment enclosures (112-bit) | 1.1 s | 1.26 GB | std 3 | U1_112.lean ad3ca91e / .out 5f29a9ab |
| U1 tamper | errU raised by 1.4e-3 | rejected (exit 1) | — | — | U1_112_tamper.lean 79598ad6 / .out a57cbd0a |
| U1 lower side, ℚ (U1b) | 41 Laplace moments from node brackets: powers u^(25+4j), primitives, outward 2^-170 rounding, Σ b_j acc_j / Z >= REF | 263.6 s | 6.15 GB | std 3 | emit_u1b.py 19f889d5, U1b_170.lean d9a85c64 / .out 3911a746 |
| **U1 lower side, Int fixed point (U1c)** | the same computation, intervals of Int at scale 2^-170 | **18.8 s** (12.3 s user) | 4.49 GB | propext | emit_u1c.py 283ab9e2, sim_u1c.py c1704fac, U1c_170.lean 18923c46 / .out 50e713d4 |
| **U2: one §8.1 cell, degree 24 (frozen)** | degree-25 Taylor series of H_j(Yc+t) for 41 moments (exp series, product, series reciprocal), U = Σ w_j H_j, sup over the cell of U' + Cauchy remainder < -γ | **51.9 s** | **9.62 GB** | propext | emit_u2c.py 1ef8850b, U2c_150_26.lean 8e22d98d / .out 552f4be9 |
| U2: same cell, degree 10 | as above, NS = 12 (remainder 0.011, still certifies) | 11.2 s | 3.11 GB | propext | U2c_150_12.lean 4871faca / .out 552f4be9 |
| B_root | 100 CN-1-style integer root brackets m^(-p/q), S = 2^128, q = 50 | 1.25 s | 1.26 GB | none | B_root.lean f39d91e4 / .out a01a2584 |
| B_exp | 100 exp brackets on [-0.4, 0]: Taylor N = 26 + the Real.exp_bound remainder, exact ℚ | 2.7 s | 1.60 GB | std 3 | B_exp.lean db5703d2 / .out c63ba2b1 |
| B_log | 30 log brackets (m <= 31) to about 120 bits, atanh series | 1.5 s | 1.39 GB | std 3 | B_log.lean cc9b2dac / .out dfbfab84 |
| U5, θ to 10^4 | exact prime product, chunked trial division | 8.8 s | 2.89 GB | none | U5_10000.lean 492f90a1 / .out 9cde8808 |
| **U5, θ to 10^5** | same | **(kernel) deterministic timeout after 132 s, 23 GB** | 23.1 GB | — | U5_100000.lean 512ea6cc / .out dd35dbd0 |

**Correctness checks:**
- Python simulations of U1c and U2c reproduce Arb: lower 10.644201217966 against 10.6442012179662, and sup U' = -2.2756587447 against
  -2.275658744739 (emit_u2c.out 78bbf5e9).
- My first U1b run failed (got `false`): my REF tolerance of 1e-12 was below the 2^-150 rounding error amplified by the c_j.
  Corrected to 2^-170 and 1e-10. My first U2c run had two elaboration errors (Nat.factorial and |·| unavailable under the minimal
  import), fixed with local `fact`/`iabs`.

**Units not run, INFERRED from the measured per-operation costs** (U1c: about 47k interval operations in about 11 s, so about
0.23 ms each at 170 bits):
- **U3, one sieve row** (sieve.row_check): about 200 operations, plus a few root and log brackets. About 0.1-0.3 s each.
- **U4, one envelope stage:** 35 rows, each with 2 envelope evaluations over 35 segments and 2 low-precision logs. About 2 s.
- **X1 mode bounds** (not in the K2 formula): about 62k low-precision terms as frozen (the 39x39 grid times 41), so about 60-80 s.
  With a tail bound from nb >= 3 (those terms are below e^-220), about 1 s.

## 3. The K2 extrapolation (INFERRED from the measured units)

Per band, in seconds:

| Configuration | U1 | 8 U2 | 35 U3 | 8 U4 | X1 | node + cell exps (98 + 328, B_exp rate) | row constants | Total |
|---|---|---|---|---|---|---|---|---|
| **Frozen** (8 cells, degree 24, 39x39 X1) | 20 | 415 | ~7 | ~16 | ~75 | ~6 | ~10 | **about 550 s (9 min)** |
| **Lean** (degree 10, X1 tail from nb >= 3) | 20 | 90 | ~7 | ~16 | ~1 | ~6 | ~10 | **about 150 s (2.5 min)** |

- **The K2 formula** U1 + 8 U2 + 35 U3 + 8 U4 gives about 460 s (frozen). Peak memory is set by the largest single unit: **9.6 GB**.
  Units must be in separate files or theorems, so that kernel caches do not accumulate.
- **Nine bands:** about 1.4 h (frozen) or about 25 min (lean). That is far inside 24 h and 64 GB. **No re-scope is needed on kernel
  grounds.**
- **The one-time shared library** (INVENTORY rows 1-6 and 9: about 290 values at about 112 bits) is INFERRED at minutes of kernel
  time, from the B_root, B_log and B_exp rates. The lemmas behind it do not exist yet.
- **K(1/9) needs a cheaper certificate.** As frozen it is 3000 certified quadratures. A concave or trapezoid rule needs N ~ 50
  (INFERRED).

## 4. Does §8.1 reduce in the kernel? (bb's v3 note)

**YES.**
- The frozen cell (degree 24, 41 moments, the full series reciprocal) reduces in 51.9 s and 9.6 GB.
- It is the dominant unit, about 75% of a band, which is the binding step I expected. It is nowhere near the limit.
- Degree 10 suffices for this narrow band (remainder 0.011 against the margin 2.04), at 11.2 s. The verifier should take the number
  of cells and the degree as band data.

## 5. The quadrature form, priced (INFERRED)

- **What it removes:** the 2^110 moment cancellation, but on the LOWER side only. P(y) itself cancels by up to 1.55e18 (2^60;
  41-digit coefficients), so it still needs about 80 bits.
- **What it does not remove:** the upper side Σ c_j F_j H_j stays a moment sum, unless the U_q Laplace representation (the lead's
  day-1 check) makes it pointwise.
- **Cost:** a rigorous in-kernel quadrature over 69 cells is about 3x U1c's operation count.
- **Not recommended for KC-1.** The moment form, with one shared library of 112-bit values, is cheaper and simpler.

## 6. The verifier-theorem design: what the pilot established

COMPUTED:
- The shape "band data D plus a generic checker; `checker D = true` by `decide +kernel`" works at real scale:
  - U1, U1c and U2c pass with propext only, or the standard three axioms;
  - no native_decide;
  - the tamper is rejected.
- Int fixed point (dyadic intervals, floor/ceil via Int.ediv by 2^P) is about 21x faster in CPU than exact ℚ (12.3 s against
  261.6 s on the identical U1 lower side).
- Shared subterms are cached by the kernel: carrying powers through the loop costs each power once.
- Rules:
  - structural recursion with fuel;
  - folds of at most about 1000 elements;
  - one unit per file;
  - set maxHeartbeats explicitly for large units (U5 hit the deterministic timeout).

TO DO (not priced in kernel time; it is formalization effort):
- the soundness lemma `checker D = true → Contradiction D q` for all real q in the band;
- fixed-point rounding lemmas;
- series Taylor-model and Cauchy-remainder soundness for §8.1;
- the Laplace-moment identity for the lower side;
- the enclosure lemmas of INVENTORY.md.

## 7. Constant inventory

See INVENTORY.md (69fd2394, in this directory). In summary:
- **About 290 band-INDEPENDENT high-precision values** (ζ, ζ' at 1+d, 1+2d, 2+2d; the Γ ratio; the ψ difference; √π; log n). They
  are shared by all bands with the (d = 1/4, e = 1/25, degree 20) kernel family, which is all five frozen modern bands. Each needs
  NEW lemmas.
- **Band-specific values.** (q0/4)^(-(1+2d)/2), from the existing CN-1 RpowBounds; log(q0/4), from a small new log lemma; node and
  cell exponentials, from Mathlib Real.exp_bound (FROM MEMORY) plus kernel Taylor sums.
- **Low-precision items:** X1 (new K-Bessel bound, L5), K(1/9) (new), row constants (log/sqrt), and the prime-bound profile
  (hypotheses).

## 8. For the user, the lead and the other streams

- **User (go/no-go):** K2 says GO on kernel cost. The open price is the new-lemma formalization: about 10-16 agent-days on top of L1-L5
  (INFERRED: EM 2-4, Stirling/ψ 2-4, π/log 0.5-1, verifier soundness 3-5, K(1/9) 1-2; the K-Bessel bound is part of L5).
- **UNCOND stream:** in-kernel exact θ by trial division is infeasible beyond about 10^4-10^5 (10^5 timed out at 23 GB). X0 = 10^6-10^8
  needs a lane-packed bitset sieve (EHC-1 style), and the primorial or exp comparison at about 1.44 X0 bits meets the Nat.pow exponent
  limit near X0 ~ 10^7 (FROM MEMORY, reference_lean_kernel_pow_exponent_limit). Price that separately before any X0 claim.
- **KC-1 PLAN:** record that the verifier uses Int fixed point and per-band (cells, degree), and that the library is band-independent
  per kernel family.

## Labels and caveats

- **COMPUTED:** the precision bisection, the counts, every kernel timing in §2, and the Python simulations.
- **INFERRED:** U3, U4 and X1 costs, the per-band totals, the library cost, the quadrature pricing, and the agent-day estimates.
- **FROM MEMORY:** Mathlib's Real.exp_bound, its 20-digit π bounds, the absence of a digamma asymptotic in Mathlib, and the kernel
  Nat.pow limit (a memory note from EHC-1). None of these is load-bearing for the K2 verdict.
- **Not covered:**
  - the timings are on one band, the binding one, on a shared machine (load average up to about 17);
  - the enclosures used as data are Arb-derived, not yet proved;
  - EM, Stirling and Bessel enclosure kernels could not be timed, because those lemmas do not exist.

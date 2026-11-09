# Amortised kernel-checked zero certification: design and numerical prototype

ANDURIL amortised-design agent, 2026-10-15/16. Lead: the "Riemann researcher" session. This pass is design plus an
untrusted numerical prototype. There were no Lean builds, no repository edits and no pushes. Everything written is under
`anduril/amortised/`. conjecture1_proved = False throughout. This is finite-height verification engineering
and nothing here bears on RH.

Labels used below:
- **MEASURED** means a timing or size taken on this host (M3 Ultra, 32 cores). Prototype timings are Python
  (`/usr/bin/python3` 3.9, python-flint 0.6.0), single-threaded.
- **COMPUTED** means a number produced by my scripts: Arb via python-flint, or my integer prototype.
- **ESTIMATE** means a modelled kernel cost. Each one says what it rests on.
- **CITED-READ / CITED-ABS / FROM MEMORY** are the literature labels, taken from `lit/SURVEY_RAW.md` (a survey
  subagent that read the papers; I checked its quotes for internal consistency).

Inputs read: the h11000 read-back §6.2–6.3 (`governance/h11000/READBACK_AND_ladder_h11000_kernel_A1.md`),
`rsc0/PLAN.md`, the Lean sources `RS4_Eval`, `RS5_Eval`, `RS4_Sound` (structure only),
`Probes/ArbEconomics_Eval`, `Probes/ArbEconomics_Micro` (its measured kernel unit costs), `H11K_Turing`, `RS5_Band`, and
the ladder charters `AND_ladder_1e6/1e9/1e13`. **The per-sample cost split is MEASURED by ladder-costing** (bandOK'
chunks at 1e5, 5e5 and 1e6, `anduril/costing/probes/{Q1e5,Q5e5,Q1e6}/`): per sample = **0.014 s fixed + 418 µs
per Dirichlet term**, with 1.9–2.5 s of import overhead per chunk subtracted and residuals under 0.004 s. It arrived
after the first draft, which used an inferred 0.057 s + 160 µs. Every projection below uses the measured split. The
earlier figures are recorded in §6.1 for traceability.

---

## 0. One-screen summary

1. **The pick.** The design is a Gaussian-gridding non-uniform FFT, the Booker–Platt / Dutt–Rokhlin line of methods,
   run inside the kernel as Nat-only fixed-point arithmetic. It evaluates S(t) = Σ_{n≤N} n^{-1/2-it} on a whole dyadic
   grid of 2^15–2^16 heights with one FFT. It then decides the sign of Z at every grid point without per-sample
   certificate data, and counts sign changes into the existing `BandZeros` / `H11K_Turing` machinery.
   - Its only analytic input beyond the existing RS lane is Mathlib's `Complex.tsum_exp_neg_quadratic`, the Jacobi
     theta/Poisson identity for Gaussians, plus two geometric tail sums.
   - A simpler fallback, the Taylor-NUFFT, needs only `Complex.exp_bound'`. It shares about 90% of the code and costs
     about 3–6x more kernel time.
2. **The lead's four constraints.**
   - (a) Taylor in t does not amortise: **confirmed**. A t-block of half-width H needs degree D ≥ ~2 per covered sample,
     so it costs at least 2N multiply-adds per sample. It still gives a constant 4–6x in kernel ops, because
     multiply-adds replace trig, but the NUFFT strictly dominates it.
   - (b) Amortisation must come from the n-variable or from band-limited bulk sampling: **confirmed**. Hiary's methods
     are per-evaluation and not kernel-friendly.
   - (c) Checking an FFT costs as much as computing it: **confirmed**. No sound deterministic certificate cheaper than
     recomputation exists for these outputs, so the kernel runs the FFT. A random-point identity check is not sound in
     the kernel.
   - (d) Kernel-friendliness: every error term is an explicit closed form, and every run is Nat arithmetic.
3. **Prototype.** It is exact-integer Python with a-priori rigorous bounds, run at t ≈ 1e5, 1e6 and 1e7 against Arb.
   - **All 22 validations are sound.** At 40+ outputs each, the measured error was at most 0.39 of the a-priori bound
     (median about 0.05).
   - Z_main assembled from the amortised S matches Arb's Z(t) within the RS bound at every check.
   - Python speedup per grid output against the naive integer per-sample sum (MEASURED):

     | Height | Gaussian NUFFT | Taylor-NUFFT |
     |---|---:|---:|
     | 1e5 | 82x | 14x |
     | 1e6 | 207x | 34x |
     | 1e7 | 586x | 86x |

   - Per zero at a grid of 3.5–5 samples per zero, the Gaussian NUFFT is 16x, 49x and 167x faster. The speedup grows
     about like N, as the theory says.
4. **Kernel projections** (ESTIMATE on the measured per-sample split; unit costs in §6.1). Line samples only: edges
   are separate, see §6.4.

   | Target | Zeros | Current lane | Amortised (Gaussian NUFFT) | Verdict |
   |---|---:|---|---|---|
   | 10^6 | 1.747e6 | ~2.3e5 s (63 CPU-h); 0.85 GB source + 7.2 GB olean | ~7.7e3 s (2.1 CPU-h); ~0.08 GB | Feasible either way. Amortised: hours, not days. |
   | 10^9 | 2.847e9 | ~1.0e10 s (325 CPU-yr); 1.4 TB source + 11.7 TB olean | ~3.5e7 s (~1.1 CPU-yr; about 2 weeks on 32 cores); ~19 GB. With a later interpolation stage, ~86 CPU-days. | Feasible only amortised, conditional on the M0 micro-benchmark (§7). |
   | 10^13 | 4.31e13 | ~4.9e8 CPU-yr | ≥ ~7e3 CPU-yr even with interpolation; ~3e5 CPU-yr without | **Infeasible in the kernel.** |

   For comparison, Platt–Trudgian's rigorous run to height 3e12 took 7.5e6 core-hours (about 856 core-years) natively
   (CITED-READ). For 10^13 only the charter's external-compute sibling island remains. That island could be the same
   verified Lean evaluator run by `native_decide`, which trusts the Lean compiler, the C compiler, GMP and the
   hardware, at an ESTIMATED 20–70 CPU-years.
5. **The number that decides 10^9 is still unmeasured.** It is the kernel cost of a fixed-point complex butterfly on a
   perfect-tree array (ESTIMATE 40 µs) and its memory at L = 2^16. A half-week Lean micro-benchmark (milestone M0)
   settles it.
   - The measured in-situ term cost (418 µs) is 2.6x the micro-component figure (160 µs). If the butterfly and the
     other amortised unit costs are 2.6x their estimates too, [1e6, 1e9] costs **~2.0 CPU-years** instead of 1.1.
     That is still feasible, at about 3–4 weeks on 32 cores.
   - Per-sample overhead is now measured at 14 ms, not the inferred 57 ms. If the new assembly inherited all of it,
     [1e6, 1e9] would cost ~2.4 CPU-years. That risk is therefore smaller than in the first draft.
   - Memory: ladder-costing measured a 7.8–10.8 GB peak RSS per ~160-sample RS5 chunk, against a 5.7 GB baseline.
     This makes the L = 2^16 kernel memory check in M0 more pressing.

---

## 1. Literature survey (from `lit/SURVEY_RAW.md`)

| Work | Height / zeros | Algorithm and per-sample cost | Error control | What is trusted | Label |
|---|---|---|---|---|---|
| Odlyzko–Schönhage, Trans. AMS 309 (1988) 797–809 | none (complexity paper) | Group the n-sum, rational-function (multipole) evaluation plus FFT. One precomputation per block of ~T^{1/2} heights, then t^ε per value; first n zeros in n^{1+ε}. | Big-O proofs, no explicit constants | n/a | CITED-READ (OCR scan; the precompute exponent reads "3/2" in the OCR but 1/2 is the only value consistent with the paper's n^{1+ε} total, and matches memory) |
| Odlyzko, 10^20 (1992 ms), 10^22 (Contemp. Math. 290, 2001), 10^23 | billions of zeros near zero #10^22 | OS algorithm, Cray then SGI | Hardware floating point, empirical error estimates; the author's page says "not entirely rigorous" | Hardware FP, code | CITED-ABS |
| Booker, Exp. Math. 15 (2006) 385–407 | worked examples | Rigorous FFT evaluation of L-functions on the critical line, band-limited approximation, generalised Turing's method | Explicit truncation lemmas, MPFI intervals | MPFI, compiler, hardware | CITED-READ |
| Platt, Math. Comp. 86 (2017) 2449–2467 | height 30,610,046,000; 103,800,788,359 zeros, isolated to ±2^-102 | Rigorous FFT, Gaussian-windowed band-limited (Whittaker–Shannon) interpolation, Turing's method; ~6e12 zeta evaluations | MPFI at 300 bits, complex rectangles, explicit lemmas | MPFI, his C code (unpublished), compiler, hardware | CITED-READ |
| Hiary, Ann. Math. 174 (2011) 891–946 | none (complexity) | Per-evaluation exponents 2/5, 1/3 (quadratic exponential sums) and 4/13 (cubic sums with small cubic coefficient). Not amortised. | Asymptotic, no implementation found | n/a | CITED-READ |
| Gourdon (with Demichel), 2004, self-posted | first 10^13 zeros; 2e9 zeros near #10^24 | Optimised OS with Chebyshev interpolation; 1.2 samples per zero | Hardware double plus a ~40-digit module; "difficult to consider such results as proved" (author) | Everything: code, compiler, hardware | CITED-READ |
| Platt–Trudgian, Bull. LMS 53 (2021) 792–797 | height 3,000,175,332,800; 12,363,153,437,138 zeros | Platt 2017 pipeline ported to Arb; Turing variant; counting only | Arb ball arithmetic | Arb, unpublished C code, compiler, hardware; ~7.5e6 core-hours | CITED-READ |
| Trudgian, Math. Comp. 80 (2011) 2259–2279 | n/a | Sharper ∫S(t) bound for Turing's method | explicit | n/a | CITED-READ |
| Machine-checked versions of any of the above | none found | | | | (survey found no credible record) |

Per-zero native cost, COMPUTED from the quotes: Platt–Trudgian's 7.5e6 core-hours over 1.236e13 zeros is about
**2.2 ms of core time per zero**, with 25 samples per zero and rigorous Arb arithmetic. Gourdon is quoted as 725x faster
per unit, using hardware floating point and 1.2 samples per zero.

---

## 2. The lead's constraints, checked

**(a) Taylor in t does not amortise: CONFIRMED** (COMPUTED, `proto/taylor_t_check.py`, `taylor_t_check.json`).
- Setup. Centre the frequencies, x_n − x_c with |x_n − x_c| ≤ X/2 and X = log N. Take a block |τ| ≤ H. The degree D
  needed for 2(HX/2)^D/D! ≤ ε (by `Complex.exp_bound'`) grows like e·HX/2. The samples the block covers, at 1.1 per
  zero, number S = 0.70·H·X.
- Result. D/S falls monotonically to **1.99 and never below** at every height from 1e5 to 1e13. The block's term cost,
  (N·D + S·D)/(S·N), therefore stays at least 2. In "term units" a t-Taylor block is at least 2x worse than the naive
  sum.
- The lead's statement "radius ~1/log N below the zero spacing" is the right picture. The zero spacing is about
  π/log N and each order of the expansion buys about 1/(e·log N/2) of radius.
- Caveat (COMPUTED). Counted in kernel ops, a moment multiply-add is about 8 Nat ops against about 100 for a naive term
  (log, sqrt, trig). The block then costs 0.16–0.25 of naive, a constant 4–6x. That gain does not grow with height and
  the NUFFT dominates it, so the t-Taylor is not pursued.

**(b) Where amortisation can come from: CONFIRMED.** The two designs here group by n, putting log n on an x-grid of
spacing h, and run one or R FFTs. They are the Odlyzko–Schönhage idea with the multipole replaced by a separable kernel
(Taylor in the grid offset, or a Gaussian). Hiary's algorithms only speed up single evaluations (exponents 1/3 and 4/13),
need heavy analysis (iterated van der Corput / Poisson summation on quadratic and cubic sums), and have no implementation
or constants published. They are rejected.

**(c) Verifying an FFT costs about as much as computing it: CONFIRMED.**
- I looked for a sound certificate that is cheaper to check. Each output is a linear functional of all L inputs.
  Freivalds or Schwartz–Zippel checks at random points are probabilistic. In the kernel the "random" challenge is fixed
  in the source, so the untrusted generator knows it in advance and the check is unsound. Fiat–Shamir hashing gives
  only computational soundness, which is not a proof.
- Hint-checking (the generator supplies a quotient, root or reduction index and the kernel verifies it) helps only for
  scalar non-linear operations, and RS4 already uses it.
- The one cheap check that remains is the band count K: the kernel compares a computed count with a literal.
- **Conclusion: the kernel must run the amortised algorithm**, written as a decidable Nat computation with explicit
  error terms. Every design below does this.

**(d) Kernel-friendliness criterion: MET** by both designs (§3). The correctness reduces to:
- one Mathlib identity, `Complex.tsum_exp_neg_quadratic` for the Gaussian NUFFT or `Complex.exp_bound'` for the
  Taylor-NUFFT;
- finite DFT algebra;
- regrouping of finite sums;
- explicit geometric tail bounds.

The run is Nat-only, at P = 64 fractional bits plus guard bits.

---

## 3. Candidate designs and the choice

All candidates evaluate S(T0 + τ_j) = Σ_{n≤N} a'_n e^{-iτ_j x_n} on the dyadic grid τ_j = (j − L/2)Δ, with
a'_n = n^{-1/2} e^{-iT0 log n} and x_n = log n. The x-grid spacing is h = 2π/(LΔ). It is irrational, but enters only
through π brackets. With that h, τ_j·kh = 2πjk/L − πk exactly, so the sum over grid cells k is an L-point DFT once the
(−1)^k is folded into the input. Folding k mod L is exact, by periodicity, so no zero-padding constraint arises.

| Design | Identity | FFTs per band | Butterflies per useful output (MEASURED counters) | Spreading per n | Proof inputs | Python speedup per output at 1e7 (MEASURED) |
|---|---|---|---|---|---|---|
| **Gaussian-gridding NUFFT** (chosen) | Σ_k e^{-(x−kh)²/4b} e^{-iτkh} = (2√(πb)/h) Σ_m e^{-b(τ+2πm/h)²} e^{-i(τ+2πm/h)x}, with b = λh² | 1 (half the outputs used) | log2 L: 11 to 17 | 2Q+1 = 17–21 weights (Greengard–Lee: 2–3 exps per n, then multiplications) | `Complex.tsum_exp_neg_quadratic`; aliasing and truncation tail sums | 586x |
| Taylor-NUFFT (fallback) | x_n = k_n h + ε_n with \|ε_n\| ≤ h/2; e^{-iτε} = Σ_{r<R}(−iy u)^r/r! + rem; y = τh/2 ∈ [−π/2, π/2); \|rem\| ≤ 2\|y\|^R/R! | R = 13–15 (all outputs used) | R·log2 L/2: 65 to 120 | R powers | `Complex.exp_bound'`; nothing else | 86x |
| Odlyzko–Schönhage rational function plus multipole | finite geometric series plus multipole expansions | 1 | ~like the Gaussian NUFFT | hierarchical cluster tree | elementary, but a tree code with near and far fields in the kernel | not built |
| Hiary | quadratic and cubic exponential sums | n/a | per evaluation | n/a | very heavy | not built |

**Choice: the Gaussian-gridding NUFFT.** It has the cheapest kernel run: one FFT, about 5x fewer butterflies than the
Taylor-NUFFT. Its single analytic identity is already a Mathlib theorem. The two error terms are closed-form geometric
tails. The Odlyzko–Schönhage multipole design has the same asymptotics but needs a hierarchical tree code, the most
kernel code of any option, so it was not chosen.

The Taylor-NUFFT is kept as milestone M3. Its proof is the shortest: one `exp_bound'` application. It shares the FFT,
regrouping, assembly and glue with the Gaussian NUFFT, so the first kernel band can land before the theta/Poisson
connection is written.

---

## 4. The chosen design in detail

### 4.1 The identity and its Mathlib form

Write b = λh². For real x and τ:

    Σ_{k∈Z} e^{-(k − x/h)²/(4λ)} e^{-iτhk} = 2√(πλ) Σ_{m∈Z} e^{-λ(τh + 2πm)²} e^{-i(τh + 2πm)x/h}.

This is `Complex.tsum_exp_neg_quadratic` (Mathlib, `Analysis/SpecialFunctions/Gaussian/PoissonSummation.lean:87`):

    ∑' n:ℤ, cexp(−π a n² + 2π b n) = 1/a^{1/2} · ∑' n:ℤ, cexp(−π/a (n + I b)²)

with a = 1/(4πλ) and b = x/(4πλh) − iτh/(2π), after taking out the constant e^{-x²/(4λh²)}.

Keep m = 0 and set v = τh. Then

    e^{-iτx} = (e^{λv²}/(2√(πλ))) Σ_k w_k(x) e^{-iτhk}  +  E_alias,

with w_k(x) = e^{-(k − x/h)²/(4λ)}. Sum against a'_n and regroup by k; this regrouping is exact, by
`Finset.sum_fiberwise_of_maps_to` and periodicity of ω^{jk}. The result is

    S(T0+τ_j) = (e^{λv_j²}/(2√(πλ))) · DFT_L[(−1)^k D_k](j)  +  E_alias + E_trunc,

where D_k = Σ_n a'_n w_k(x_n), restricted to the 2Q+1 cells nearest x_n/h. Only |v_j| ≤ π/2 is used (β = 2).

### 4.2 Error terms

Each term is an explicit closed form. The kernel evaluates them once per band as rational upper bounds. Here
A = Σ n^{-1/2} ≤ 2√N and u = 2^-P.

| Term | Bound | Lean ingredients |
|---|---|---|
| Aliasing (m ≠ 0) | A · 2e^{-2π²λ} / (1 − e^{-4π²λ}). The exponent satisfies (v+2πm)² − v² ≥ 2π²(2\|m\|−1) for \|v\| ≤ π/2. | `tsum_geometric_of_lt_one`, `Summable.tsum_le_tsum`, exp monotonicity |
| Truncation (cells beyond Q) | A · (e^{λπ²/4}/(2√(πλ))) · 2e^{-(Q+1/2)²/(4λ)} / (1 − e^{-(2Q+1)/(4λ)}) | same, plus (Q+1/2+j)² ≥ (Q+1/2)² + j(2Q+1) |
| Gridding rounding | N(2Q+1)(Q+5)e^{Q/(4λ)} · 1.5u (Greengard–Lee recurrence plus products) | per-operation floor lemmas (`ArbEcon.shr_bounds` style) |
| FFT (a priori, global, no per-element radii) | E_{s+1} = (2+2δ_w)E_s + 2^s M0 δ_w + 2u, with E_0 = input error, δ_w = 2u for twiddles, M0 = max input modulus | induction over the tree depth; `Complex.isPrimitiveRoot_exp`, `IsPrimitiveRoot.pow_eq_one` |
| Deconvolution | prefactor × relative error of its chirp recurrence | per-op floor lemmas |
| Phase (thetaMain chirp, restarted every B = 1024 points) | (BΔ)⁴/(24t³) + 4(B³/6 + B² + B)u. MEASURED 1.09e-8 / 3.2e-11 / 2.1e-11 against bounds of 1.13e-8 / 5.1e-11 / 3.9e-11 at 1e5 / 1e6 / 1e7. A first version used B³Δ⁴/(6t³), which was wrong; the measured error exceeded it at 1e5, and it is corrected. | thetaMain derivatives are explicit: ½log(t/2π), 1/(2t), −1/(2t²), 1/t³ |
| θ − thetaMain | the existing 1/t ball, giving the enclosure half-width hw = 2(\|ReS\|+\|ImS\|)/t | `RSDesignTheta.theta_sub_thetaMain` (RSTheta.lean:461), reused |
| Riemann–Siegel remainder | (3/5) t^{-3/4} for t ≥ 4250 | `RSInt.rs_Z_C0'` (RS_BridgeSharp.lean:83), reused |

Parameters come from the target ε_rel = (margin/20)/A, where margin = (3/5)t^{-3/4}. COMPUTED:
- λ = 0.84 / 0.96 / 1.08 and Q = 8 / 9 / 10 at 1e5 / 1e6 / 1e7;
- λ ≈ 1.3 and Q = 12 at 1e9;
- Q = 17 at 1e13.

The analogous Taylor-NUFFT R is 13 / 14 / 15 / 17 / 21.

### 4.3 The integer algorithm the kernel runs (one `decide +kernel` per band)

Literals per band: T0 = tn/2^tq, Δ = 2^-d, ℓ (L = 2^ℓ, ≤ 2^16 at first), N, λ (dyadic), Q, P = 64, and a short list of
index ranges with claimed sign-change counts. No per-sample data.

1. **Set-up, about one naive sample of work.** For n = 1..N compute the term ball a'_n and the log-n bracket. This is
   `ArbEcon.termOf` at t = T0, reused, with a variant `run` that emits terms instead of summing them. Cost: N terms.
2. **Gridding.** Bracket h = 2π/(LΔ) with `Real.pi_gt_d20` / `Real.pi_lt_d20`. For each n compute
   k0 = round(x_n/h) and δ_n = x_n/h − k0 ∈ [−1/2, 1/2].
   - Compute E1 = e^{-δ²/(4λ)} and E2^{±1} = e^{±δ/(2λ)}. This needs a NEW exp-series evaluator, built like the log
     one, with remainder from `Real.exp_bound`.
   - Weights come from w_l = E1·E2^l·E3_l. The table E3_l = e^{-l²/(4λ)} is built by a ρ-recurrence from one exp.
   - Accumulate D_{(k0+l) mod L} += (−1)^{k0+l} a'_n w_l.
   - Data: L complex fixed-point values of about P + log2 N + 4 bits, in sign-magnitude Nat form (Int ops are about 21x
     slower in the kernel, MEASURED). They are stored as a **perfect binary tree in bit-reversed order**, never a list,
     so that kernel recursion depth stays at ℓ.
3. **FFT.** A radix-2 decimation-in-time fold over the tree. Twiddles e^{-2πim/L} come from one trig ball and a
   multiplicative recurrence, with error ≤ m·(δ + 2u).
4. **Deconvolution.** pref_j = e^{λv_j²}/(2√(πλ)) by a two-multiplication chirp recurrence. The output S_j becomes an
   `ArbEcon.St`-shaped ball: Re and Im centres, radius, and the band's log-N bracket.
5. **Assembly and sign decision (certificate-free, §4.5).** Use the phase chirp, Zm_j = 2Re(e^{iθ_j} S_j), and the C0
   gate. Count sign changes over the decided points in each declared index range, and return
   `decide (count = K_claimed)` for every range.

**Memory (ESTIMATE).** One complex value per leaf is about 2 × 10 machine words with kernel object overhead. At
L = 2^16 that is about 10–20 MB per tree version. Whether the kernel's whnf cache retains all ℓ stage versions is
unknown; worst case about 300 MB per band. The prototype's Python resident set peaked at 154 MB at L = 2^17 (MEASURED).
Risk R1 in §7.

### 4.4 Where the existing per-sample code is reused, and the plug-in to the Turing band

- **`RS4_Sound`'s only entry point for the Dirichlet loop is `dstate_inv : Inv c t z.N (dstate c z)`**
  (RS4_Sound.lean:357). Here `Inv` (ArbEconomics_Sound) is exactly "log N bracket plus Re/Im balls of psum t N". So an
  `RS6` checker is RS4's `Checks` with `dstate c z` replaced by a state `s` supplied by the band. Its soundness is
  `check_sound` generalised over any `s` with `Inv c t N s`, a mechanical edit of 12 occurrences.
  - The precise-C0 path at gated points (`RS4.c0Box`, `QuotOK`, the Ψ quotient) is reused verbatim.
  - The sign lemma is reused from `RS5_ZSharp` (`rs5_Z_enclosure'` pattern, `RSInt.rs_Z_C0'`, t ≥ 4250).
- **Output: the same `RS5.BandZeros lo hi K`** (RS5_Band.lean:206). Amortised segments, rescue chunks and existing RS5
  chunks therefore glue by `BandZeros.glue` (RS5_Band.lean:216). `BandZeros.hLine` then feeds the sharp-π Turing
  template `H11K.ValidS` / `stmt_of_validS` unchanged.
- **Rescue.** If a band's count falls short of the Turing pin (a gap the grid missed), the untrusted generator splits it
  into amortised index ranges and inserts an ordinary `RS5_BandSharp` chunk with two samples around the missed gap.
  Nothing new is needed for this.
- **N(t) changes inside a band.** Bands are chosen inside one interval of constant N, of length 4πa. Otherwise the
  extra term (N+1)^{-1/2-it_j} is added per point by a geometric recurrence, one complex multiplication per point.

### 4.5 Certificate-free assembly (COMPUTED, `proto/assembly_check.py`)

Today's lane carries 19 hint numbers per sample (MEASURED: 485 B of source and 4125 B of olean per sample, from
`RS5_Band_T10000_C0`: 144146 B and 1225192 B for 297 samples). At 10^9 that is about 1.4 TB of source and 11.7 TB of
olean, which is infeasible on storage alone. The amortised band carries none:

- **Phase.** e^{i·thetaMain(t_j)} comes from a cubic multiplicative chirp, restarted from one exact trig set every 1024
  points. MEASURED error 1.1e-8 / 3.2e-11 / 2.1e-11 at 1e5 / 1e6 / 1e7, each within the corrected a-priori bound of §4.2. At 1e5 the bound is nearly tight, so a restart block of 512 is safer below 1e6.
- **C0 gate.** |C0| ≤ (t/2π)^{-1/4}·max|Ψ|, where max|Ψ| = 0.9239 (COMPUTED). A point whose main-term box clears
  gate + margin + err + hw is decided without evaluating C0. Only **4.7% / 2.7% / 1.7%** of grid points needed the
  precise C0 at 1e5 / 1e6 / 1e7 (COMPUTED), and the fraction falls with t.
- **Cost.** About 28 Nat ops per grid point, plus the rare precise C0 at about 0.3 ms.
- **The count.** Sign changes over decided points against Arb's zero count in the band:

  | Height | Zeros in band | Deficit at 1 sample/Δ | at 2Δ | at 4Δ |
  |---|---:|---|---|---|
  | 1e5 | 788 | 0.51% (5.2 samples/zero) | 2.8% (2.6) | 18% (1.3) |
  | 1e6 | 3903 | 0.82% (4.2) | 5.2% (2.1) | 29% (1.05) |
  | 1e7 | 9309 | 1.44% (3.5) | 8.3% (1.8) | 43% (0.88) |

  Each missed gap costs 2 sign changes. The missed-gap fractions in §5.3 are therefore half these deficits, and they
  match the GUE small-gap law 0.27/s³.

---

## 5. Prototype (`proto/`): what was built and what it measured

Files:
- `common.py`: the integer naive evaluator modelled on ArbEcon (incremental log series, Newton isqrt, π/2 reduction,
  Horner cos/sin; value-checked against Arb to 3.8e-12 / 8.7e-12 / 5.4e-9 absolute), the integer FFT, and the a-priori
  FFT bound.
- `nufft.py`: both NUFFTs, exact Python ints, with a-priori bounds.
- `run_bench.py`: timings, validation and miss analysis.
- `assembly_check.py`, `taylor_t_check.py`, `projections.py`.
- `bench_1e4/1e5/1e6/1e7.json`, `assembly_check.json`, `taylor_t_check.json`, `projections.json`, `lit/SURVEY_RAW.md`.

Not kernel-faithful, and stated as such:
- The set-up terms a'_n and the Gaussian weights E1 and E2 come from Arb, rounded to 1 ulp. The kernel would use the
  ArbEcon term machinery and a new exp evaluator.
- The naive evaluator tracks no ball radii.
- The error bounds are evaluated in floats (they are closed forms with large slack).

### 5.1 Validation (COMPUTED against Arb; every row sound)

- **D1 (Taylor-NUFFT)**, worst measured error over the a-priori bound at 40+ outputs per run:
  - 1e5: 0.067 / 0.030 / 0.012 at L = 2^10 / 2^12 / 2^13;
  - 1e6: 0.012 / 0.017 / 0.011 / 0.004 at L = 2^10 to 2^15;
  - 1e7: 0.39 / 0.010 / 0.005 / 0.007 at L = 2^10 to 2^16.
- **D2 (Gaussian NUFFT)**: 0.22 / 0.18 / 0.087 at 1e5; 0.036 to 0.13 at 1e6; 0.028 to 0.084 at 1e7.
- **Bound magnitudes** (absolute, on S): D1 2.4e-6 / 4.9e-7 / 9.3e-8 and D2 1.4e-6 / 2.5e-7 / 4.7e-8 at
  1e5 / 1e6 / 1e7, against margins 1.9e-4 / 1.9e-5 / 3.4e-6.
- **Z check.** Z_main built from the amortised S, minus Arb's Z(t): at most 7.4e-6 / 1.3e-6 / 2.3e-7, against the RS
  bound (3/5)t^{-3/4} + 2·err of 1.1e-4 / 1.9e-5 / 3.4e-6. Every check passed.

### 5.2 Cost per output against band length and height (MEASURED, Python CPU time)

The naive per-sample time is 0.254 / 0.709 / 2.06 / 6.30 ms at N = 39 / 126 / 398 / 1261. Per-output times include the
set-up charged as one naive sample per band.

| t (N) | Method | L = 2^10 | 2^12 | 2^13–2^14 | 2^15–2^17 | Butterflies per output |
|---|---|---|---|---|---|---|
| 1e5 (126) | D1 | 43.7 µs (16x) | 48.5 µs (15x) | 49.8 µs (14x) | | 65–85 |
| 1e5 | D2 (useful L/2) | 9.6 µs (74x) | 8.5 µs (84x) | 8.6 µs (82x) | | 11–14 |
| 1e6 (398) | D1 | 51.6 µs (40x) | 55.3 µs (37x) | 60.0 µs (34x) | 61.3 µs (34x) | 70–105 |
| 1e6 | D2 | 15.2 µs (136x) | 10.2 µs (202x) | 9.7 µs (212x) | 10.0 µs (207x) | 11–16 |
| 1e7 (1261) | D1 | 66.4 µs (95x) | 63.8 µs (99x) | 67.8 µs (93x) | 73.4 µs (86x) | 75–120 |
| 1e7 | D2 | 34.4 µs (183x) | 15.0 µs (420x) | 10.8 µs (581x) | 10.7 µs (586x) | 11–17 |

How to read it:
- Cost per output grows like log L. The speedup grows like N/log L, roughly 3x per decade of t at fixed L.
- D2 needs band lengths of a few thousand outputs before the set-up and spreading amortise; at 1e7 it jumps from 183x
  to 581x.
- Band lengths at the largest L: 1024 / 4096 / 8192 units of t, holding 1578 / 7807 / 18618 zeros.
- Memory: the Python resident set reached 20–154 MB.

### 5.3 Grid density against missed gaps (COMPUTED, Arb's isolated zeros, rigorous)

Missed gaps are those holding no grid point with |Z| > (3/5)t^{-3/4} + 2err + hw:

| t (zeros, smallest unfolded gap) | 1 sample / Δ | 2Δ | 4Δ | 8Δ |
|---|---|---|---|---|
| 1e5 (1577, 0.105) | 0.19% (5.2 samples per zero) | 1.2% (2.6) | 8.6% (1.3) | 37% (0.65) |
| 1e6 (7806, 0.040) | 0.42% (4.2) | 2.6% (2.1) | 15% (1.05) | 48% (0.52) |
| 1e7 (18617, 0.022) | 0.64% (3.5) | 4.1% (1.8) | 22% (0.88) | 56% (0.44) |

The GUE model 0.27/s³ predicts 0.19% / 0.36% / 0.62% in the first column. It is used in the projections.

### 5.4 Conversion of Python timings to kernel time

- **(κ_A) The lead's prescription.** Python naive per sample near 1e4 is 254 µs (MEASURED, N = 39). The kernel takes
  0.063 s per zero (read-back §6.2). So κ_A = 248.
  - Applied to the measured Python per-zero costs at the full Δ = 1/8 grid, the kernel would take
    11.1 / 10.4 / 9.4 ms per zero for D2 and 64 ms for D1, against naive 176 / 511 / 1563 ms, at 1e5 / 1e6 / 1e7.
  - κ_A folds the kernel's per-sample fixed overhead into every Python microsecond, so it **over-states** both the
    amortised costs and the naive costs at large N, the latter by about 3x at 1e7 against the measured split.
- **(κ_B) Per-term calibration.** ladder-costing measured the in-situ kernel term cost at 418 µs. Over Python's
  6.7 µs per term that gives κ_B = 62. D2 then comes to 2.8 / 2.6 / 2.4 ms per zero, excluding the per-sample
  overhead. Using the micro-component figure of 160 µs instead gives κ_B = 24 and 1.07 / 1.00 / 0.91 ms per zero.
- **The op-count model of §6.1 is the one used for the verdicts.** It lands between κ_A and κ_B.

---

## 6. Kernel projections and feasibility per target

### 6.1 Unit costs

| Quantity | Value | Label |
|---|---|---|
| Nat op on ~128-bit numbers | 1.5 µs | MEASURED (ArbEconomics_Micro) |
| Current RS5 lane, per sample | **0.014 s fixed + 418 µs × N** (import 1.9–2.5 s per chunk, excluded) | **MEASURED** (ladder-costing; three heights, residuals < 0.004 s) |
| (first draft, superseded) | 0.057 s fixed (inferred from 0.063 s/zero at 1e4) + 160 µs/term (sum of the micro components log 17 + sqrt 26 + trig 107 + loop 2.5 µs) | superseded |
| Complex fixed-point butterfly on a tree, c_bf | 40 µs | ESTIMATE (12 Nat ops × 1.5 µs × 1.5 for signs, plus ~13 µs structure). The 2.6x in-situ/micro ratio seen for terms suggests up to ~104 µs. |
| Spreading contribution c_sp; exp series c_exp; deconvolution c_dec | 15 / 110 / 10 µs | ESTIMATE, same caveat |
| Amortised set-up term (ArbEcon at T0) | 418 µs | MEASURED in-situ term cost, reused |
| Lean per-selected-sample checker c_s | 1 ms | ESTIMATE. Pessimistic variant: 14 ms = today's measured fixed part. |
| Rescue | 2 naive samples per missed gap; miss rate 0.27/s³ | COMPUTED model, validated in §5.3 |
| Storage | 490 B source + 4.2 KB olean per sample | MEASURED (`RS5_Band_T10000_C0`: 485 B and 4125 B; ladder-costing: ~490 B and ~4.2 KB) |

### 6.2 Per zero (ESTIMATE; the samples-per-zero value s is optimised per height)

| t | N | Current lane | Lean naive (c_s instead of the fixed part) | D1 | D2 | D2 speedup |
|---|---:|---:|---:|---:|---:|---:|
| 1e4 | 39 | 30.4 ms | 17.4 | 7.4 | 2.9 | 11x |
| 1e5 | 126 | 66.9 | 53.9 | 11.1 | 3.7 | 18x |
| 1e6 | 398 | 181 | 168 | 16.8 | 5.0 | 37x |
| 1e7 | 1261 | 543 | 530 | 25.3 | 6.6 | 83x |
| 1e9 | 12615 | 5306 | 5293 | 49.1 | 14.7 (3.3 of it rescue) | 361x |
| 1e13 | 1.26e6 | 5.3e5 | 5.3e5 | 382 (L = 2^20) | 325 (L = 2^20; 285 of it rescue) | ~1600x |

- With the measured split, almost all of the gain at every height is amortisation. Removing the per-sample fixed
  overhead is worth only 1.2x at 1e5, against the first draft's 2–3x.
- At 1e9 and above, the naive per-sample rescue dominates D2. A Gaussian-sinc interpolation stage (Booker–Platt,
  milestone M8) brings rescues to about 2 ms each. D2 then costs **2.7 ms per zero at 1e9 and 6.1 ms per zero at
  1e13**.
- Check against ladder-costing's measured 1e6 chunk (30.43 s user, 157 samples, 2.4 s import): 0.179 s per sample.
  The model gives 0.014 + 398 × 418 µs = 0.180 s.

### 6.3 Totals: line samples, kernel CPU (ESTIMATE, `projections.json`)

| Segment | Current lane | D1 | D2 | D2 with interpolation rescue | Storage: current (source + olean) | Storage: D2 |
|---|---|---|---|---|---|---|
| [11004, 1e6] | 2.25e5 s (63 CPU-h) | 2.6e4 s | **7.7e3 s (2.1 CPU-h)** | — | 0.85 + 7.2 GB | 0.08 GB |
| [1e6, 1e9] | 1.03e10 s (325 CPU-yr) | 1.24e8 s (3.9 yr) | **3.46e7 s (1.1 CPU-yr ≈ 2 weeks on 32 cores)** | 7.4e6 s (86 CPU-days) | 1.4 TB + 11.7 TB | 19 GB (rescue chunks) |
| [1e9, 1e13] | 1.5e16 s (4.9e8 CPU-yr) | 1.5e13 s | 8.8e12–2.3e13 s (2.8e5–7.2e5 CPU-yr) | ~2.2e11 s (~6.8e3 CPU-yr) | 2e8 GB | 2.4e5 GB |

Sensitivity of D2 on [1e6, 1e9]:

| Change | Kernel CPU |
|---|---|
| none | 3.46e7 s |
| butterfly cost ×2 | 4.9e7 s |
| c_s = 5 ms | 4.7e7 s |
| c_s = today's 14 ms | 7.5e7 s (2.4 CPU-yr) |
| **all amortised unit costs ×2.6, the in-situ/micro ratio seen for terms** | **6.4e7 s (2.0 CPU-yr)** |

The first draft's results, on the inferred split, were 2.65e7 s for [1e6, 1e9] and 129 CPU-years for the current lane.
The verdicts do not change.

### 6.4 Edges, the other cost centre (ESTIMATE from MEASURED 69 s at T = 11004, linear in T)

The Turing band needs 2 edges and 2 slabs. The edges use Euler–Maclaurin with cut N ≈ 0.3T, so their cost is linear
in T, not in √T:
- about 6.3e3 s per edge at 10^6;
- about **6.3e6 s (73 CPU-days) per edge at 10^9**, parallel over the edge pieces.

This design does not shrink the edges. It makes them affordable only if each ladder rung is ONE wide band. The
sharp-π pins have a fixed slack of about 4 rad (K6a) and lose 2(π − π_lo)N, so with `Real.pi_gt_d20` a band of 10^9
zeros fits the pin. Two things remain unverified:
- whether the vertical-edge argument brackets (L1, H1 at σ = 2; the Gamma terms) stay within budget over a 10^9-unit
  height range;
- the edge cost itself, which the costing agent owns.

Replacing the EM edges needs either an off-line Riemann–Siegel remainder or Turing's ∫S method (Trudgian 2011). Both
are major formalisations, out of scope here, and flagged.

### 6.5 Verdicts

- **10^6 (1.747e6 zeros): feasible now.** On the current lane it is about 63 CPU-hours of line certificates and 8 GB
  of artefacts. Amortised, it is about 2 CPU-hours and under 0.1 GB. The remaining cost is the edges at about
  6.3e3 s each plus read-back overhead. Nothing structural is missing.
- **10^9 (2.847e9 zeros): infeasible on the current lane**, at 325 CPU-years and 13 TB. **Feasible amortised**: about
  1.1 CPU-years, or about 2 weeks on this 32-core host; up to about 2 CPU-years if all amortised unit costs carry the
  2.6x in-situ factor; about 86 CPU-days with M8 interpolation; 19 GB. Plus about 2 × 73 CPU-days of edges if each
  rung is one band. Conditions:
  - M0 confirms the butterfly cost is at most about 100 µs and L = 2^16 trees fit in kernel memory and recursion depth;
  - one-band rungs pass the Turing pins.
- **10^13 (4.31e13 zeros): infeasible in the kernel by any route found.** The cheapest projection, about 6.8e3
  CPU-years, is about 8x the largest rigorous computation done to date (Platt–Trudgian, ~856 core-years natively, to
  height 3e12). The FFT floor alone, about 4.3e13 × 3 ms, is about 4e3 CPU-years. Only the charter's sibling island
  remains:
  - (i) **the same verified Lean evaluator, run by `native_decide`.** The soundness proof is unchanged. The trust adds
    the axiom `Lean.ofReduceBool`, so the Lean compiler, the C compiler, GMP and the hardware are trusted. ESTIMATE
    100–300x faster than the kernel, so 20–70 CPU-years with interpolation.
  - (ii) **an external Arb/C computation** with Platt–Trudgian-class trust (code, Arb, compiler, hardware), entering
    Lean as a hypothesis. Thousands of core-years.

  Either way the 10^13 statement would be a flagged, non-kernel result. The registered statement is at height 10^13,
  per the D1 charter correction.

---

## 7. Lean implementation plan

New modules sit beside the RS lane, append-only, with no edits to existing files. Effort is in agent-weeks (ESTIMATE),
assuming the RS lane's conventions: raw recursors, Nat-direct primitives, unrolled per-config kernels.

| Milestone | Content | Lemmas | Effort |
|---|---|---|---|
| **M0** micro-benchmark | `Amort/Micro.lean`: a tree FFT of 2^10, 2^13 and 2^16 fixed-point butterflies under `decide +kernel`, timed with the profiler. Measure kernel memory and the recursion-depth limit. Compare sign-magnitude and offset-binary encodings. **Gate for everything below.** | none | 0.5 |
| M1 exact FFT | `Amort/DFT.lean`: `dft` spec on `Fin (2^ℓ) → ℂ`; Cooley–Tukey split; perfect-tree layout; `fftTree_exact` | `Complex.isPrimitiveRoot_exp`, `IsPrimitiveRoot.pow_eq_one`, `Finset.sum_comm`, `Fin` sum splitting | 1.5 |
| M2 fixed-point FFT | `Amort/FxpFFT.lean`: the Nat evaluator; `fftTree_err` with the global E_s recursion | ArbEcon `shr_bounds`-style floor lemmas | 1 |
| M3 Taylor-NUFFT spreading | `Amort/TaylorGrid.lean`: buckets, moments, Horner; `tgrid_sound` | `Complex.exp_bound'`, `Finset.sum_fiberwise_of_maps_to` | 1 |
| M4 RS6 oracle checker | `RS6_Eval.lean`, `RS6_Sound.lean`: RS4 `Checks` over a supplied `St`; `check6_sound` by generalising `RS4_Sound` over `Inv` | RS4_Sound (12 `dstate` sites), `RSInt.rs_Z_C0'` | 1 |
| M5 first band, end to end | `Amort/Band.lean`: certificate-free assembly (phase chirp, C0 gate, count) and `bandZeros_of_amort : bandA cfg = true → BandZeros lo hi K`. **First target band: [11004, ~13000]**, glued to H11K (≈ 2.5e3 zeros, N = 41–45). Kernel A/B against RS5 chunks on the same band; axiom guard. | `BandZeros.glue`, `H11K.stmt_of_validS` | 1.5 |
| M6 Gaussian spreading | `Amort/Gauss.lean`: the identity from `Complex.tsum_exp_neg_quadratic`; aliasing and truncation tails; new `Amort/ExpEval.lean` exp-series evaluator | `Complex.tsum_exp_neg_quadratic`, `tsum_geometric_of_lt_one`, `Real.exp_bound`, `Real.pi_gt_d20`, `Real.pi_lt_d20` | 2–3 |
| M7 generator and judge | Untrusted emitter (band planner, rescue splitter, Turing pins); a `[compose]` judge plan, since a band module carries no certificate import | — | 1 |
| M8 interpolation (optional, for 10^9) | Gaussian-sinc interpolation at arbitrary t from the grid, so rescues cost about 2 ms instead of a naive sample | Poisson summation again (`Real.tsum_eq_tsum_fourierIntegral`) | 2 |
| M9 scale | 10^5 segment, then 10^6 (compute) | — | compute |

Total: about 10–13 agent-weeks to M7. A first kernel band (M0–M5, with the Taylor spreading) takes about 6–7 weeks.

**Risks**
- R1. Kernel memory and recursion depth on 2^16-leaf trees, and whnf-cache retention of FFT stages. M0 measures this.
  Today's ~160-sample RS5 chunks already peak at 7.8–10.8 GB RSS (MEASURED by ladder-costing; 5.7 GB baseline).
  Mitigation: a four-step FFT split across several `decide`s, which reintroduces intermediate literals of about 2 MB
  per stage.
- R2. Butterfly cost above the 40 µs estimate. Linear in the projections: 2x gives 4.9e7 s for [1e6, 1e9], and
  2.6x on every amortised unit cost gives 6.4e7 s.
- R3. Today's per-sample fixed overhead, measured at 14 ms. If the RS6 assembly inherits it, [1e6, 1e9] rises to
  ~2.4 CPU-years. Mitigation: certificate-free Nat-direct assembly with the C0 gate (§4.5).
- R4. Lehmer-grade pairs. They are rescued by RS5 sharp samples, which can still refuse at the 1/64 mesh. The response
  is a finer local mesh, never a false theorem.
- R5. Turing-pin and argument-bracket budget for very wide bands, and the edge cost linear in T (§6.4).
- R6. Comparator replay: a judge re-runs every `decide`, roughly doubling compute. Compositional judging needs the band
  modules to be certificate-free implications, which they are by design.
- R7. Fixed-point sign encoding. Int is 21x slower (MEASURED), so the encoding must be Nat-only. M0 picks it.

---

## 8. What this establishes, and what it does not

**Established (COMPUTED, untrusted):**
- Both amortised evaluators are correct to within their a-priori bounds at 1e5–1e7 against Arb.
- The assembled Z_main agrees with Arb's Z within the RS bound.
- Measured Python speedups per output of 14–99x (D1) and 74–586x (D2), growing with N.
- The certificate-free count matches Arb's zero counts up to deficits that the GUE model predicts.

**Not established:**
- Any Lean code, any kernel timing of the new pieces, or kernel memory behaviour. Every kernel number for the NUFFT is
  an ESTIMATE until M0.
- The edge costs at 10^9, extrapolated linearly from a single 11004 measurement.
- Anything about RH.

conjecture1_proved = False.

# MQ-1 / M0b: Telperion-style adversarial search for Dirichlet polynomials with many large values (2026-10-18)

conjecture1_proved = False. Nothing in this memo is progress on RH. This track is CALIBRATION / EXPLORATION ONLY
(KT-MQ1 v2 section E); it scores nothing and is UNREVIEWED until bb (the Riemann Auditor) records it. All work is AI
work. Labels on every claim: COMPUTED (float64; grid, seeds and N stated) / PROVED / CITED-READ / FROM MEMORY.
Nothing here is a counterexample to anything: every number below is a finite-N count at N <= 8192.

Revision v2 (2026-10-18), after bb's review [auditor's tree]/review_mq1/M0b/REVIEW_M0b.md (md5 8276d652; AI review, not an
operator read-back) of v1 (md5 321b2a79; pre-edit copy out/evolve_pre_v2.md): M0b-B1 (section 4's structural reading
rested on seed-0 rows; now all seeds are quoted and the reading is restated), M0b-B2 (the remark linking the champions
to M1's statement is removed: the champions, at ~6 N^{2-2 sigma}, lie outside the scope of M1's (E*), which concerns
sets with N^{3-3 sigma} <= |W| <= MVT size inside M1's window, and B, D lie outside that window; their energy is
neither evidence for nor tension with it), W1 (B is just above 9/13), W2 (the "to two decimals" check in section 1 was
an identity; restated as its content). No computation changed; no number of record changed.

Inputs read: mq1/PLAN.md Addendum 1 (KT-MQ1 v2 sections A, B, C, E); lv1/L1/largevalues.md
(recorded; sections 1, 3, 4, in particular 4.1 blocks, 4.2 finite-N tails, 4.4 "no example in the gap"); L1's
generator lv1/L1/out/lv_examples.py (via M0's read-only copy lv_examples_l1copy.py, md5 1403c6d2);
M0's library mq1/M0/out/m0_lib.py (md5 7fa8c0f2; point families, dual_coeffs, all_tests), imported, not
duplicated; Telperion's evolve package telperion/src/telperion/evolve/ (config.py, genome.py,
fitness.py, loop.py, archive.py, measure.py, mutate.py, kernel.py; read-only, nothing committed).

----------------------------------------------------------------------------------------------------------------------
## 0. What was adapted from Telperion, and what the search is

Telperion's evolve loop is: a frozen genome (genome.py), a total evaluate_genome called once per genome per event, a
MAP-Elites archive keyed by a behaviour cell with one best payload per cell (archive.py), islands with tournament-3
selection, top-2 elitism and elite migration of the global best into every island each generation (loop.py), and
structured mutators with an optional LLM mutator (mutate.py; not used here, no Ollama). fitness.py's shape
(DISPROVEN << shape-fails << CERTIFIES - complexity) and kernel.py (Lean tier) do not apply: nothing here certifies.
I kept the loop, archive and genome pattern and replaced the payload:

Genome = a coefficient rule for b_n on N < n <= 2N, |b_n| <= 1: a structured family with parameters and a seed, or a
free complex vector. Families (lv_evolve.py build()):
  blocks   GM footnote 1 / TTY Lemma 29: J = N^{1-s_d} blocks, block j carries n^{-i t_j}; t_j in AP (with jitter),
           uniform, or clustered; optional half-filling; centres confined to [0, tscale T].
  polyn    b_n = e(alpha n + beta n^2 + gamma n^3) (quadratic / cubic phases in n; mutation can snap to rationals).
  polylog  b_n = exp(i(beta log^2 n + gamma log^3 n)), beta = +-N^{eb}, gamma = +-N^{eg} or 0 (chirps in log n).
  char     chi mod a prime q ~ N^{q_exp}, chi = e(k ind_g / (q-1)) with k = (q-1)/kdiv (kdiv = 2: Legendre).
  mult     completely multiplicative, f(p) in {0, +-1, +-i, e(+-1/3)} prescribed for p <= 23, f(p) for p > 23 by rule
           (1; -1 Liouville-like; 0 above y = N^{y_exp}, smooth supports; random signs), optional squarefree (Moebius-like).
  apsupp   indicator of a random set of r residue classes mod q ~ N^{q_exp}.
  dual     M0's dual construction b = conj(R_{W0})/|R_{W0}| for a prescribed W0 from M0's point families (random,
           AP, AP with real step d, GM clusters with random / AP centres, Bohr set in k primes), |W0| = N^{m_exp}.
  free     an arbitrary vector; random restarts (signs / phases / sparse phases).
Mutators: family parameter jitter (temperature per island), re-seed, random restart, crossover (convex combination,
pointwise product = twisting, splice in n; the child is a free vector), and the ADVERSARIAL step
     b <- Proj_{|b|<=1} ( b + eta sum_{t in S} w_t u_t n^{-it} ),   u_t = D(t)/|D(t)|,
with S = the current large-value set W plus up to max(8, |W|) near-misses (theta = 0.6, weight 2), eta = r/sqrt|S|,
r in {0.1, 0.3, 1, 3}, projection = clip to the unit disc or unimodular. This is gradient ascent of sum_{t in S}|D(t)|
in conj(b_n) (M0's dual_coeffs is the one-shot version with u = 1); it is what an adversary with the coefficients in
hand would do, and it is coefficient-agnostic in the sense of section C: it only uses the frequencies log n.

Evaluation. T = N^tau, V = N^sigma. |D| on the grid t = k/4 in [0, T] (L1's DELTA; 36 samples per shortest period of
D(t) e^{-it log N}), W = greedy left-to-right maximal 1-separated subset of {|D| >= V} (L1's greedy_separated), c = |W|;
c' = the same on the shifted grid k/4 + 1/8; m = min(c, c'). Fitness = log m / log N - MVTexp(sigma, tau) -
0.5 |log((c+1)/(c'+1))| / log N, MVTexp = max(2 - 2 sigma, 1 + tau - 2 sigma) (TTY Theorem 31, CITED-READ via L1).
The archive cell is (family, support-fraction bin). Counts at all of sigma in {0.60, ..., 0.80} are recorded per
evaluation. Reported ratios: xMont = m / N^{2-2 sigma}, MVTfrac = m / (T N^{1-2 sigma}).

Targets. A = (0.69, 1.30): KT-MQ1 v2 section A's window, sigma just below 9/13 = 0.6923, tau just above 2 - sigma =
1.31 and ~17/13 = 1.3077. B = (0.70, 1.30): sigma just ABOVE 9/13, section A's companion region (the estimate needed
above 9/13 to keep the curve below the target), same tau. At these sigma MVTexp = 1 + tau - 2 sigma = 0.92 / 0.90,
Montgomery 0.62 / 0.60. Controls: C = (0.70, 1.00) (tau <= 1: Montgomery's bound IS the MVT, PROVED; here the adversary can only
tune the constant) and D = (0.75, 1.50) (GM's range; MVTexp 1.0, GM (16) gives 0.90, Montgomery 0.5).
N = 1024 (seeds 0, 1, 2; 6 min each), 2048 (seeds 0, 1; 15 min), 4096 (seed 0; 40 min); after bb's note (>= 3 octaves
at fixed (sigma, tau)) also N = 512 (seeds 0, 1, 2; 3 min; all four targets) and N = 8192 (seed 0; 45 min for A, B;
10 min for C; not D). 3 islands x 12; one evaluation (both grids) takes 0.04 / 0.13 / 0.5 / 2.5 s at N = 1024 / 2048
/ 4096 / 8192, tau = 1.3 (2.1 s at D, N = 4096), so the generation counts differ: 330-380 at N = 512, 230-340 at 1024,
190-400 at 2048, 140-400 at 4096 (D: 39), but only 41-43 at N = 8192 (1117-1146 evaluations): the N = 8192 champions
are budget-limited and are read as lower bounds on what the adversary reaches, not as a trend. Drivers run_all.py /
run_extra.py, 6 workers, BLAS pinned (verified with ps -M: 1 thread per worker). Python 3.9.6, numpy 1.23.5,
/usr/bin/python3. No Lean, no git. Timeline 17:46-19:32 EDT (searches), 20:11-20:16 (validation, chirp check).

Scripts (mq1/M0b/out/): lv_evolve.py (search), run_all.py (driver), lv_validate.py (recounts on grid 1/4,
shifted, refined 1/8; L1 baselines; N-transfer of parametric champions to N' in {1024, 2048, 4096, 8192}; M0.all_tests
on champion / blocks / random W), chirp_check.py (the polylog family alone), summarize.py (tables). Outputs: runs/
(every evaluation as JSONL, champions as JSON + .npy), validate.jsonl, summary.out, chirp_check.out. md5s in section 7.

All values below are quoted from the saved files of record: runs/<tag>_N<N>_s<seed>_champ.json (39 champions,
concatenation md5 22935c9b), summary.out (e90e0c1a; sections A-E), validate.jsonl (0757fe8a; 1593 rows),
chirp_check.out (2382683c). "xMont" = count / N^{2-2 sigma}; "MVTfrac" = count / (T N^{1-2 sigma}); "exp" = log count /
log N at that single N (a finite-N number, NOT an asymptotic exponent); "slope" = least-squares slope of log(count)
against log N over the N listed (max over seeds), stated wherever used. Every count is the search-grid count c4; the
shifted-grid and refined-grid recounts c4s, c8 (validate.jsonl) agree with c4 to within 0-6 points on every champion
(e.g. A N = 4096: 1150 / 1151 / 1154; B N = 8192: 1276 / 1276 / 1282), so nothing below is a grid artefact.

----------------------------------------------------------------------------------------------------------------------
## 1. Headline (COMPUTED, N = 512 to 8192, four octaves at each fixed (sigma, tau))

The adversary never leaves the Montgomery scale. At every target and every N the champion is a free vector reached
through the alternating-projection step (and crossovers of such vectors), and its count is a bounded multiple of
N^{2-2 sigma}: xMont between 5.4 and 6.9 in all 39 runs (summary.out section A). The same multiple appears at the
tau = 1 control, where the MVT bound equals Montgomery's and is a theorem (Lemma 29 / Theorem 31 via L1), so the
factor ~6 is the constant the adversary can tune at these N, not a tau-effect:

  target     N:   512 (3 seeds)      1024 (3 seeds)      2048 (2 seeds)      4096        8192     MVTfrac 512 -> 8192
  A (.69,1.3)   5.71 6.19 6.15      6.50 6.26 6.28      6.27 5.90          6.62        5.37      0.88-0.95 -> 0.36
  B (.70,1.3)   6.44 6.16 5.85      5.84 6.06 6.44      6.39 6.02          6.43        5.73      0.90-0.99 -> 0.38
  C (.70,1.0)   6.16 5.97 5.99      6.78 5.94 6.44      6.24 5.66          6.20        5.90      (= xMont: T = N)
  D (.75,1.5)   6.23 5.83 6.89      6.38 6.16 6.94      6.12 6.34          6.16        -         0.26-0.31 -> 0.10
  (counts: A 273-296 / 460-478 / 668-708 / 1150 / 1433; B 247-272 / 374-412 / 584-620 / 945 / 1276; C 252-260 /
   380-434 / 549-605 / 912 / 1315; D 132-156 / 197-222 / 277-287 / 396.)

Seed spread at fixed N is 3-10 % (three seeds at 512 and 1024, two at 2048; these are 2-3-sample spreads, read as
indicative). The dip to 5.4-5.9 at N = 8192 coincides with the 41-43-generation budget there (section 0) and is not
read as a decline. Because xMont is flat, MVTfrac falls like N^{1-tau} (0.95 -> 0.36 at A, 0.99 -> 0.38 at B,
0.31 -> 0.10 at D): the adversary does not track the mean-value bound at all once tau > 1.

In the exponent language of the task: log count / log N at the window is 0.90-0.91 (N = 512), 0.885-0.89 (1024),
0.85-0.86 (2048), 0.847 (4096), 0.807 (8192) for A, against MVTexp 0.92 and Montgomery 0.62. Since log count / log N
= (2 - 2 sigma) + log(xMont)/log N identically, the content of these numbers is the table above: xMont ~ 6 at every N,
so the finite-N "exponent" exceeds 2 - 2 sigma by the logarithm of a constant that does not grow with N (0.28 at
N = 512 down to 0.19 at 8192, i.e. like 1/log N), not by a delta that persists.
Nothing enters the open gap in the sense of the task (|W| > N^{2-2 sigma+delta} with delta stable in N): no run, no
family, no N. The lower-bound side is where every example sits; the MVT side stays unwitnessed, exactly as L1 4.4.

## 2. Families (COMPUTED; summary.out section B for N = 1024-4096; champ.json family_bests for 512 and 8192)

  xMont, best over seeds, at A (sigma .69, tau 1.3):   N = 512    1024    2048    4096    8192
    free (AP step / crossover)                          6.19    6.50    6.27    6.62    5.37
    polylog (log-chirp; section 3)                      4.81    4.94    4.41    3.57    4.68
    blocks (GM footnote 1, AP centres with jitter)      4.52    4.49    4.43    4.35    4.37
    dual (M0's prescribed-W0 construction)              3.62    3.36    3.50    2.76    3.40
    mult / char / apsupp / polyn                        <= 0.65 / 0.29 / 0.21 / 2.08 at 1024, all falling with N
  B behaves the same (free 5.7-6.4, blocks 4.1-4.6, polylog 4.8-4.9 at N <= 2048, dual 2.9-3.5); C the same except
  that the chirp is dead at tau = 1 (section 3); D: free 6.2-6.9, blocks 4.5-4.6, polylog 4.1-4.8 at N <= 2048.

Blocks: the search's own best blocks (AP centres, jitter 0.2-0.97, tscale 1) rebuilt at N' = 1024..8192 with the same
parameters (validate.jsonl kind transfer; summary.out section D) stay at 4.0-4.5 x N'^{2-2 sigma} at all four N' and
all four targets, slope 0.57-0.64 at A (least squares over N' = 1024, 2048, 4096, 8192; 2 - 2 sigma = 0.62). This is
L1 4.1 again (blocks are Montgomery-extremal and flat in tau) with a better constant than L1's unjittered AP centres
(L1 baseline blocks_AP@0.69 at N = 512: 0.73x; blocks_AP@0.75: 3.95x; validate.jsonl kind baseline).
Characters: the L1 baselines complexchar_q~N / legendre_q~N give 0.01-0.17x and shrink with N (A: 25 -> 8 counts from
N = 4096 to 8192 while N^{2-2 sigma} grows 174 -> 267); their value tail is exponential, as L1 4.2 found: log p(x)
against x has R^2 0.979-0.998 versus 0.904-0.974 against x^2, slopes -1.4 to -1.8 (validate.jsonl tail_exp_R2 /
tail_gauss_R2, every complexchar row with N >= 2048). The search's char family never exceeded 0.29x. The finite-N
tail of L1 4.2 is reproduced and is nowhere near the Montgomery scale at these thresholds.
Random signs (the Gaussian baseline, three draws per run alongside every champion): 0-3 counts in all 117 draws
(values 0, 2, 3 occur); the Gaussian-model expectation T exp(-N^{2 sigma-1}) is 7.5e-2 (A, N = 512) down to
5.7e-9 (A, 8192) and 1.3e-11 (B, 8192). The threshold in rms units is N^{sigma-1/2} = 3.27 / 3.73 / 4.26 / 4.86 / 5.54
(A, N = 512..8192), 3.48-6.08 (B, C), 4.76-8.01 (D); for the champions V/rms, with rms = sqrt(sum |b_n|^2), equals
these to within 0.04 (their coefficients are essentially unimodular).
polyn (polynomial phases in n), apsupp (residue-class supports), mult (multiplicative with prescribed small-prime
values, smooth supports, Liouville / Moebius-like): all at or below 0.65x by N = 1024 and falling; polyn's 2.08x at
A, N = 1024 (153 +- 59 over seeds) is gone by N = 2048 (4) and 4096 (0).

## 3. The log-chirp family, an unplanned find, checked on its own (COMPUTED; chirp_check.out)

The search's second-best family at every window run was polylog with eg = 0 (no cubic term): b_n = exp(-i beta
log^2 n) = n^{-i beta log n}, |beta| ~ N^{0.85-0.86} at N = 1024-4096. Stationary phase (my derivation, not a citation;
docstring of chirp_check.py): phi(n) = t log n - beta log^2 n is stationary at n* with t = 2 beta log n*, phi''(n*) =
-2 beta / n*^2, so |D(t)| ~ n* sqrt(pi / beta) on the t-interval [2 beta log N, 2 beta log 2N] of length 2 beta log 2,
provided T >= 2 beta log 2N; |D| >= N^sigma needs n* >= N^sigma sqrt(beta/pi), giving count(beta) ~ beta log(4 pi
N^{2-2 sigma} / beta), maximal at beta = 4 pi N^{2-2 sigma}/e with count (4 pi/e) N^{2-2 sigma} = 4.62 N^{2-2 sigma}.
The scan (chirp_check.out; beta = f x 4 pi N^{2-2 sigma}, f in {0.1, ..., 1}; N = 1024, 2048, 4096, 8192; tau = 1.0,
1.3, 1.5; sigma = 0.69, 0.70) finds the maximum at f = 0.37 (= 1/e) every time, with count / N^{2-2 sigma} = 4.72,
4.74, 4.74, 4.67 (A, N = 1024..8192) and 4.75, 4.81, 4.68, 4.67 (B), within 3 % of the heuristic at f >= 0.3, identical
at tau = 1.3 and 1.5 (T enters only through T >= 2 beta log 2N), and zero at tau = 1.0 for f >= 0.2 because then T <
2 beta log 2N. So the chirp is a second Montgomery-scale witness, like the blocks (constant 4.6-4.8 against the
blocks' 4.0-4.5), flat in tau, and nothing more; the search's polylog "decline" with N in section 2 (4.94 -> 3.57 at
A) is the parametrisation |beta| = N^{eb} with eb ~ 0.85 fixed by the small-N runs while the optimum scales as
N^{2-2 sigma} = N^{0.62}: the N = 8192 run, given its own search, found eb = 0.77 (plus a small cubic term) at 4.68x,
and the transfer table (summary.out D) shows the eb ~ 0.85 chirps falling to 2.6-3.4x at N' = 8192 while the
N = 8192 chirp rises from 3.67x (N' = 1024) to 4.68x (8192), both as the scaling predicts. Its large-value set is a
single run of consecutive grid points (|D| ~ V along the whole interval), i.e. the most structured, highest-energy
set possible, at Montgomery size.

## 4. The free champions: value profile and structure (COMPUTED; validate.jsonl kinds champion, structure)

Value profile. The champion's count as a function of the threshold (count_profile at sigma = 0.60, 0.65, 0.69, 0.70,
0.72, 0.75, 0.80) has a cliff at the target: A, N = 4096: 1427, 1401, 1150, 489, 36, 0, 0; A, N = 8192: 1924, 1904,
1433, 883, 359, 4, 0; B, N = 4096: 1443, 1223, 1044, 945, 140, 0, 0; D, N = 4096: 3149, 582, 493, 487, 473, 396, 0.
The adversary parks |D| just above V on W and nowhere much higher (max |D| / V = 1.12-1.83 over the 39 champions), so
W is a designed set, not a tail of a value distribution; accordingly neither tail model fits the champions (R^2
0.61-0.85 exponential, 0.68-0.94 Gaussian, with the Gaussian the less bad in 35 of 39 runs), and the L1-4.2 exponential-tail reading does not apply to
them. The relevant comparison for them is the one in section 1: the same constant at tau = 1, where the bound is a
theorem.

Structure, raw values, ALL seeds (M0.all_tests; summary.out section E; champion W against the search's best blocks W
of the same run; three numbers per set: E/|W|^3, Bragg peak height / |W|^2, rank-1 GAP cover ratio = size of the
smallest AP containing 90 % of W divided by |W|; no z-scores: I ran no null, and M0's calibration.md 82600a4a reports
that the random point set is the wrong reference for these sets because they come in runs, so raw numbers only).
  A 512   s0 champion 0.36, 0.86, 4.41 | blocks 0.77, 0.88, 5.52      s1 champion 0.57, 0.50, 2.14 | blocks 1.00, 0.56, 3.15
          s2 champion 1.21, 0.74, 1.43 | blocks 0.35, 0.40, 3.54
  A 1024  s0 champion 1.22, 0.94, 1.19 | blocks 0.70, 0.42, 5.97      s1 champion 0.34, 0.60, 15.4 | blocks 0.38, 0.63, 21.8
          s2 champion 0.45, 0.34, 4.92 | blocks 0.31, 0.55, 20.8
  A 2048  s0 champion 1.37, 0.97, 1.39 | blocks 0.33, 0.52, 18.3      s1 champion 0.72, 0.98, 12.3 (rank-2 GAP 1.88) | blocks 0.38, 0.61, 35.3
  A 4096  s0 champion 0.94, 0.99, 1.25 | blocks 0.37, 0.55, 30.2
  A 8192  s0 champion 0.19, 0.997, 1.34 | blocks 0.35, 0.46, 23.5
  B 512   s0 1.52, 0.90, 1.14 | 0.72, 0.63, 15.2;  s1 0.81, 0.62, 11.6 | 0.50, 0.74, 12.9;  s2 2.00, 0.93, 1.00 | 1.00, 0.89, 14.9
  B 1024  s0 0.62, 0.73, 9.11 | 0.44, 0.72, 9.81;  s1 0.61, 0.71, 3.14 | 0.29, 0.74, 22.9;  s2 0.17, 0.50, 3.81 | 0.72, 0.56, 6.37
  B 2048  s0 1.00, 0.98, 1.52 | 0.44, 0.97, 20.6;  s1 0.43, 0.76, 4.99 | 0.58, 0.75, 19.0
  B 4096  s0 0.32, 0.82, 34.2 | 0.22, 0.57, 35.7;   B 8192 s0 0.13, 0.38, 80.9 | 0.26, 0.45, 118
  C (tau = 1): champions 0.34-1.52, peak 0.02-0.49, GAP 1.11-4.49 (Bragg fraction 0 at 512 s2 and 1024 s0: one
          contiguous run, e.g. 434 of T = 1024 unit cells); blocks 0.40-0.86, 0.14-0.71, 1.86-5.78.
  D: champions 0.21-1.04, peak 0.80-0.999, GAP 1.02-259 (near-AP at 512 s2 and 1024 s2: GAP 1.02, 1.05; cluster-like
          GAP 7-259 in the other 7); blocks 0.28-0.81, 0.83-0.99, 8.8-357.
Reading. The adversary reaches Montgomery scale with several set shapes. At A, 5 of the 10 champions are near-APs
(rank-1 GAP <= 1.43 with peak height >= 0.74: seed 0 at N = 1024, 2048, 4096, 8192 and 512 s2), the other 5 are not
(GAP 2.1-15.4, peak 0.34-0.98; 2048 s1 is two-AP-like, rank-2 GAP 1.88); at 1024 s1 the champion does not separate
from blocks on either test (15.4 vs 21.8; 0.60 vs 0.63) and at 1024 s2 the peak height is lower than the blocks' (0.34
vs 0.55). B is mixed the same way (near-AP at 512 s0, 512 s2, 2048 s0; blocks-like at 4096 and 8192); D is mostly
cluster-like with two near-APs; C's champions are intervals or near-intervals. All of these are run-structured sets,
and all of them are Montgomery-size (xMont 5.4-6.9, section 1), with the same xMont for the near-AP and the
blocks-like champions. For calibration (KT-MQ1 v2 section E): M0's GAP-cover and Bragg-height tests separate the
near-AP champions from the blocks sets (GAP 1.0-1.5 against 5.5-36; peak 0.86-0.997 against 0.40-0.97) and do not
separate the other champions from blocks; the seed-to-seed variation of the champion's shape at fixed (target, N) is
larger than the variation of its count (section 1), so shape is not what the fitness selects at these N.

## 5. bb's finite-N standard, item by item

  N-scaling >= 3 octaves at fixed (sigma, tau): 512 -> 8192 (4 octaves) at A, B, C; 512 -> 4096 (3) at D; xMont flat
    (section 1), blocks transfer flat (section 2), chirp flat (section 3).  Fitted slopes, where given, are least
    squares of log count on log N over the stated N; none is an asymptotic claim.
  Threshold above rms: N^{sigma-1/2} = 3.3-5.5 (A), 3.5-6.1 (B, C), 4.8-8.0 (D); stated per row in validate.jsonl.
  Gaussian baseline alongside: random signs, three draws per run, 0-3 counts; expectation <= 7.5e-2 (section 2).
  Exponential-tail model: fits the character baselines (R^2 0.98-0.998; those sit at <= 0.17x and fall with N); does
    not describe the champions (cliff profile, section 4), whose count is a constant times N^{2-2 sigma} at all N.
  Grid: shifted (1/8 offset) and refined (1/8) recounts agree with the search grid to 0-6 points on every champion.

## 6. What is NOT established

- No claim about LV(sigma, tau), (R1), (R2), Montgomery's conjecture or any exponent follows from these runs: they
  are finite-N counts at N <= 8192 with a search budget; "flat xMont" is an observation about the sets this
  optimiser finds in 3-45 minutes, not a bound. A better adversary could have a larger constant; I did not try
  gradient methods on the count itself, only on sum |D| over S.
- The free champions are N-specific vectors; their N-scaling is across independent searches (different budgets at
  N = 8192), not a transfer of one object. Parametric families (blocks, chirp) were transferred and are flat.
- The chirp derivation in section 3 is a stationary-phase heuristic checked numerically to 3 %, not a proof; its
  constant 4 pi / e is not sharp in any proved sense and the boundary effect at f <= 0.2 (heuristic overestimates by
  30-40 %) is not analysed.
- The structure values in section 4 are raw; no null, no z-scores, no significance claim. M1's target.md was not read.
- The search at N = 8192 ran 41-43 generations against 140-400 elsewhere; its champions are lower bounds.
- Nothing here bears on RH; a zero-density exponent is never N(sigma, T) = 0.

## 7. Files of record (md5 first 8 hex)

  out/lv_evolve.py 6ff33580 (579 lines)   out/run_all.py dc671942   out/run_extra.py a701660a
  out/lv_validate.py 2fb9d7c2 (164)        out/chirp_check.py 8db65bc2   out/summarize.py f4bbb34d
  out/runs/*_s*.jsonl: 226052 evaluation rows (39 runs); out/runs/*_champ.json (39; concatenated md5 22935c9b);
  out/runs/*_champ_b.npy and *_best_<family>_b.npy (the coefficient vectors);  out/runs/run_all.log, run_extra.log
  out/validate.jsonl 0757fe8a (1593 rows)  out/summary.out e90e0c1a (1144 lines)  out/chirp_check.out 2382683c (182)
  Imports (read-only): mq1/M0/out/m0_lib.py 7fa8c0f2, lv_examples_l1copy.py 1403c6d2 (= L1's generator).
  Pre-edit copy of v1: out/evolve_pre_v2.md 321b2a79. bb's review: [auditor's tree]/review_mq1/M0b/REVIEW_M0b.md 8276d652.

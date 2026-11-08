# MQ-1 / M0: calibration of structure tests on large-value sets (lead: Riemann researcher; track M0; 2026-10-18)

Revision v2 (2026-10-18), after bb's review [auditor's tree]/review_mq1/M0/REVIEW_M0.md (md5 09d8f635; AI review, not an
operator read-back) of v1 (md5 4bec0761; pre-edit copy out/calibration_pre_v2.md): binding items M0-B1 (the criterion stated
for the "uninformative" statistics in 2.3 was not met by four of them) and M0-B2 (the self-test values quoted in 1(d) and 2.7
came from a run older than the final library), and notes N1 (a zero-variance null column) and N2 (3-sample sds), all
accepted. No result in sections 2-3 changed; the self-test was rerun against the final library and the analysis rerun with an
absolute floor for the two count statistics (the null2 columns, which the memo quotes, are byte-identical before and after;
only the null1 column of the two count rows changed).

conjecture1_proved = False. Nothing here is progress on RH or on a density exponent. M0 is CALIBRATION ONLY (KT-MQ1 v2,
PLAN.md Addendum 1, section E): it scores nothing, it is removed from the stop rule, and it is UNREVIEWED until bb records it.
All work is AI work. Labels: COMPUTED (float; resolution and seeds stated) / PROVED / CITED-READ / FROM MEMORY.

Everything in this memo is finite-N evidence at N in {512, 1024, 2048, 4096}. No fitted exponent appears anywhere; where an
N-dependence is reported it is the list of four values, one per N, and nothing is read from it asymptotically. No claim for or
against M1's statements (R1)/(R2) is made; the memo says what the tests do on the calibration families and stops there.

Question answered (section E of the kill test): do the structure tests distinguish AP-phased blocks, generic-phase blocks and
random sets at the sizes they occur (N up to a few thousand, sigma in [0.6, 0.8], tau in (1, 2])? Short answer: energy,
the diffraction peak height, the difference-set ratio and (on clean sets) the GAP ratio do, in about half the cells at
|d| >= 3 for AP-blocks versus generic-blocks; the Bragg mass fraction does not; the Farey test measures a different,
arithmetic axis; and the answer depends on which null one compares against (section 2.1). Plain list in section 3.

Scripts and outputs (all under mq1/M0/out/; md5 first 8 hex of the final versions; Python /usr/bin/python3 3.9.6,
numpy 1.23.5, scipy 1.13.1; BLAS pinned to one thread in every script and in the launching shell; checked with `ps -M` on the
workers: 2 threads per worker, as L1 reported):
  lv_examples_l1copy.py 1403c6d2  read-only copy of L1's generator (identical md5 to lv1/L1/out/lv_examples.py)
  m0_lib.py             7fa8c0f2  evaluator, families, the five tests
  m0_run.py             98c3af92  driver (polynomial families, point-set families, random point-set null)
  m0_nulls2.py          1d5d9399  run-preserving shuffled null (added after the first pass; section 2.3)
  m0_analyze.py         dc0c91a1  tables -> m0_analyze.out (sections A-G quoted below); v1 used e312d399 -> 09ea6128
  m0_selftest.py        6c1002cc  evaluator parity against L1 and a dry run on idealised sets -> m0_selftest.out
  m0_results.jsonl      8a43e2fd  6246 rows: 2160 polynomial rows (kind poly) + 4086 random point-set nulls (kind null)
  m0_results_pts.jsonl  be33d5e8  396 rows: point-set families (kind pts)
  m0_results_null2.jsonl 71769623  2562 rows: run-shuffled nulls (kind null2), 3 per informative polynomial row
  m0_analyze.out        6c8cf1e1  1531 lines, sections A-G (v1: 09ea6128, reproduced byte-identically by bb and by me)
  m0_selftest.out       99730b92  the file of record, run against m0_lib 7fa8c0f2 (v1 quoted a stale run; the stale file is
                                  kept as m0_selftest_pre_lib7fa8c0f2.out c336067b, written before the GAP search was final)
  sets/*.npy                      every W (quarter-grid floats), one file per (family, seed, N, tau, sigma)

----------------------------------------------------------------------------------------------------------------------
## 0. Run history (so that bb can match the log)

First pass (m0_run.py, 6 workers, 17:36-18:55 EDT): 432 polynomial tasks completed with no error; all 396 point-set tasks
crashed inside run_pts with `TypeError: dict() got multiple values for keyword argument 'T'` (the test dictionary returned by
all_tests already carries the keys m and T, and the row constructor passed T again). Those 396 ERROR lines remain in
m0_run.log. The two values of T are the same number, T = N^tau (checked: 0 mismatches over all 2160 poly rows and all 396 pts
rows); the crash was a duplicate key, not a semantic conflict. Fix: drop m and T from the test dictionary before building the
row (m0_run.py run_pts, lines 132-133). Rerun of the pts jobs only (`m0_run.py 6 ... pts_only`, 18:57:31-18:57:58, DONE_pts
marker): 396 rows into m0_results_pts.jsonl, 0 errors. The 6246 first-pass rows were not touched. The lead was told.

Second addition (m0_nulls2.py, 18:59-19:1x, DONE_null2 marker): after the first analysis pass showed that every family,
random coefficients included, separates from the random point-set null (section 2.3), a run-preserving shuffled null was
computed from the saved sets for the 854 informative polynomial rows (tau >= 1.25, 20 <= |W| <= 12000), 3 shuffles each,
0 errors. m0_analyze.py was then revised to report both nulls, with per-metric floors on the null standard deviation (a
zero-variance null otherwise gives an infinite z), and to add the direct pairwise table (section G). Waiting was on DONE
files, never on pgrep.

Revision v2 (after bb's review): m0_selftest.py rerun against the final m0_lib.py 7fa8c0f2 (deterministic seeds) -> m0_selftest.out
99730b92; its GAP values agree with bb's independent rerun (REVIEW_M0 lists them). m0_analyze.py given an absolute sd floor of
1 for the two count statistics (# Bragg peaks, |U|) -> dc0c91a1, rerun -> m0_analyze.out 6c8cf1e1; a scratch run with the v1
floors reproduced 09ea6128 exactly, and the diff to 6c8cf1e1 is confined to the null1 column of those two rows in section B.

----------------------------------------------------------------------------------------------------------------------
## 1. Protocol (COMPUTED)

Sets. D(t) = sum_{N<n<=2N} b_n n^{it}, |b_n| <= 1, evaluated on the grid t = k/4 in [0, T], T = N^tau (L1's grid; 36 samples
per shortest period of D(t) e^{-it log N}). W_sigma = greedy left-to-right maximal 1-separated subset of {t : |D(t)| >= N^sigma},
exactly L1's definition. Cells: N in {512, 1024, 2048, 4096}, tau in {1, 1.25, 1.5, 1.75, 2} with N^tau <= 3e6 (18 cells),
sigma in {0.60, 0.65, 0.70, 0.75, 0.80}. The evaluator is a block matrix-product rewrite of L1's (D(t0 + j/4) = sum_n
(b_n n^{i t0}) (n^{i/4})^j, a fixed 1024 x N matrix times 32 vectors per gemm); parity with L1's eval_abs_D: max |difference|
5e-11 on three test polynomials at N = 512 (m0_selftest.out); 1.0 s against L1's 67 s at N = 4096, tau = 1.5.

Families (polynomials; "d0.7" = design exponent of the blocks construction; seeds in brackets):
  random_signs [3], random_phase [3]           random coefficients +-1 / e(theta_n): the random-polynomial reference
  blocks_AP d0.7, d0.75 [1]                    GM footnote 1 with the block phases t_j in arithmetic progression (L1's rule)
  blocks_generic d0.7, d0.75 [3]               GM footnote 1 with t_j uniform in [0, T] (L1's rule)
  complexchar_q~N, legendre_q~N [1]            primitive characters mod a prime q ~ 2N (L1's rules)
  smooth_sqrtN, smooth_N^0.3 [1]               smooth-number supports (L1's rules)
  dual_AP, dual_random [3], dual_bohr2, dual_bohr3 [1]
      b_n = conj(R_{W0}(n)) / |R_{W0}(n)| with R_{W0}(n) = sum_{t in W0} n^{it}, for a prescribed 1-separated W0 of size
      N^{2-2*0.7}: an AP, a random set, or a Bohr set {t : ||t log p/2pi|| < eps for p in {2,3}} resp. {2,3,5}, eps tuned
      to the size. This is the Montgomery lower-bound shape with the geometry of W0 chosen: sum_{t in W0} D(t) = sum_n |R(n)|,
      about 0.886 N sqrt|W0| when R is random-level, so D is ~N^{0.7} on W0. The realised W_sigma contains W0 only in part
      (fraction of W0 within 1 of W: 0.2-0.6 at sigma = 0.7, 0.6-0.95 at sigma = 0.65; recorded per row as W0_recovered_frac)
      plus other large values; the tests are applied to the realised W, not to W0.
Point sets (no polynomial), |W| = N^{2-2s}, s in {0.7, 0.65}, placed in [0, T]: pts_random [3], pts_AP, pts_clusters_rand [3]
(J clusters of 2J consecutive integers at uniform centres), pts_clusters_AP (centres in AP), pts_bohr1/2/3 (Bohr sets in
{log p/2pi}, p = 2 | 2,3 | 2,3,5; bohr1 is a subset of the AP of step 2pi/log 2, bohr2/3 are 1-dimensional cut-and-project
sets with internal space T^2 / T^3, i.e. Meyer sets by construction (FROM MEMORY for the term; the construction is explicit)).

Two nulls, both matched to |W| and T row by row, 3 draws each:
  null1: a uniformly random 1-separated set of the same size on the quarter grid.
  null2: the run-preserving shuffle of W itself: W is cut into maximal runs of consecutive grid points (gap <= 1.25), the
         multiset of run shapes is kept, and the runs are placed uniformly at random, non-overlapping, in [0, T].
z = (value - null mean) / null sd, with the sd floored at 5% of |null mean| (10% for counts and energy) and at an absolute
per-metric floor (0.02 for fractions, 0.2 for the Farey concentration, 0.01 for maxI/|W|^2). "Separates" below means
|z| >= 3 in most rows; section B of m0_analyze.out lists median, min, max and the fraction of rows with |z| >= 3.

The five tests (m0_lib.py):
 (a) Energy. E(W) = #{(w1,w2,w3,w4) in W^4 : |w1+w2-w3-w4| <= 1} after rounding to integers (L1's additive_energy; <= ~3|W|^3),
     reported as E/|W|^3 and E/(|W|^4/T). Computed when |W| <= 12000.
 (b) Diffraction. I(xi) = |sum_{w in W} e^{-2 pi i xi w}|^2 by rfft of the quarter-grid indicator zero-padded to Lp =
     2^ceil(log2(4(4T+1))), capped at 2^25 (so the xi step is 1/(4T), or 1/(2T) in the single cell with T = 2.1e6);
     analysed on the band 2/T <= xi <= 1/2 (the DC peak and its sinc shoulders removed; xi > 1/2 is sub-separation scale,
     and any integer-valued W has a trivial lattice peak at xi = 1). Statistics: maxI/|W|^2 (1 for a lattice-like peak,
     ~(ln nb)/|W| for a random set, nb = number of bins), maxI/|W|, Bragg mass fraction = share of the band's spectral mass in
     bins with I > |W|(ln nb + 5) (the random maximum is ~|W| ln nb), number of such peaks, the same share for I > 0.01|W|^2,
     mass in the top 20 peaks, and the top peak's full width at half maximum divided by the DC peak's.
 (c) Difference set. On integers: |W-W|, K = |W-W|/|W|, |W-W|/(2T+1), and the fraction of consecutive distinct positive
     differences at gap 1 ("adjacency"). Computed when |W| <= 12000.
 (d) GAP cover, heuristic. The smallest P = {a + sum_{i<=r} x_i d_i : 0 <= x_i < L_i} with REAL steps d_i, membership up to
     +-1, covering >= 90% of W, r <= 1, 2, 3, found by: candidate d_1 from the most frequent integer differences in dyadic
     bands [L, 4L) (two per band, refined by least squares) plus 1/xi of the three highest diffraction peaks; residuals
     w - a - x_1 d_1 covered recursively by rank r-1. Reported as size/|W| (= 1 for an AP; a random set needs ~T/|W| at rank 1
     and ~T/(2|W|)..T/(4|W|) at ranks 2-3). It is a search, not an optimisation: an upper bound on the minimal size. Computed
     when |W| <= 3000 (nulls: <= 1500). On idealised sets at T = 1e5, |W| = 300 (m0_selftest.out 99730b92, final library):
     AP -> 1.00 (all ranks); clusters with AP centres -> 318 at rank 1, 1.08 at rank 2, 0.75 at rank 3 (coverage 0.92);
     clusters with random centres -> 316 / 158 / 129 (ranks 1-3; ~T/(2|W|) at rank 2); Bohr sets: bohr1 27.2 / 11.3 / 2.66,
     bohr2 21.3 / 21.3 / 4.05, bohr3 36.6 at every rank; random 149 (rank 1-3, coverage 0.96).
 (e) Farey concentration of GM's R(v) = sum_{t in W} v^{it} (GM (7.2), CITED-READ; L0 baseline.md 1.4-1.5). |R(v)| on
     v in [1, 2] is sqrt(I(xi)) at xi = log v / 2pi, read from the same FFT (grid spacing in v: 2 pi v times the xi step,
     i.e. 1.6/T to 6.3/T). Every rational r/s with s <= Bmax = min(sqrt T, 1500) and r/s in [1, 2] is assigned to its nearest
     grid point; smin(v) = least such s. Statistics: for the level set U = {v : |R(v)| >= 3 sqrt|W|}, the concentration
     P(smin <= B | v in U) / P(smin <= B) for B = T^{1/4}, T^{1/3}, T^{1/2}/2; and for the 50 highest local maxima of |R|
     the median smin (Bmax + 1 if none) and the fraction with smin <= T^{1/3}.
     Expected on the controls (COMPUTED in m0_selftest.out at T = 1e5): an AP has its |R| peaks at v = exp(2 pi k/d), which
     are not rationals (concentration 1.1, median smin = none); bohr3 has peaks at v = 2^a 3^b 5^c in [1, 2] (concentration
     3.9, median smin 38.5, 52% of the top peaks with s <= T^{1/3}); random: concentration 0 on a level set of 6 points.

Scope limits of the cells. At tau = 1 the sets are dense (|W| ~ N^{2-2s} in T = N: 60% of the maximal 1-separated count at
N = 512, s = 0.6) and every test saturates; tau = 1 rows are excluded from the separation tables. At sigma <= 0.65 and
N <= 4096 the threshold N^sigma is 2-3.5 rms for random coefficients (L1 4.2), so the sigma = 0.6 and 0.65 sets of every
family contain a noise component of hundreds to thousands of points; for the blocks and dual families the "clean" rows are
sigma >= design (0.7). At sigma >= 0.75 most families have |W| < 20 and are excluded. The informative rows are therefore
tau in {1.25, 1.5, 1.75, 2}, sigma in {0.65, 0.7}, |W| between 20 and ~1500 (section F of m0_analyze.out: |W|/(ln nb + 5)
runs from 0.1 to 400 over the cells; the Bragg criterion has no dynamic range where it is below ~3).

----------------------------------------------------------------------------------------------------------------------
## 2. Results (COMPUTED; numbers from m0_analyze.out sections A, B, E, G; "median z" over the informative rows)

### 2.1 Against null1 (random point sets) every polynomial family separates, random coefficients included

E/|W|^3: random_signs median z = 7.9 (|z| >= 3 in 60% of rows), random_phase 8.4; blocks_AP 98-106, blocks_generic 62-78,
dual_random 12. maxI/|W|^2: random_signs 8.7, random_phase 8.3 (65-69%); |W-W|/|W|: random_signs -8.1, random_phase -6.6
(61-72%); Bragg mass fraction: 3.2 (51-54%). The cause is visible in the sets: a 1-separated large-value set of a polynomial
whose phases live in [0, log 2] comes in runs of consecutive grid points (random_signs, N = 4096, tau = 1.75, sigma = 0.6:
11932 points in 2737 runs, run lengths 1..9 with mode 4). Runs give low |W-W|, energy of order |W| x (run length)^2 above a
random set, and a coherent low-frequency envelope in I(xi). A random point set has none of this. So null1 measures "is W the
large-value set of some Dirichlet polynomial?", which is always yes here, and says nothing about AP versus generic versus
random phases. This is the first calibration result: the random point set is the wrong null for these sets.

### 2.2 Against null2 (run-preserving shuffle) the random-coefficient families sit at z = 0

random_signs / random_phase, all 19 statistics: median z between -0.4 and +0.4, |z| >= 3 in 0-7% of rows (the 7% is
maxI/|W| at |W| ~ 20-40). dual_random, whose prescribed W0 is a random set: the same (median |z| <= 0.16 on every statistic
except the GAP ratios, 0.02-0.13). This is the check that null2 is the right reference: a set with no inter-run structure is
not flagged by any test.

### 2.3 Which tests separate which families against null2 (median z; fraction of rows with |z| >= 3)

                         E/|W|^3       maxI/|W|^2    Bragg frac    |W-W|/|W|     GAP rank 3    Farey conc   top-50 frac
                                                     thr |W|(ln nb+5)                          B = T^{1/3}  s <= T^{1/3}
  blocks_AP d0.7          6.7 (78%)   12.4 (93%)     3.5 (57%)    -8.1 (85%)    -5.2 (67%)     0.1 (0%)     0.0 (0%)
  blocks_AP d0.75         2.4 (47%)    3.9 (75%)     1.6 (25%)    -6.6 (75%)    -5.4 (67%)     0.1 (0%)     0.0 (0%)
  blocks_generic d0.7     1.6 (27%)    3.9 (59%)     2.2 (35%)    -4.4 (68%)    -2.8 (50%)    -0.2 (1%)     0.0 (0%)
  blocks_generic d0.75    0.7 (16%)    1.6 (34%)     1.0 (14%)    -3.1 (52%)    -1.9 (29%)     0.0 (1%)     0.0 (0%)
  dual_AP                 2.4 (51%)    5.6 (63%)     6.2 (76%)    -5.3 (76%)    -3.2 (54%)     0.3 (5%)     0.0 (3%)
  dual_bohr2              3.3 (56%)   16.7 (79%)     2.9 (46%)    -3.5 (54%)    -3.3 (56%)     0.9 (15%)    1.7 (12%)
  dual_bohr3              4.8 (63%)   20.9 (91%)     3.4 (58%)    -4.1 (58%)    -3.6 (57%)     2.6 (47%)    5.8 (81%)
  complexchar_q~N         1.4 (33%)   11.8 (72%)     1.6 (31%)    -1.6 (28%)    -0.6 (22%)    11.1 (97%)    7.1 (78%)
  legendre_q~N            2.6 (39%)   13.3 (72%)     2.2 (31%)    -1.1 (31%)    -0.6 (36%)    11.5 (97%)    7.8 (81%)
  smooth_sqrtN            5.3 (57%)   19.5 (70%)     3.9 (57%)    -5.3 (57%)    -1.7 (42%)    14.0 (96%)   15.8 (83%)
  dual_random             0.1 (3%)    -0.1 (7%)      0.0 (1%)     0.1 (0%)      0.1 (10%)     0.1 (5%)     0.0 (1%)
  random_signs            0.0 (4%)    -0.2 (0%)      0.0 (0%)     0.0 (0%)      0.0 (5%)      0.3 (2%)     0.0 (2%)
  random_phase            0.0 (4%)    -0.0 (4%)     -0.1 (0%)     0.0 (0%)     -0.0 (12%)     0.4 (2%)     0.0 (0%)
(n = 23-154 rows per family; E/(|W|^4/T) has the same z as E/|W|^3 row by row since T is fixed within a row.)

Statistics that do not separate AP-blocks from generic-blocks (section G: median |d| <= 1.6 and |d| >= 3 in at most 26% of
cells): the number of Bragg peaks (d = -1.56 (17%) and -1.24 (6%)), the mass fraction above 0.01|W|^2 (0.18 (0%)), the rank-1
GAP ratio (1.09 (11%), 1.29 (26%)), the Farey concentration at B = T^{1/2}/2 (0%), the top-peak width ratio and the adjacency
fraction of W-W (both 0%). Of these, two are at z = 0 against null2 for every family (median |z| < 0.5, |z| >= 3 in < 10% of
rows): the top-peak width (every feature of a set in [0, T] is ~1/T wide, Bragg or not; sharpness is not a usable criterion at
finite T) and the adjacency fraction of W-W. The other four still flag something against null2, just not the AP-versus-generic
distinction: the number of Bragg peaks flags AP-blocks negatively (blocks_AP d0.7 median z = -3.72, |z| >= 3 in 60% of rows;
smooth_sqrtN +2.45, 35%; blocks_generic d0.7 -1.89, 28%), consistent with peaks merging into fewer, taller runs above
threshold when the centres are in AP; the mass above 0.01|W|^2 flags the arithmetic families (|z| >= 3 in 25-26% of rows for
complexchar, legendre and smooth, 19% for dual_bohr3, 12% for blocks_AP d0.7), although at |W| <= 1500 the random spectrum's
exponential tail already puts ~20% of its mass above 3|W|, so a threshold in units of |W|^2 has little room; the rank-1 GAP
ratio reaches |z| >= 3 in 29% of rows for blocks_generic d0.7 (median -1.32), 21% for smooth and 16% for dual_AP (rank 1 only
recognises a single AP; the blocks are rank 2); and the Farey concentration at B = T^{1/2}/2 has median z = 1.02 for both
character families with no row at |z| >= 3 (the Farey neighbourhood then covers most of [1, 2]).

### 2.4 Direct comparison at the same (N, tau, sigma) (section G: d = (A - mean_B)/sd_B over B's seeds; median d, share of
cells with |d| >= 3)

  AP-blocks vs generic-blocks (d0.7 / d0.75):  E/|W|^3 2.6 (45%) / 1.8 (39%);  E/(|W|^4/T) 4.7 (53%) / 1.8 (41%);
      maxI/|W|^2 3.7 (60%) / 2.5 (41%);  Bragg frac 0.2 (5%) / 0.1 (8%);  |W-W|/|W| -2.6 (47%) / -1.8 (47%);
      GAP rank 2  -2.6 (44%) / -2.9 (51%);  GAP rank 3 -2.6 (44%) / -3.0 (51%);  Farey: 0.0 (0%) throughout.
  dual_AP vs dual_random:    E 10.2 (68%); maxI/|W|^2 17.7 (88%); Bragg frac 9.6 (75%); K -5.5 (70%); GAP3 -2.7 (70%); Farey 0.
  dual_bohr3 vs dual_random: E 3.0 (56%); maxI/|W|^2 20.4 (85%); Bragg frac 4.9 (67%); K -1.7 (46%); GAP3 -3.3 (60%);
      Farey conc 2.3 (38%); top-50 fraction with s <= T^{1/3} 6.5 (82%).
  blocks_generic d0.7 vs random_signs (17 cells where both have |W| >= 20): E 6.4 (76%); maxI/|W|^2 8.8 (65%); Bragg frac
      21 (94%); K -5.4 (82%); GAP3 -4.0 (69%). (Different |W|: the random polynomial's sets are the noise tail.)

Reading, at the actual sizes (|W| 50-1400): AP-phased blocks are told from generic-phase blocks by maxI/|W|^2 (the height of
the highest non-trivial peak: 0.97-1.00 for AP, 0.43-0.90 for generic at the same cell), by energy, by |W-W|/|W| and by the
rank-2/3 GAP ratio, each in about half of the cells at |d| >= 3 and in most cells by sign; they are NOT told apart by the
Bragg mass fraction (0.51 vs 0.49 median; 0.73-0.85 for both at sigma = 0.65), because the mass above the random level is
dominated by the low-frequency envelope of the clusters, which both families share and null2 reproduces (null2 means
0.6-0.8 for both). The clean cells for the blocks are sigma = design: there blocks_AP has GAP ratio 1.7-5.5 against null2
values 30-4400 and generic 15-2000 (e.g. N = 4096, tau = 1.5, sigma = 0.7: AP 2.4, generic 208 +- 57, null2 422); at sigma
below design the extra noise points break the 90%-coverage GAP (AP 69-1070 at sigma = 0.65, N = 4096) and the GAP ratio no
longer separates.

The Bohr-set (model-set) families are told from everything else by two tests at once: maxI/|W|^2 close to 1 (bohr3: 0.64-
0.95 against null2 0.04-0.40) and, for bohr3, Farey concentration of the R-peaks (median smin of the top-50 peaks 25-282
against 513-1450 = "none found" for the nulls; 20-32% of the top peaks at s <= T^{1/3} against 0-2%). The characters mod q
and the smooth support show the Farey signature even more strongly (concentration 11-14, 97% of rows; median smin 13-18 at
the larger T) with only weak energy and no GAP structure: an "arithmetic" axis that the blocks families do not touch at all
(their R-peaks sit at exp(2 pi k/d), as the AP control predicts). Whether this says anything about Guth-Maynard's critical
configuration (random-level energy with Farey-concentrated R, L0 1.5) is not tested here: the characters' energy z is 1.4-2.6,
their Farey z is 11-14, which is the same shape, but these are N <= 4096 character sums with |W| <= 1500, not large-value
sets at GM's scale, and nothing is inferred.

### 2.5 Co-occurrence of high energy and Bragg-like diffraction (section E; z against null2; 822 rows with |W| >= 30)

Spearman(z_E, z_Bragg) = 0.60. With "high" = z >= 3: both 143 rows, energy only 88, Bragg only 86, neither 505. By family:
blocks_AP d0.7 18 both / 13 energy only / 5 Bragg only / 4 neither; blocks_generic d0.7 19 / 14 / 24 / 66; dual_AP
29 / 1 / 19 / 9; dual_bohr3 20 / 7 / 5 / 10; complexchar 9 / 2 / 2 / 21; dual_random 0 / 2 / 0 / 118; random_signs 0 / 1 / 0 / 54.
So in these examples high energy and Bragg-like peaks co-occur more often than not, and each also occurs without the other in
about a tenth of the rows (energy without peaks: mostly blocks at sigma = 0.65, where noise points add low-frequency mass to
the null too; peaks without energy: dual_AP, whose realised W holds only part of the AP). No more than this is claimed; the
raw-value correlation across families is 0.04 because |W| and T vary across rows.

### 2.6 N-dependence (tau = 1.5, sigma = 0.65; values at N = 512, 1024, 2048, 4096; null2 mean in brackets; no fit)

  blocks_AP d0.7     E/(|W|^4/T) 15.1, 45.6, 63, 120 [6.0, 12.2, 13.6, 21.9]   maxI/|W|^2 0.84, 1.00, 0.97, 0.97 [0.28-0.38]
                     Bragg frac 0.63, 0.71, 0.73, 0.78 [0.47, 0.59, 0.62, 0.69]   |W-W|/|W| 15.8, 6.1, 18.2, 24 [35, 35, 61, 73]
                     GAP3 6.5, 1.65, 22, 69 [17, 34, 67, 116]  (|W| = 362, 505, 879, 1360; sigma below design: noise grows)
  blocks_generic d0.7  E/(|W|^4/T) 10.3, 14.5, 25.6, 38.3 [7.0, 11.1, 12.8, 23.7]   maxI/|W|^2 0.48, 0.53, 0.54, 0.54 [0.37-0.44]
                     Bragg frac 0.67, 0.73, 0.75, 0.79 [0.62, 0.63, 0.66, 0.71]   |W-W|/|W| 17.8, 20.4, 32.6, 34.6 [25, 34, 58, 65]
  dual_bohr3         maxI/|W|^2 0.69, 0.79, 0.81, 0.84 [0.24, 0.19, 0.15, 0.10]   Farey conc 1.60, 1.23, 1.23, 1.02 [0.72-0.85]
  dual_random        E/(|W|^4/T) 4.4, 4.7, 5.1, 5.2 [4.7, 4.5, 5.1, 5.5]   maxI/|W|^2 0.17, 0.13, 0.09, 0.08 [0.18, 0.14, 0.11, 0.08]
What this shows at these four N: the peak-height separation of AP-blocks and of Bohr sets from their shuffles is stable or
widening; the Bragg-mass-fraction separation is small at every N and does not widen; the energy ratio of AP-blocks grows
relative to its shuffle; the GAP separation at sigma below design shrinks as the noise component grows; dual_random tracks its
shuffle at every N. These are four numbers per line, not a trend fit.

### 2.7 Point-set families (section D; idealised calibration at |W| = N^{2-2s})

pts_AP: maxI/|W|^2 = 1.000, Bragg frac 0.82-0.88, K = 2.0-4.4, GAP ratio 1 (all ranks), E/|W|^3 = 0.667 (= the exact 2/3 of
an AP), Farey conc 1.1-1.5 with no small denominators. pts_clusters_AP: GAP 1 at rank 2, K 3.6, maxI/|W|^2 1.0.
pts_clusters_rand: GAP 250-1300 (~T/|W|), K 10-23, maxI/|W|^2 0.61-0.98. pts_bohr1/2/3: maxI/|W|^2 0.98-1.00, K 7 / 13 / 19,
GAP rank 3: 1.5-2 for bohr1 but 50-750 for bohr2 and 64-1500 for bohr3 (the heuristic does not find the rank-2/3 GAP that a
Bohr set is known to lie in (FROM MEMORY: Freiman/Bohr-set structure); on the T = 1e5 self-test it reached 4.05 for bohr2 and
36.6 for bohr3 (m0_selftest.out 99730b92); at T >= 2.6e5 it does not); Farey median smin 38-64 for bohr3 against "none" (513-1020) for every other point set.
pts_random: maxI/|W|^2 0.05-0.22, Bragg frac 0.000, K 63-294, GAP ~T/|W| x (0.5-0.9), Farey conc 0 or saturated.
So on clean idealised sets the tests behave as designed; the realised large-value sets differ from them by the run structure
(section 2.1) and by the noise component at sigma below design.

----------------------------------------------------------------------------------------------------------------------
## 3. Which tests are informative at the sizes reachable (plain list; COMPUTED, N <= 4096)

Informative (separate AP-blocks, generic-blocks, Bohr-type sets and random sets against the run-shuffled null, and
AP-blocks from generic-blocks in about half the cells at |d| >= 3):
  1. maxI/|W|^2, the height of the highest non-trivial diffraction peak on 2/T <= xi <= 1/2. The single best statistic here.
  2. E/|W|^3 (equivalently E/(|W|^4/T) within a row).
  3. |W-W|/|W| (equivalently |W-W|/(2T+1)).
  4. The rank-2 / rank-3 GAP ratio, but only on clean sets (sigma >= design); it fails on noisy sets and it is a heuristic
     upper bound that misses Bohr sets at the larger T.
Informative on a different axis (arithmetic structure of R(v); orthogonal to 1-4; silent on both blocks families):
  5. Farey concentration at B = T^{1/3} and the top-50-peak denominator statistics: characters, smooth supports, bohr3.
Not informative for AP-blocks versus generic-blocks (section G, |d| >= 3 in at most 26% of cells):
  6. The Bragg mass fraction above |W|(ln nb + 5): flags "has clusters" (strong against null1) but not AP versus generic
     centres (d = 0.1-0.2 against null2).
  7. Any Bragg criterion in units of |W|^2 (no dynamic range at |W| <= 1500); it still flags the arithmetic families against
     null2 in a quarter of their rows.
  8. Peak width (resolution-limited for every set; z = 0 for every family).  9. Adjacency of W-W (z = 0 for every family).
  10. Rank-1 GAP (recognises a single AP only; |z| >= 3 against null2 in 16-29% of rows for generic blocks, smooth, dual_AP).
  11. Farey at B ~ T^{1/2} (saturated; median z 1.0 for the characters, no row at |z| >= 3).
  12. The number of Bragg peaks: not informative for AP versus generic, but it does flag AP-blocks negatively against null2
      (median z -3.7, 60% of rows for blocks_AP d0.7): fewer, taller peaks.
And the null matters more than the test: against random point sets every large-value set of every Dirichlet polynomial is
"structured" (section 2.1); the statements 1-5 are against the run-shuffled null.

----------------------------------------------------------------------------------------------------------------------
## 4. What is NOT established

- Everything is at N in {512, 1024, 2048, 4096}, T <= 3e6, |W| <= 12000 (tests), <= 3000 (GAP), 3 seeds where randomised,
  1 seed for the deterministic rules. No exponent was fitted and none is implied; the N-dependence lines are lists of values.
- No statement about M1's (R1)/(R2), about Montgomery's conjecture, about MVT or about any LV exponent follows from this memo,
  and none is made. M0 cannot test the theorem (KT-MQ1 v2 section E): no example here is in the regime |W| >= N^{3-3sigma}.
- The dual families realise their prescribed geometry only partially (20-95% of W0 recovered, row by row in the data); their
  structure scores are for the realised W. The blocks at sigma below design carry a noise component of hundreds of points.
- The GAP cover is a heuristic search (upper bound on the minimal size); it misses the small rank-2/3 GAP of Bohr sets at
  T >= 2.6e5 and fails on sets with > 10% noise. Its ratios are not minimal-GAP sizes.
- The Bragg threshold |W|(ln nb + 5), the level 3 sqrt|W| for the Farey level set, the 90% GAP coverage, the +-1 tolerances,
  and the per-metric sd floors (including the absolute floor of 1 for the two count statistics, v2) are my choices; other
  choices move the fractions in 2.3 by amounts I did not map.
- The z scores use 3 null draws and the d scores 3 seeds: both divide by a 3-sample standard deviation with floors, so
  "|z| >= 3" and "|d| >= 3" are heuristic separation thresholds, not significance levels, and the per-row z values are noisy;
  the medians and the fractions of rows are the robust quantities.
- The run-shuffled null keeps run shapes but not the within-run amplitude pattern; a structure that lives inside runs would be
  invisible to the comparison with null2. Runs are 1-9 points long here.
- The Farey statistics use a fixed assignment of each rational to its nearest v-grid point (spacing 1.6/T-6.3/T), Bmax =
  min(sqrt T, 1500), and 50 peaks; the "median smin = Bmax + 1" rows mean no rational found, not a measured denominator.
- "Meyer set" and "model set" are used for the Bohr-set constructions by their definition (cut-and-project with internal
  torus); the finitary losses discussed in KT-MQ1 v2 section D are not addressed.
- The co-occurrence statement (2.5) is a count over my examples at these N; it is not evidence that energy forces diffraction
  peaks or the converse.
- Not RH, and not a density bound: no number here enters any A(sigma).

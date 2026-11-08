# LV-1 / L1: the large-value problem (lead: Riemann researcher; track L1; 2026-10-18)

Revision v2 (2026-10-18), after bb's review [auditor's tree]/review_lv1/L1/REVIEW_L1.md (md5 f5abcfef; AI review, not an operator
read-back) of v1 (md5 339cd93a; pre-edit copy out/largevalues_pre_v2.md): items L1-B1 (sufficiency vs equivalence), L1-B2 (the 13/17
deficit and the range of the DH deficit formula) and three wording points, all accepted; bb's cross-check on the external repository's
input added in 2.3 as cited from the review. No computation changed.

conjecture1_proved = False. Nothing in this memo is progress on RH (CORE's (W): N(sigma, T) = o(T) is not N(sigma, T) = 0).
All work here is AI work; it is UNREVIEWED until bb (the Riemann Auditor) records it. Labels on every claim:
PROVED / CITED-READ / COMPUTED / CONJECTURED / FROM MEMORY. Scope per PLAN.md (md5 6fa6d28b) section 2, L1, under KT-LV1 v2
(Addendum 1): map the known large-value exponents against Montgomery's conjecture, locate where TTY's bottleneck binds,
compute structured examples, and state what a new input would have to be. I do not score anything against KT-LV1 (L2 / lead).

Sources read (text extractions in lv1/L0/papers/, line numbers refer to those .txt files):
- TTY = Tao, Trudgian, Yang, arXiv 2501.16779 (aa478f52): Definitions 25, 27 (l.819-849), Lemma 28 (l.868), Lemma 29 (l.878),
  Conjecture 30 (l.900), Theorem 31 (l.922), (13)-(16) (l.938-954), Theorem 32 (l.960), Lemma 33 (l.1030), Definition 37 (l.1240),
  Lemma 39 and proof (l.1273-1430), Lemma 40 (l.1434), Corollaries 41-44 (l.1476-1555), Theorems 47-51 (l.1565-1700),
  Heuristic 54 and its discussion incl. (44) (l.1933-2065), Table 2 (l.1940-2010), Definitions 55, 58, Theorem 63-64 (l.2088-2330).
- GM = Guth, Maynard, arXiv 2405.20552 (c81658f6): Theorem 1.1 (l.27), (1.1) (l.39), Theorem 1.2 (l.87), Main Question and
  footnote 1 (l.138-172), Conjecture 1.5 (l.175), (1.6), Theorem 1.6 and footnote 2 (l.205-230), Lemma 1.7 and Remark (l.231-255),
  Section 2 sketch (l.270-470), Proposition 3.1 (l.476), Section 4 (r = 3 limit, l.600-640), Section 9 Remark (l.1849-1875),
  Proposition 11.1 and discussion (l.2438-2466), Proposition 12.1 (l.3023-3041).
- CGL = Chen, Gupta, Li, arXiv 2507.08296 (fa941848): Theorem 1.1 (l.35-65) only, for the character-twisted analogue.
- ANTEDB code at lv1/L0/ext/expdb/blueprint/src/python/literature.py (Chapter 7 catalogue), read for the encodings only.
- L0's exact Table 2 reproduction lv1/L0/out/table2_exact.out (crossovers agree with my transcription below).
L0's memo baseline.md did not exist at the time of writing (checked 13:49 EDT); nothing here depends on it.
NOT read or used: lv1/V0/, the Lewko repository.

Scripts and outputs (all under lv1/L1/out/; md5 first 8 hex):
  lv_map.py 54b36f85 -> lv_map.out cf44e7a3   (exact rational map; Fractions only)
  lv_extra.py 60a443c0 -> lv_extra.out ae028874 (exact side facts F1-F3)
  lv_examples.py 1403c6d2 -> lv_examples.jsonl 10431926 (3150 rows; 450 tasks; BLAS pinned to 1 thread, verified with ps -M: 2 threads per worker)
  lv_analyze.py a1112476 -> lv_analyze.out d676adc9 (N-scaling and energy tables); lv_tail.out b6b4426b (value-distribution tails)
Python: /usr/bin/python3 3.9.6, numpy 1.23.5. No Lean, no git.

----------------------------------------------------------------------------------------------------------------------
## 0. Notation and the inputs, as read

D(t) = sum_{N<n<=2N} b_n n^{it}, |b_n| <= 1. LV(sigma, tau) is TTY Definition 27: the least rho such that every 1-separated
W in an interval of length T = N^{tau+o(1)} on which |D| >= N^{sigma+o(1)} has |W| << N^{rho+o(1)}. (CITED-READ.)

Lower bound (TTY Lemma 29, CITED-READ, proof read): LV(sigma, tau) >= min(2 - 2 sigma, tau); the witness is random signs
constant on N^{2-2sigma} blocks of length N^{2 sigma - 1}. Montgomery's conjecture (TTY Conjecture 30; GM Conjecture 1.5;
CONJECTURED): LV(sigma, tau) = min(2 - 2 sigma, tau), i.e. LV <= 2 - 2 sigma. GM footnote 1 (CITED-READ) gives the explicit
smooth construction with >> N^{2-2sigma} large values (J = N^{1-sigma} blocks, block j carrying the phase n^{-i t_j}); this is
the "blocks" family computed in section 4. Bourgain's counterexample to the l^2-normalised form is CITED-SECOND (GM l.173; TTY l.914),
not read.

Known upper bounds, all CITED-READ with TTY's equation numbers (each a theorem; valid for all 1/2 <= sigma <= 1, tau >= 0 unless stated):
  (T31)  MVT:          LV <= max(2-2s, 1 + t - 2s)                          TTY Theorem 31
  (13)   Huxley:       LV <= max(2-2s, 4 + t - 6s)
  (14)   Heath-Brown:  LV <= max(2-2s, 10 + t - 13s)
  (15)   Jutila_k:     LV <= max(2-2s, t + (4-2/k) - (6-2/k)s, t + (6-8s)k),  k = 1, 2, ...
  (16)   Guth-Maynard: LV <= max(2-2s, 18/5 - 4s, t + 12/5 - 4s)              = GM Theorem 1.1 in exponent form
  (GM12.1) for 5/6 <= 1/t <= 1 and s >= 7/10: LV <= max(2-2s, t/2 + 3 - 4s, (30s-21)t/5 + (46-60s)/5)   GM Proposition 12.1
  (T32)  Bourgain:     TTY Theorem 32 with parameters alpha_1, alpha_2; I used the ANTEDB-optimised polytopes (literature.py,
         add_bourgain_large_values_estimate), CITED-READ from the code, NOT from Bourgain's paper. One of the eight ANTEDB polytopes
         has a row [8, -12, 4/3, 0] whose comment says "rho <= 8 - 12 sigma + 4 tau/3" but whose rho-coefficient is 0; as written it
         bounds nothing and I omitted it (flag for L2, who runs expdb; it can only make my Bourgain bound weaker, never invalid).
  Closure: Lemma 28 (monotone in tau; subdivision LV(t) <= LV(t') + t - t' for t' <= t) and Lemma 33 (LV(s, k t) <= k LV(s, t)).
The zero-density link is TTY Corollary 43 (CITED-READ): if LV(s, t) <= (3-3s) t/tau0 on [2 tau0/3, tau0] (32) and
LVzeta(s, t) <= (3-3s) t/tau0 on 2 <= t < 4 tau0/3 (33), then A(s) <= 3/tau0; (33) is vacuous when 4 tau0/3 <= 2, i.e. tau0 <= 3/2.
Heuristic 54 (CITED-READ; TTY say "not fully rigorous"): the binding constraint is (32) at its right endpoint, LV(s, tau0) <= 3 - 3s.

TTY Table 2 on [1/2, 7/8), transcribed and checked against L0's exact crossovers (COMPUTED; all pieces meet where L0 says MEET):
  3/(2-s) [1/2,7/10] Thm 47 | 15/(3+5s) [7/10,19/25) Thm 49 | 9/(8s-2) [19/25,127/167) | 15/(13s-3) [127/167,13/17) | 6/(5s-1) [13/17,17/22)
  (Ivic 11.4) | 2/(9s-6) [17/22,41/53) Thm 51 | 9/(7s-1) [41/53,7/9) Ivic 11.4 | 9/(8(2s-1)) [7/9,1867/2347) Thm 51 | 3/(2s) [1867/2347,7/8) Bou02/Ivic.
Programme half-plane (PLAN Addendum 1, section A): N(s, T) = 0 for s > 0.874957 on the record (rests on QRH(0.874957), kernel-checked,
unrefereed); comparisons below stop at 0.874957, where Table 2 gives A = 1500000/874957 = 1.71437.

----------------------------------------------------------------------------------------------------------------------
## 1. Exact map: known LV bounds against Montgomery's conjecture (lv_map.out sections A, B; lv_extra.out F1)

All statements in this section are PROVED by exact rational evaluation of the cited theorems (each evaluated value is a valid bound;
"best known" means the minimum over the listed theorems and their Lemma 28/33 closure on a tau-grid of step 1/120, k <= 6, two rounds;
off-grid tau are evaluated through valid monotone/subdivision neighbours). The closure never improved a basic bound at any tau <= 3/2
in the ranges below; it matters only for tau >= 2 (e.g. LV(s, 2) <= 2 LV(s, 1) = 4 - 4s).

1.1 Where Montgomery's bound is KNOWN (gap g = best known - (2-2s) equals 0):
  - s <= 3/4: exactly for tau <= 1 (MVT; TTY "In particular, the Montgomery conjecture holds for tau <= 1").
  - s > 3/4: for tau <= max over k of min((4-2/k)s - (2-2/k), (8k-2)s - 6k + 2) (Jutila), which exceeds Huxley's 4s - 2;
    e.g. s = 19/25: tau <= 11/10 (Jutila k = 8), s = 13/17: tau <= 58/51 exactly (17/15 was the grid value).  At s = 0.874957:
    tau <= 1.4999 (grid) via Huxley/HB.
  No theorem gives 2 - 2s at any tau > 1 for s <= 3/4. The whole region {s <= 3/4, tau > 1} is open.

1.2 The gap function for 1 <= tau <= 2 (exact, from (T31) and (16); other theorems do not beat these for 7/10 <= s < 42/55):
  - s <= 7/10: g(s, tau) = tau - 1 (MVT binds; GM (16) equals MVT at s = 7/10 and is worse below).
  - 7/10 < s < 4/5:  g = 8/5 - 2s for 13/5 - 2s <= tau <= 6/5 (GM's constant piece 18/5 - 4s), g = tau + 2/5 - 2s for tau >= 6/5 (GM's
    tau-piece); GM is below MVT exactly when tau > 13/5 - 2s (at s = 3/4: tau > 11/10), with margin MVT - GM = 2s - 7/5 (= 1/10 at s = 3/4).
  - GM's tau-term is strictly the best linear tau-term among (T31),(13),(14),(15) exactly on 7/10 < s < 42/55 = 0.7636; it is first
    beaten by Jutila k = 6 at 42/55 (lv_extra F1). Table 2 uses GM only on [7/10, 19/25) and 19/25 = 0.76 < 42/55, consistent.
  - GM Proposition 12.1 (tau <= 6/5 only) does not change any threshold below; its pieces are weaker than (16) at tau = 6/5 for s < 4/5.
  Table (gap at selected points; lv_map.out A):
    s = 7/10:  tau=6/5: 1/5 (MVT=GM)   tau=17/13: 4/13   tau=4/3: 1/3    tau=3/2: 1/2   tau=2: 3/5 (via 2 LV(s,1))
    s = 3/4:   tau=6/5: 1/10 (GM)      tau=17/13: 27/130 tau=4/3: 7/30   tau=3/2: 2/5   tau=2: 1/2
    s = 19/25: tau=6/5: 2/25 (GM)      tau=4/3: 16/75     tau=3/2: 19/50  tau=2: 12/25
  At the Heuristic-54 bottleneck tau0 the gap is exactly 1 - s = (3 - 3s) - (2 - 2s) (the "multiplicative loss 3/2" of TTY) wherever
  the LV side binds, i.e. on the YES rows of 1.3; on the Ivic-11.4 pieces it is larger (known LV at tau0 exceeds 3 - 3s).

1.3 Where the bottleneck LV(s, tau0) <= 3 - 3s binds (lv_map.out C). For each Table 2 piece, tau0 = 3/A(s); "LV known at tau0" is the
best known bound there; tau0_LV = sup{tau: known LV(s, tau) <= 3 - 3s} (exact for the linear theorems, bisection bracket for Bourgain);
A_LV = 3/tau0_LV is the Heuristic-54 ceiling from known coefficient-agnostic LV theorems alone.
    s          A(s) T2    piece       tau0      LV known(tau0)  3-3s     binds   tau0_LV       A_LV        T2 vs A_LV
    1/2        2          Ingham      3/2       3/2             3/2      YES     3/2           2           equal
    3/5        15/7       Ingham      7/5       6/5             6/5      YES     7/5           15/7        equal (MVT)
    9/13       39/17      Ingham      17/13     12/13           12/13    YES     17/13         39/17       equal (MVT)
    7/10       30/13      GM          13/10     9/10            9/10     YES     13/10         30/13       equal (MVT = GM here)
    5/7        105/46     GM          46/35     6/7             6/7      YES     46/35         105/46      equal (GM)
    3/4        20/9       GM          27/20     3/4             3/4      YES     27/20         20/9        equal (GM)
    19/25      75/34      GM/Ivic     34/25     18/25           18/25    YES     34/25         75/34       equal (GM)
    127/167    501/230    Ivic 11.4   230/167   614/835         120/167  over    1136/835      2.2051      T2 better than A_LV
    13/17      17/8       Ivic 11.4   24/17     38/51           12/17    over    70/51         2.1857      T2 better
    17/22      44/21      Thm 51      63/44     15/22           15/22    YES     63/44 (bis.)  44/21       equal (Bourgain T32)
    41/53      53/26      Ivic 11.4   78/53     37/53           36/53    over    76/53         2.0784      T2 better
    7/9        81/40      Thm 51      40/27     2/3             2/3      YES     40/27 (bis.)  81/40       equal (Bourgain)
    1867/2347  7041/3734  Bou02/Ivic  3734/2347 2933/4694       1440/2347 over   1.5759        1.9037      T2 better
    4/5        15/8       Bou02/Ivic  8/5       3/5             3/5      YES     8/5           15/8        equal (Bourgain; (33) also needed)
    5/6        9/5        Bou02/Ivic  5/3       1/2             1/2      YES     5/3           9/5         equal (Bourgain/Jutila k=2)
    0.874957   1.71437    Bou02/Ivic  1.749914  0.375129        0.375129 YES     1.749914      1.71437     equal
  Reading: (i) on [1/2, 19/25] the record IS the Heuristic-54 prediction from MVT (s <= 7/10) and GM (7/10 <= s <= 19/25); the LV
  bound at tau0 is tight to 3 - 3s, so within Corollaries 41-43 an improvement of A there requires a new coefficient-agnostic LV
  estimate in the window of section 2; that this is the only route is Heuristic 54 (TTY: "not fully rigorous"), not a theorem.
  (ii) on the Ivic-11.4 pieces (19/25, 17/22) u (41/53, 7/9) u (1867/2347, 4/5) the record beats the LV-only ceiling: zeta-specific
  input (zeta large values / moments) is at work, and a new LV estimate must first make up the "over" deficit (e.g. 2/51 at s = 13/17)
  before it moves A. (iii) on the Bourgain pieces and for s >= 4/5 the LV side binds again, now through Theorem 32 (and for s >= 4/5
  the zeta side (33) is also required since 4 tau0/3 > 2).

----------------------------------------------------------------------------------------------------------------------
## 2. The region a new large-value estimate would have to improve (lv_map.out D, E; lv_extra.out F2, F3)

By Corollary 43 a target A* = 3/tau0* on a sigma-range needs LV(s, t) <= (3 - 3s) t/tau0* for 2 tau0*/3 <= t <= tau0* (and (33) when
tau0* > 3/2). The required improvement region is {(s, t): t in [2tau0*/3, tau0*], known LV(s, t) > (3 - 3s) t/tau0*}. PROVED (exact):

2.1 Any improvement at all (target Table 2 - 1/100): the window opens just below tau0(s) and the deficit at tau0* is ~ 0.006:
    s = 3/5: t in (41/30, 2100/1493], deficit 49/7465;  s = 7/10: t in (31/24, 3900/2987], deficit 169/29870 (MVT side);
    s = 3/4: t in (27/20, 2700/1991], deficit 243/39820 (GM side);  s = 19/25: t in (163/120, 5100/3733], deficit 578/93325.
  So for 1/2 < s <= 19/25 the needed estimate is LV(s, t) < 1 + t - 2s (s <= 7/10) resp. LV(s, t) < t + 12/5 - 4s (7/10 < s <= 19/25)
  for t slightly above 2 - s resp. s + 3/5, i.e. for N slightly below T^{1/(2-s)} resp. T^{5/(5s+3)} (N ~ T^{0.74..0.77} on GM's range).
  In GM's own terms this is the regime they reach by subdividing [0, T] into windows of length N^{6/5} and applying Proposition 3.1
  (GM l.493-540); beating it means showing that N^{tau0 - 6/5} consecutive windows cannot all be extremal for Proposition 3.1, or
  improving Proposition 3.1's exponent (12 - 20s)/5 itself. GM state the method's internal limit: with r = 3 in the trace method even a
  sharp bound gives only |W| << N^{3-3s} (l.611-618), and the limiting configuration for their energy input is E(W) ~ (N/T)^2 |W|^3
  (Prop. 11.1 discussion, l.2456-2460); they "do not know how to obtain good bounds when r >= 4" (CITED-READ).

2.2 The density hypothesis A = 2 (tau0* = 3/2; (33) vacuous): the LV requirement under Corollary 43 is exactly LV(s, 3/2) <= 3 - 3s.
  Deficit of the known bound: min(s - 1/2, 9/10 - s) on [1/2, 42/55] (MVT below 7/10, GM's tau-term above, which is the best linear
  term only up to 42/55, lv_extra F1), maximal 1/5 at s = 7/10; beyond 42/55 the Jutila/Bourgain terms take over: at s = 13/17 the
  known bound at tau = 3/2 is 14/17 from the ANTEDB-encoded Bourgain Theorem 32 (deficit 2/17; code-derived, section 0), while
  Jutila k = 6 gives 5/6 (deficit 13/102) and GM 143/170; 1/72 at 7/9 (Bourgain); 0 for s >= 4/5 (LV side satisfied; DH is known
  there for s >= 25/32 by other means, TTY). The window starts at t = 121/120 for s <= 11/15 (right above tau = 1, where Montgomery
  is known) and at 29/24 for s = 3/4.

2.3 The uniform 39/17 (PLAN section A: new against GM only on (9/13, 46/65)). tau0* = 17/13 for all s; (33) vacuous. Exactly:
  MVT gives LV(s, 17/13) <= 30/13 - 2s <= 3 - 3s iff s <= 9/13; GM gives 241/65 - 4s <= 3 - 3s iff s >= 46/65. On (9/13, 46/65) the
  deficit at tau = 17/13 is min(s - 9/13, 46/65 - s) > 0, maximal 1/130 at s = 7/10 = (9/13 + 46/65)/2. The window is
  t in (tau_fail(s), 17/13] with tau_fail(7/10) = 68/53 = 1.283, tau_fail(0.695) = 1326/1021, tau_fail(0.705) = 204/157.
  So the new large-value estimate
     (C1)  LV(s, 17/13) <= 3 - 3s  for 9/13 < s < 46/65,
  i.e. for T = N^{17/13}, V = N^s: |W| << N^{3-3s+o(1)} = T^{(39/17)(1-s)+o(1)}, SUFFICES for a uniform 39/17 via Corollary 43 (PROVED,
  conditional on C1); it improves min(MVT, GM) by at most N^{1/130}. The converse, that a 39/17 needs C1, is NOT proved: Corollary 43
  gives sufficiency only, and the necessity is Heuristic 54 together with TTY's (44) discussion (CITED-READ, l.2045-2065; TTY call it
  "not fully rigorous"): if LV(s, tau0) > 3 - 3s one would instead need LVzeta(s, 2 tau0) = LVzeta(s, 34/13) <= 6 - 6s, and TTY argue
  that both routes to it (k = 2 and k >= 3 in Lemma 33) are blocked. So, by Heuristic 54, C1 is the natural input within Corollaries
  41-43; a 39/17 claim would otherwise have to carry a zeta-specific large-value input at tau ~ 34/13 or a zero-detection device
  outside Corollary 43's shape. I did not look at the repository.
  Cross-check from bb's review (REVIEW_L1.md f5abcfef; cited, not verified by me against the repository): the external repository's
  large-value input is max(2 - 2s, 18/7 + 6t/7 - 4s); at t = 17/13 its tau-term is 18/7 + 102/91 - 4s = 48/13 - 4s, and
  48/13 - 4s <= 3 - 3s iff s >= 9/13. So that input implies C1 on (9/13, 46/65), as the blind analysis above predicted (the arithmetic
  18/7 + (6/7)(17/13) = 48/13 and 48/13 - 3 = 9/13 I re-did exactly).

----------------------------------------------------------------------------------------------------------------------
## 3. The additive-energy side (CITED-READ, with the exact consequence PROVED)

GM Lemma 1.7 (from Heath-Brown's Theorem 1.6, for T^{2/3} <= N <= T): E(W) <= |W|^3 N^{1-2s+o(1)} + |W|^2 N^{2-2s+o(1)}; GM Prop. 11.1
(T^{3/4} <= N <= T): E(W) <= |W| N^{4-4s} + |W|^{21/8} T^{1/4} N^{1-2s} + |W|^3 N^{1-2s}, up to T^{o(1)}. GM footnote 2 and l.216:
Theorem 1.6 is "essentially sharp" for N in [T^{2/3}, T]. Exact consequence: at the Montgomery size |W| = N^{2-2s} the second term of
Lemma 1.7 equals |W|^3, i.e. Lemma 1.7 allows (and the AP-blocks set of section 4 realises) maximal energy; and Prop. 11.1's first term
|W| N^{4-4s} equals |W|^3 (N^{2-2s}/|W|)^2, which is the energy of a disjoint union of |W|/N^{2-2s} Montgomery-extremal clusters.
So for |W| > N^{2-2s} the known energy bounds cannot exclude "many disjoint extremal clusters", while Montgomery's conjecture says such
|W| does not occur at all. The energy route therefore cannot by itself certify anything in the gap region; GM's gain comes from the
affine-equidistribution step (Prop. 9.1), whose two extremal examples are the random set and the 1/T-neighbourhood of rationals r/s with
r, s ~ B (GM l.1858-1875, CITED-READ).

----------------------------------------------------------------------------------------------------------------------
## 4. Structured examples, COMPUTED (lv_examples.py; lv_analyze.out; lv_tail.out)

Protocol. N in {512, 1024, 2048, 4096}, tau in {1, 1.25, 1.5, 1.75, 2} with N^tau <= 3e6, D(t) evaluated on the grid t = k/4 in [0, N^tau]
(36 samples per shortest period of D(t) e^{-it log N}); W_s = greedy left-to-right maximal 1-separated subset of {t: |D(t)| >= N^s};
E(W) = ordered quadruples with |w1 + w2 - w3 - w4| <= 1 after rounding to integers (so E <= ~3|W|^3; computed when |W| <= 12000).
Exponents are the log-log slope of |W| across the four N at fixed (s, tau) (three octaves): indicative only, 1/log N ~ 0.12-0.16.
Baseline: random signs b_n = +-1. For N <= 4096 the threshold N^s is only N^{s-1/2} = 2-3.5 rms for s <= 0.65, so counts there are
Gaussian-tail noise (random signs give 429 hits at s = 0.65, tau = 2, N = 512); only s >= 0.7 is informative, and at s >= 0.8 almost
nothing is large at these N. 19 coefficient rules; the blocks families run at design exponents 0.6, 0.7, 0.75:
  random_signs; unit (b_n = 1); blocks_generic / blocks_AP / blocks_generic_zeta (GM footnote 1 with t_j generic / in AP / on half the
  blocks); legendre_q~N, complexchar_q~N (primitive characters mod a prime q ~ 2N); legendre_q~sqrtN; addchar_irrational e(n(sqrt2-1));
  addchar_rational e(n/q), q ~ sqrt N; quadphase e(n^2/q), q ~ 2N and q ~ sqrt N; smooth-number supports (y = N^{1/2}, N^{0.3}); mobius;
  liouville; AP supports (q ~ sqrt N, N^{1/4}); a 2-dimensional GAP support.

4.1 The blocks construction attains Montgomery's lower bound and nothing more (PROVED asymptotically by GM footnote 1 / TTY Lemma 29;
here COMPUTED at small N). At s = design = 0.7: counts 147-324 (N = 512..4096) essentially independent of tau in [1, 2]
(e.g. N = 4096: 324, 231, 361, 356 for tau = 1, 1.25, 1.5, 1.75; N^{2-2s} = 147, 12 blocks), N-slope 0.56-0.60 against 2 - 2s = 0.60;
at s = 0.75 (design 0.75): slope 0.50-0.62 against 0.50; at s = 0.7 with design 0.75: slope 0.57-0.59. The design-0.6 family at
s = 0.6 shows tau-growth (629 -> 22252 at N = 1024 for tau 1 -> 2) because N^{0.6} = 64 is only 2 rms: tail noise, not structure.
Energy: AP-blocks E/|W|^3 = 0.45-0.80 and E/HB17 = 0.97-2.7 (HB17 = the Lemma 1.7 right side): the known energy bound is saturated,
up to constants, by the AP-structured Montgomery-extremal sets, as section 3 predicts; generic-phase blocks E/|W|^3 = 0.08-0.21,
E/HB17 = 0.26-0.39 (energy ~ |W|^3 / J, J = number of blocks). Random sets would have E/(|W|^4/T) ~ 1; the blocks sets have
E/(|W|^4/T) = 34-3000.

4.2 Characters, Liouville, unit: counts proportional to T at fixed N, an exponential value tail, not clustering. At s = 0.7 the character
polynomials mod q ~ 2N give |W| = 60 (tau 1.5) -> 635 (tau 1.75) at N = 4096 and 39 -> 231 -> 1160 at N = 1024 (tau 1.5, 1.75, 2):
|W| ~ p_N T with p_N(0.7) = 2.4e-3, 1.3e-3, 5.3e-4, 3.1e-4 for N = 512..4096, i.e. the fraction of unit cells where |D| >= N^{0.7} is
stationary in t. Across the thresholds s = 0.55..0.75, log p is linear in x = N^{s-1/2} = threshold/rms (R^2 = 0.994-0.998, slope -1.5
to -1.9) and NOT in x^2 (R^2 = 0.94-0.98), while random signs give exactly the Gaussian p = e^{-x^2} (R^2 = 1.000, coefficient
-0.93..-1.02) and Moebius is Gaussian-like. Liouville behaves like the characters (slope -1.5..-1.7). An exponential tail
P(|D| >= x rms) ~ e^{-c x} is what a product of two Gaussian-size factors gives, as the functional-equation / Gauss-sum structure of
sum chi(n) n^{it} suggests (FROM MEMORY as an explanation; the fit itself is COMPUTED). Consequence: |W| ~ T exp(-c N^{s-1/2}), which is
N^{-omega(1)} T asymptotically and so consistent with Montgomery, but at N <= 4096 and s = 0.7 the exponent c N^{0.2} is only 6-8, so the
counts look like |W| ~ T/N (power-law fit of p_N: exponent -1.0). The N-slopes 0.75-1.1 that lv_analyze flags for these families at
tau >= 1.75 are this finite-N tail, not evidence about LV. The unit polynomial's large values sit at t <= N^{1-s} (Euler-Maclaurin,
|D| ~ N/t), count ~ N^{1-s} < N^{2-2s}, independent of tau.

4.3 Everything else (additive characters, quadratic phases, smooth and AP/GAP supports, Moebius) stays at or below the random baseline
at s >= 0.7, or at O(1) counts (quadphase q ~ 2N: 85-140 at s = 0.7, slope 0.22, flat in tau; q ~ sqrt N: 5 hits).

4.4 Conclusion of the computations (COMPUTED, indicative). No structured example exceeds the Montgomery scale N^{2-2s} other than
through the finite-N tails of 4.2. The known upper bounds are tight on examples only at tau <= 1 (MVT, where Montgomery is known) and
the lower bound is tight on the blocks family; in between, for tau > 1 and s <= 3/4, the region N^{2-2s} < |W| <= N^{known LV} contains
no example. The gap to Montgomery's conjecture is "real" in the sense of being unproven and unwitnessed on either side: the examples
cannot tell MVT/GM from the truth, so they give no steer on which known bound is closer. This is the expected picture if the conjecture
is true; it is also exactly why the energy route of section 3 cannot help in the gap.

----------------------------------------------------------------------------------------------------------------------
## 5. Candidate new inputs, stated precisely (CONJECTURED; not proved; not scored against KT-LV1)

C1 (a sufficient input for a uniform 39/17, and by Heuristic 54 the natural one within Cor. 41-43; from 2.3): LV(s, 17/13) <= 3 - 3s
for 9/13 <= s <= 46/65. By Corollary 43 (tau0 = 17/13, (33)
vacuous) this gives A(s) <= 39/17 on [9/13, 46/65] and hence, with Table 2 elsewhere, sup A = 39/17 (= Ingham at 9/13 = GM at 46/65);
PROVED conditional on C1 (lv_extra F2). C1 strengthens the known bound by at most N^{1/130}. I know no method for it.

C1' (a clean shape containing C1): LV(s, t) <= max(2 - 2s, t + 22/13 - 3s) for 9/13 <= s <= 46/65, i.e. |W| << N^{2-2s} + T N^{22/13-3s}.
Checks (lv_extra F2, exact): its tau-term has sigma-slope -3, between MVT's -2 and GM's -4; it coincides with MVT at s = 9/13 and with GM
at s = 46/65 (so it is new only strictly inside); its threshold tau0 = 17/13 is independent of s; it respects Lemma 29 and the trivial
bound; on [34/39, 17/13] it satisfies (32) with tau0 = 17/13 at both endpoints, so A <= 39/17 on the range. Nothing in sections 1-4
suggests a proof; the examples are silent in the gap (4.4).

C2 (what the same arithmetic says for any target on GM's range): to get A(s) <= 15/(3 + 5s) - delta on 7/10 <= s <= 19/25 one needs
LV(s, t) <= (3 - 3s) t/tau0* with tau0* = 3/(15/(3+5s) - delta) on the window of 2.1, i.e. an improvement of GM's tau-term by
about delta (3+5s)^2/75 at t = tau0*; the same via Prop. 3.1 means |W| <= T N^{(12-20s)/5 - epsilon} at T = N^{6/5}, or a loss-free
argument for T in (N^{6/5}, N^{s+3/5}] that beats subdivision.

What any candidate must meet (noted, not scored): KT-LV1 v2 item 4 - large-value estimates are coefficient-agnostic, so the zeta-step of
any density bound derived from C1/C1'/C2 through Corollary 43 is unchanged from TTY Lemma 39's proof (l.1273-1430, CITED-READ):
Type I uses sum_{n<=T} n^{-rho} << T^{-1/2} at a zero (Ivic Thm 1.8) and the van der Corput B-process / approximate functional equation;
Type II multiplies by the mollifier over m <= T^{delta2/2} and needs 1 + sum a_n n^{-s} = o(1) with a_n << T^{o(1)}, which is Moebius
inversion of the Euler product: this is the step a candidate must show false on DH/EP (no Euler product: the Dirichlet inverse has no
<< n^{epsilon} coefficients since DH has zeros with Re s > 1, PLAN section C), on H = zeta P(3^{-s}) and F_z (local-root bound: the
inverse of P(3^{-s}) with inverse root |T| = 0.38249 has coefficients ~ n^{log(1/0.38249)/log 3} = n^{0.875}, so a_n is not << n^{epsilon};
the 0.38249 is bb's number quoted in PLAN, FROM the PLAN not recomputed), and on Gdiv at R. Item 5: C1' is weaker than Montgomery's
conjectured bound everywhere (max with 2 - 2s), so no extremal example is contradicted. Item 2: C1 is a coefficient-agnostic statement
about Dirichlet polynomials and uses no conditional input; a proof would have to be too. Item 0: the comparison is on [1/2, 0.874957];
C1 touches only (9/13, 46/65). Item 3: all numbers above are exact rationals; the decisive ones (9/13, 46/65, 17/13, 1/130, 42/55,
the Table 2 crossovers) are two-line algebra for bb or a norm_num for L3.

----------------------------------------------------------------------------------------------------------------------
## 6. What is NOT established

- No new large-value estimate is proved; C1, C1', C2 are shapes, not theorems, and I have no method for them.
- Bourgain's Theorem 32 entered only through the ANTEDB-optimised polytopes (code, not paper); one polytope row is anomalous (section 0).
  The Bourgain-dependent entries in 1.3 (s >= 17/22) are therefore CITED-READ-from-code and should be re-derived by L2 with expdb.
- The Ivic 11.4 and Bou02 pieces of Table 2 were taken from TTY's table (CITED-READ) and L0's crossovers; their proofs were not read, so
  "zeta-specific input at work" (1.3 (ii)) is an inference from the arithmetic (known LV at tau0 exceeds 3 - 3s), not from their proofs.
- The computations are at N <= 4096; exponents have resolution ~0.1 and the s <= 0.65 counts are noise. The exponential-tail
  explanation in 4.2 is a fit (R^2 given) plus a FROM MEMORY mechanism; it is not proved.
- Heuristic 54 is a heuristic (TTY say so); "binds" in 1.3 means "the known LV bound at tau0 equals 3 - 3s", a statement about the
  known inputs and Corollary 43, not a proof that no other route exists.
- L0's baseline.md was not available; the Davenport-Heilbronn strip citation is taken from PLAN section C as stated there.
- Not RH: a sharper A(sigma) is a count o(T) of possible zeros, never zero.

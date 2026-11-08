# MQ-1 / M1: the quantitative target, the critical configuration, the literature, the loss budget (2026-10-18)

> **Erratum 1 (2026-10-18, added by the lead with the user's approval; body below unchanged; pre-erratum copy
> out/target_pre_erratum1.md, md5 0cd36fe1).** Section 2.5's level and cell count are the GM-case numbers (valid only when
> t = s + 1/2), not the window's. In the window, at level |W|/M = N^{8/13} the L2 cap T|W|/A^2 (= N^1 at (9/13, 17/13)) is below the
> L4 cap N^{16/13}, so N^{16/13} cells are not attainable; the energy-critical level is A_E = |W|^{3/2} T^{-1/2} = N^{19/26} at
> (9/13, 17/13), on B^2 = N^{10/13} = T^{10/17} cells with B = N^{5/13} = T^{5/17} (= N^{2s-1}), so read "B ~ T^{8/17}" as T^{5/17}
> and "N^{16/13}" in sections 2.5 and 5 accordingly. Found by M2 (mq1/M2/attempt.md fad5e540, section 2.2; farey.py d3c643be).
> No conclusion of this memo changes: its statements on S3's excesses, (E*), the large sieve and Chang's lemma are made at the level
> of the S3 terms, which do not depend on the level split.

Track M1 of round MQ-1 (lead: the Riemann researcher session; KT-MQ1 v2 IN FORCE, PLAN.md Addendum 1). Written by the M1
session: AI work, UNREVIEWED until bb (the Riemann Auditor) records it; not an operator read-back.

conjecture1_proved = False. Nothing here is progress on RH: a zero-density exponent A(sigma) bounds N(sigma, T) by T^{A(1-sigma)+o(1)},
never by 0 (CORE's (W)). This memo scores nothing; it fixes the target M2 would have to hit, and says what is known about it.

Labels on every claim: PROVED (derivation here, or a trivial consequence of a cited theorem), CITED-READ (location given; read in
this session in the text extractions under lv1/L0/papers/ or in the web source named), COMPUTED (exact arithmetic in
out/target.py, output out/target.out), FROM MEMORY (not read in this session; unverified), CONJECTURED (a shape, not a theorem).
Web sources were read at abstract / first-page level unless a theorem number is quoted; where only an abstract was read I say
"abstract". Two PDFs were fetched and converted with pdftotext (Konieczny arXiv 2103.02289; Moody arXiv math/0002020); quotes from
them are CITED-READ with their theorem numbers.

Not read, not used: the external Lewko repository (KT-MQ1 v2 Q1: target only). Its large-value input enters below ONLY as
transcribed on the record by L0 (baseline.md dd260879, section 8.2: LV <= max(2 - 2s, 18/7 + 6t/7 - 4s) for 6/5 <= t <= 5/3) and
cross-checked by bb (REVIEW_L1 f5abcfef, quoted in L1 2.3), labelled "kernel-checked at ee2a8a32, not refereed".

Scripts: out/target.py (Fractions only, no numpy, no BLAS) -> out/target.out. Python /usr/bin/python3 3.9.6. No Lean, no git.

Inputs on the record used throughout (all CITED-READ unless stated):
  TTY = Tao-Trudgian-Yang arXiv 2501.16779 (papers/2501.16779.txt): Def. 27 (LV), Thm 31 (MVT: LV <= max(2-2s, 1+t-2s), l.922),
    (13) Huxley, (14) Heath-Brown, (15) Jutila_k, (16) Guth-Maynard (l.938-954), Thm 32 (Bourgain, l.960-1025), Lemma 28, Lemma 33,
    Cor. 43 (l.1529-1537), Heuristic 54 (l.1933-1937), Section 7 (energy exponents, l.2085-2135), Thm 63 (Heath-Brown relation).
  GM = Guth-Maynard arXiv 2405.20552 (papers/2405.20552.txt): Thm 1.6 = Heath-Brown [HB] JLMS 1979 (l.205-213), Lemma 1.7 (l.231-236),
    Prop. 6.1 (l.968-971), Prop. 8.1 (l.1551-1555), Prop. 9.1 and its Remark (l.1819-1878), Prop. 10.1 and proof (l.2285-2412),
    Prop. 11.1 and its Remark (l.2438-2466), Prop. 11.2 (l.2468-2474), the critical-case Remark (l.3204-3219), references (l.3331-3348).
  L1 largevalues.md (cb4d6a98): the exact LV map (sections 1-2), the energy consequence (section 3), the examples (section 4), C1/C1'.
  L0 baseline.md (dd260879): GM architecture (1.4), stated limits (1.5), Table 2 (2.3), the external repository's claimed input (8.2, 8.4).

----------------------------------------------------------------------------------------------------------------------
## 1. The quantitative target, in exact rationals (COMPUTED; closed forms PROVED by two-line algebra, asserted in the script)

Setting (TTY Def. 27). D(t) = sum_{N<n<=2N} b_n n^{it}, |b_n| <= 1; W subset of an interval of length T = N^{tau}, 1-separated,
|D| >= N^{sigma} on W; LV(sigma, tau) = the least rho with |W| << N^{rho+o(1)} for all such patterns. Cor. 43: if
  (32)  LV(s, t) <= (3 - 3s) t / tau0*   for 2 tau0*/3 <= t <= tau0*,   and (33) [vacuous iff tau0* <= 3/2],
then A(s) <= 3/tau0*. Sufficiency only; Heuristic 54 says (32) at t = tau0* is the natural bottleneck.

### 1.1 Target (a): below sigma = 9/13, against the mean-value theorem

Write the target as A* = 39/17 - delta, 0 < delta <= 5/17 (delta = 5/17 is the density hypothesis A* = 2). Then, exactly,

  tau0*(delta)    = 3/A* = 51/(39 - 17 delta)                      [17/13 at delta = 0; 3/2 at delta = 5/17; (33) vacuous for all delta <= 5/17]
  sigma2(delta)   = 2 - tau0* = (27 - 34 delta)/(39 - 17 delta)      [the point where Ingham 3/(2-s) = A*; 9/13 at delta = 0]

(i) The sigma-range. Ingham's 3/(2 - s) is increasing and exceeds A* exactly on s > sigma2(delta). So A* < 39/17 uniformly requires
   a NEW bound below MVT on (sigma2(delta), 9/13] (and the companion (b) above 9/13); the published record there is MVT alone
   (L1 1.1: nothing beats MVT for s <= 7/10 at any tau > 1; re-checked on a 41 x 41 grid of the delta = 1/100 window against
   Thm 31, (13), (14), (15) k <= 8, (16): 0 published bounds below MVT, out/target.out A').

(ii) The tau-window at a given s in (sigma2, 9/13]. MVT satisfies (32) for t <= tau_fail and fails for t > tau_fail, where
   tau_fail(s, delta) = (2s - 1) tau0* / (tau0* - 3 + 3s).            [check: delta = 0, s = 7/10 gives 68/53, L1's value]
   The window of the needed estimate is t in (tau_fail(s, delta), tau0*(delta)]; the required bound is LV(s, t) <= (3 - 3s) t/tau0*.

(iii) The size of the improvement at the critical t = tau0* (the Heuristic-54 bottleneck). MVT gives |W| << N^{1 + tau0* - 2s};
   needed |W| << N^{3 - 3s}; the deficit is
   kappa(s, delta) = (1 + tau0* - 2s) - (3 - 3s) = s - sigma2(delta),  linear in s, 0 at sigma2, maximal at s = 9/13:
   kappa_max(delta) = 9/13 - sigma2(delta) = 289 delta / (13 (39 - 17 delta)) = (17^2/(13 . 39)) delta (1 + O(delta)) = 0.570 delta (1 + O(delta)).
   So the needed estimate at (9/13^-, tau0*) is a power saving N^{-kappa}, kappa <= 0.57 delta, over MVT; in terms of T = N^{tau0*}
   it is T^{-kappa/tau0*} = T^{-0.436 delta (1+O(delta))}.

   Table (out/target.out A):
     delta      A*           tau0*          sigma2            kappa_max        kappa_max/delta
     1/1000     38983/17000  51000/38983    26966/38983       289/506779       0.5703
     1/100      3883/1700    5100/3883      2666/3883         289/50479        0.5725
     1/50       1933/850     2550/1933      1316/1933         289/25129        0.5750
     1/20       763/340      1020/763       506/763           289/9919         0.5827
     1/10       373/170      510/373        236/373           289/4849         0.5960
     5/17 (DH)  2            3/2            1/2               5/26             0.6538
   Windows at s = 9/13: delta = 1/100: t in (2125/1642 = 1.29415, 5100/3883 = 1.31342]; delta = 1/1000: (21250/16267, 51000/38983].

(iv) The clean statement M2 would have to prove (CONJECTURED shape; sufficient for A* by Cor. 43 with Table 2 elsewhere and the
   companion (b)): for every s in (sigma2(delta), 9/13] and every t in (tau_fail(s, delta), tau0*(delta)],
     (C_delta)   LV(s, t) <= (3 - 3s) t / tau0*(delta),      in particular   LV(s, tau0*) <= 3 - 3s = (1 + tau0* - 2s) - kappa(s, delta).
   This is Montgomery's conjectured bound 2 - 2s with the multiplicative loss N^{1-s} (TTY Heuristic 54's "3/2 loss"): the target sits
   N^{kappa} below MVT and N^{1-s} (= N^{4/13} at 9/13) above Montgomery. Scale of the tiny end: N^{kappa} with kappa <= 0.57 delta.

(v) Equivalent observation for the PUBLISHED record (PROVED, same algebra): any uniform improvement of 30/13 needs the same kind of
   estimate below 7/10 (Ingham reaches 30/13 at 7/10 from the left): sigma2'(delta') = 2 - 39/(30 - 13 delta'). The external 39/17,
   if it stands, moves the crossing from 7/10 to 9/13 but leaves the structural problem unchanged: beat MVT at tau just above 2 - s.

### 1.2 Target (b): the companion estimate just above 9/13

Two reference curves (Q1): the PUBLISHED record (Table 2: MVT/Ingham on (9/13, 7/10), GM 15/(3+5s) on [7/10, 19/25)), and the EXTERNAL
target curve 18/(7s + 3) on (9/13, 5/7] (kernel-checked at ee2a8a32, not refereed; from its claimed input LV <= max(2-2s, 18/7 + 6t/7 - 4s),
6/5 <= t <= 5/3, L0 8.2 / bb's cross-check in L1 2.3).

  sigma3_ext(delta) = (6 tau0* - 3)/7 = (189 + 51 delta)/(7 (39 - 17 delta))     [18/(7s+3) = A*;  9/13 at delta = 0]
  sigma3_gm(delta)  = (5 tau0* - 3)/5 = (138 + 51 delta)/(5 (39 - 17 delta))     [15/(3+5s) = A*;  46/65 at delta = 0]

Against the external curve: a bound below 18/7 + 6t/7 - 4s is needed on [9/13, sigma3_ext(delta)), window t in (tau_fail_ext, tau0*] with
  tau_fail_ext(s, delta) = (4s - 18/7) / (6/7 - (3 - 3s)/tau0*),
and the deficit at tau0* is sigma3_ext(delta) - s, maximal at s = 9/13: 1734 delta/(91 (39 - 17 delta)) = 0.489 delta (1 + O(delta)).
  delta = 1/100: range [9/13, 18951/27181 = 0.69722), window at 9/13: (7650/5969 = 1.28162, 5100/3883], deficit 1734/353353 = 0.00491.
The external tau-term beats MVT only for t > 11 - 14s (bb, re-verified: equality at s = 9/13 gives t = 17/13), so for s < 9/13 MVT is the
bound to beat and for s > 9/13 (at t near 17/13) the external bound is; the two deficits are equal (zero) at s = 9/13 and grow linearly
away from it with slopes 1 (MVT side) and -1 (external side) in s.

Against the published record: for small delta the companion range (9/13, sigma3_ext) lies inside (9/13, 7/10), where the published bound
is still MVT; so against the published record the companion estimate is the SAME MVT-beating statement (C_delta) continued to
s in (9/13, 7/10), with kappa(s) = s - sigma2(delta) now larger; and on [7/10, sigma3_gm(delta)) a bound below GM's t + 12/5 - 4s with
deficit at tau0* equal to sigma3_gm(delta) - s (L1 2.3's C1 at delta = 0: 1/130 at 7/10). Both records must be reported (Q1).

### 1.3 What is NOT part of the target

Lemma 28 subdivision cannot supply (C_delta) from a bound at a smaller t: LV(s, t) <= LV(s, t1) + t - t1 while the target grows only as
(3 - 3s)/tau0* < 1 per unit of t (12/13 < 17/13 at delta = 0). So the estimate has to be proved at t in the window itself, at least at
t = tau0*. (PROVED, trivial.)

----------------------------------------------------------------------------------------------------------------------
## 2. The critical configuration of MVT in the window, and what is known about it

Below 9/13 the bound to beat is MVT (KT-MQ1 v2 section B). Suppose MVT were sharp at (s, t) in the window: a 1-separated W with
|W| = N^{1 + t - 2s - o(1)} = T N^{1 - 2s - o(1)} on which |D| >= N^s.

2.1 Mass concentration (PROVED from the statement of TTY Thm 31 / the Montgomery-Vaughan mean value theorem, FROM MEMORY for the
    constant): sum_{w in W} |D(w)|^2 << (T + N) N log N for 1-separated W, while here sum_W |D|^2 >= |W| N^{2s} = T N^{1 - o(1)}. So
    an MVT-sharp W carries all of the mean-square mass of D up to N^{o(1)}: |D|^2 ~ N^{2s} on W and D is negligible (in L^2) off the
    1-neighbourhood of W. The density |W|/T = N^{1-2s} tends to 0 (N^{-5/13} at 9/13): W is a sparse finite set, not relatively dense
    (bb's point in section D of the plan; the Delone/Meyer notions do not apply literally).

2.2 Moments do not exclude it (PROVED; out/target.out E). The MVT applied to D^k (length N^k, coefficients << N^{o(1)}, sum of squares
    << N^{k+o(1)}) gives |W| N^{2ks} << (T + N^k) N^{k+o(1)}, i.e. at MVT size the constraint t <= (2k - 1) - (2k - 2)s for t <= k. The
    binding case is k = 2: t <= 3 - 2s (= 21/13 at 9/13), satisfied throughout the window (t <= 4/3). Higher k are weaker.

2.3 THE ENERGY IS FORCED TO THE RANDOM FLOOR (PROVED from GM Prop. 11.1, CITED-READ l.2438-2445, hypotheses: |b_n| <= 1, W 1-separated
    in an interval of length T, |D| >= N^s on W, T^{3/4} <= N <= T, i.e. 1 <= t <= 4/3; the window (tau_fail, tau0*] subset (1.28, 1.32]
    is inside). Prop. 11.1: E(W) ⪅ |W| N^{4-4s} + |W|^{21/8} T^{1/4} N^{1-2s} + |W|^3 N^{1-2s}. At |W| = T N^{1-2s}:
      term3 = |W|^3 N^{1-2s} = |W|^4 / T   (identically);
      term1 = |W| N^{4-4s} <= |W|^4/T  iff  t >= s + 1/2   (31/26 = 1.192 at s = 9/13);
      term2 <= |W|^4/T  iff  |W| >= T^{2/3}, i.e. t/3 + 1 - 2s >= 0 (true in the window).
    GM state the same substitution in their Remark (l.2456-2460: "(N/T)^2 |W|^3 + (|W|^{5/8} T^{-6/8}) |W|^3 + |W|^4/T ... The final
    term corresponds to the additive energy of a random set"). Conversely E(W) >= |W|^4/(2T+1) for every W in an interval of length T
    (PROVED: with r(x) = #{(w1, w2): w1 + w2 in [x, x+1)}, pairs in the same unit cell satisfy |w1 + w2 - w3 - w4| < 1, so
    E >= sum_x r(x)^2 >= (sum_x r(x))^2/(2T + 1) = |W|^4/(2T + 1) by Cauchy-Schwarz). Hence:

    (E*)  For s + 1/2 <= t <= 4/3 and every MVT-size large-value set,  E(W) = N^{o(1)} |W|^4 / T  exactly.

    Over the whole gap region N^{3-3s} <= |W| <= N^{1+t-2s} at t = tau0* the same bound gives E(W) <= N^{kappa + o(1)} |W|^4/T with
    kappa = s - sigma2(delta) <= 0.57 delta (COMPUTED, out/target.out B: excess 289/50479 at delta = 1/100, s = 9/13, |W| = N^{3-3s}; 0 at MVT
    size). In energy-ratio terms K_E := |W|^3/E(W) >= N^{2s - 1 - kappa} >= N^{5/13 - 0.57 delta}: astronomically far from "high energy".

    Consequence for KT-MQ1 v2 section B's alternative "justify why high energy is forced there": it is FALSE; the opposite is a theorem.
    The MVT-critical configuration below 9/13 is a random-energy configuration, like Guth-Maynard's (GM l.3204-3219: at their critical
    case E ~ |W|^{5/2} ~ |W|^4/T1, "a random set W would have E(W) ~ |W|^4/T1"). The high-energy side of any energy dichotomy is EMPTY
    in the window; the "random-energy side" is the whole problem (section 5).

2.4 In GM's machinery (PROVED exponent arithmetic from Props. 6.1, 10.1, 11.1 and GM Lemma 4.2's |W| << N^{2-2s} + N^{1-2s}(S1+S2+S3)^{1/3};
    out/target.out D). A hypothetical W of size N^rho is refuted iff S1 + S2 + S3 < N^{3 rho + 6s - 3}. At the MVT configuration with
    E at the floor, GM's two S3 terms EXCEED the refutation threshold by
      affine term  T^2 |W|^{3/2}:              N^{(t + 3 - 6s)/2}        (= N^{1/13} at (9/13, 17/13); N^{3/130} = T1^{1/52} at t1 = 6/5)
      energy term  T N |W|^{1/2} E^{1/2}:      N^{(7 - 10s)/2}           (= N^{1/26} at s = 9/13, independent of t; 0 at s = 7/10)
    (closed forms verified symbolically at s in {9/13, 7/10, 2/3}, t in {6/5, 17/13}). At s = 7/10, t1 = 6/5 both excesses vanish: GM = MVT,
    their critical case. S2 (Prop. 6.1) is within the threshold for k = 3 in the window (excess -1/13 at (9/13, 17/13)), borderline for k = 4.
    So GM's method, as published, falls short of MVT itself at s = 9/13 by N^{1/26} (energy term) and N^{3/130}-N^{1/13} (affine term,
    depending on the subdivision scale), before any improvement over MVT is attempted. This is the known fact "GM beats MVT only for
    s > 7/10" (L1 1.2) made local to the terms. The energy term's excess cannot be removed by a better energy bound: E is already at its
    floor (E*). It can only be removed by improving Prop. 10.1's use of Prop. 9.1's second term M^4 ||f||_2^2 (the term tight for
    Farey-concentrated level sets, GM l.1858-1875) or by a different handle on S3.

2.5 The Fourier picture of the configuration (PROVED/COMPUTED from GM Lemmas 8.2, 8.3: ∫|R|^2 ~ |W|, ∫|R|^4 ~ E(W), R(v) = sum_W v^{it}):
    at MVT size with E = |W|^4/T, |R(v)| ~ |W|^{1/2} for typical v (square-root cancellation), and the level set U_A = {v ~ 1: |R(v)| >= A}
    with A = |W|/M, M = T/N, has measure <= E/A^4 = M^4/T, i.e. at most M^4 = (T/N)^4 cells of length 1/T. At (9/13, 17/13): A = N^{2-2s}
    = N^{8/13} (the Montgomery size, a coincidence of the arithmetic: |W| N/T = N^{2-2s}), |U_A| <= N^{-1/13}, at most N^{16/13} = T^{16/17}
    cells. Prop. 9.1's Farey extremal would put these cells at the rationals r/s with r, s ~ B, B^2 ~ N^{16/13}, B ~ T^{8/17} < T^{1/2}
    (the Remark's condition). GM's critical case has the same shape with B = T1^{1/3}. Both the large sieve (sum over 1/B^2-spaced
    frequencies of |R|^2 <= (T + B^2)|W|) and Chang's spectral lemma (FROM MEMORY: the (1/M)-large spectrum of a set of density nu in a
    cyclic group lies in the span of O(M^2 log(1/nu)) frequencies; here M^2 log(1/nu) ~ N^{8/13} log N, and the Farey spectrum
    {log r - log s : r, s ~ B} lies in the Z-span of the pi(2B) ~ N^{8/13}/log N numbers log p, p <= 2B) are consistent with the Farey
    configuration up to logarithms (COMPUTED). Soft tools do not exclude it.

2.6 What is known about MVT-extremal examples (CITED-READ): (i) for tau <= 1 MVT is sharp and equals Montgomery's bound; the extremal sets
    are the block constructions (GM footnote 1; TTY Lemma 29), which at AP-phases have MAXIMAL energy E ~ |W|^3 (L1 4.1) and at generic
    phases E ~ |W|^3/J; both exist only at tau <= 1 sizes. (ii) For tau > 1 and s <= 3/4 no example of size > N^{2-2s} is known (L1 4.4,
    COMPUTED at N <= 4096; GM Conjecture 1.5 says none exists). (iii) Therefore the MVT-critical configuration in the window is
    unwitnessed on either side: no example attains it, no theorem excludes it, and by (E*) if it exists it is additively pseudorandom at
    the 4-point level. Nothing about it is Meyer-like, approximate-group-like or model-set-like: those are high-energy / small-doubling
    structures, which (E*) forbids.

----------------------------------------------------------------------------------------------------------------------
## 3. Literature, read, with locations

Quasicrystal / Meyer / model-set side (infinite, relatively dense objects):
- Meyer, Algebraic numbers and harmonic analysis, North-Holland 1972 (book; CITED-SECOND via Konieczny [Mey72, Ch. II, Thm IV] and
  Moody's Theorem 1 [25]). Meyer 1995, "Quasicrystals, Diophantine approximation and algebraic numbers", in Beyond Quasicrystals
  (Springer): CITED at title level only (search result). The theorem (CITED-READ in Konieczny Thm 1.1, pdftotext of arXiv 2103.02289 v2,
  l.29-50): for A subset R^d relatively dense, the following are equivalent: (1) D^+(A - A) < infinity; (2) A - A uniformly discrete;
  (3) A uniformly discrete and A - A subset A + F, F finite; (4) A subset M + F with M a cut-and-project set (pi_1(Gamma ∩ (R^d x Omega)),
  Gamma a lattice in R^{d+e}, Omega bounded open) and F finite. "(2) => (3) was shown by Lagarias [Lag96, Thm 1.1] ... (1) => (3) by Lev and
  Olevskii [LO15, Lem. 8] ... (3) => (4) ... due to Meyer [Mey72, Chpt. II, Thm IV], see also [Moo97]." Every condition presupposes
  relative density; a finite sparse W (density N^{1-2s} -> 0) satisfies none of them non-vacuously.
- Lagarias, "Meyer's concept of quasicrystal and quasiregular sets", Comm. Math. Phys. 179 (1996) 365-376 (CITED-READ, abstract via
  Springer/ProjectEuclid search result): Meyer set (Delone, Lambda - Lambda subset Lambda + F) = Galiulin's quasiregular set (Lambda and
  Lambda - Lambda both Delone). Lagarias, "Geometric models for quasicrystals I. Delone sets of finite type", Discrete Comput. Geom. 21
  (1999) 161-191 (abstract): the hierarchy finitely generated / finite type / Meyer.
- Moody, "Meyer sets and their duals", in The Mathematics of Long-Range Aperiodic Order (1997) 403-442 (title; CITED-SECOND via Konieczny
  [Moo97] and Moody 2000 [27]). Moody, "Model sets: a survey", arXiv math/0002020 (CITED-READ, pdftotext): definition of a cut and project
  scheme and model set Lambda(W) = {pi_1(x) : x in L~, pi_2(x) in W} with W1 (W nonempty, W = closure of its interior, compact) (l.150-158);
  "A Delone set satisfying (6) [Lambda - Lambda uniformly discrete] is called a Meyer set" (l.244); Theorem 1 ([25] = Meyer): "Any Meyer
  set is a Delone subset of some model set" (l.249); Theorem 12 [36]: "Any regular model set has pure point spectrum" (l.807), the Bragg
  spectrum being the point part of the Fourier transform of the autocorrelation (l.795-801).
- Bombieri-Taylor, "Which distributions of matter diffract? An initial investigation", J. Physique 47 (1986) Colloq. C3, C3-19-C3-28; and
  "Quasicrystals, tilings, and algebraic number theory: some preliminary connections", Contemp. Math. 64 (1987) (FROM MEMORY for the
  second; the first CITED at abstract level via a search result: the Pisot restriction for pure point diffraction of substitutions).
- Bjorklund-Hartnick, "Approximate lattices", Duke Math. J. 167 (2018) 2903-2964, arXiv 1612.09246 (CITED-READ abstract): uniform
  approximate lattices = approximate subgroups (in Tao's sense) of lcsc groups that are uniformly discrete and relatively dense,
  generalising lattices and Meyer sets. Machado, "Approximate lattices and Meyer sets in nilpotent Lie groups", Discrete Analysis 2020,
  arXiv 1810.10870 (abstract): uniform approximate lattices in nilpotent Lie groups are subsets of model sets. Machado, "The structure
  of approximate lattices in linear groups", arXiv 2306.09899 v2 (abstract): structure theorem in all linear algebraic groups over local
  fields. Machado, "Small doubling for discrete subsets of non-commutative groups and a theorem of Lagarias", arXiv 2304.12509 (abstract):
  Lagarias' criterion (relatively dense, X - X uniformly discrete => approximate lattice) generalised via "a method of Tao regarding
  small doubling for finite subsets". All of these are structure theorems for RELATIVELY DENSE infinite sets.
- Konieczny, "Characterisation of Meyer sets via the Freiman-Ruzsa theorem", arXiv 2103.02289 v2 (2023; preprint, no journal shown;
  CITED-READ pdftotext): proves Meyer's Theorem 1.1 from the Freiman-Ruzsa theorem (Thm 2.2: torsion-free abelian, |A + B| <= Kn =>
  a proper symmetric GAP Q of rank O_K(1), |Q| = O_K(n), Q subset 2A - 2A, A subset F + Q, |F| = O_K(1)) plus Macbeath's theorem on the
  torus; and the QUANTITATIVE Theorem 1.3 (l.88-91): "Suppose that A subset R^d is relatively dense and D^+(A - A) < K D^-(A) for some
  K >= 2. Then A subset M + F, where F is a finite set and M is a cut-and-project set with at most O((d + log K)^7) internal
  dimensions. The exponent 7 is not optimal, and can be replaced with any value strictly larger than 6." This is the only quantitative
  finitary-to-Meyer bridge I found; its loss is in the internal dimension, hence exponential in (log K)^{6+} in the sizes.

Additive-combinatorics side (finite sets; the chain of KT-MQ1 v2 section D):
- Balog-Szemeredi (Combinatorica 1994) and Gowers (GAFA 1998/2001): FROM MEMORY (the original BSG with K^{O(1)} losses).
  Schoen, "New bounds in Balog-Szemeredi-Gowers theorem", Combinatorica 35 (2015) 695-701 (CITED-READ abstract): E(A) = kappa |A|^3 =>
  A' subset A with |A'| >> kappa |A| and |A' - A'| << kappa^{-4} |A'|. Reiher-Schoen, "Note on the theorem of Balog, Szemeredi, and
  Gowers", arXiv 2308.10245 / Combinatorica 2024 (CITED-READ abstract): E(A) >= |A|^3/K => A' with |A'| >= (1 - eps) K^{-1/2} |A| and
  |A' - A'| <= O_eps(K^4 |A'|), stated as optimal for the subset size.
- Freiman in Z: Chang, "A polynomial bound in Freiman's theorem", Duke 113 (2002) 399-419 (CITED-READ, statement via search result and
  the author's PDF listing): |A + A| < alpha |A| => A in a proper progression of dimension d <= [alpha - 1] and log(|P|/|A|) <
  C alpha^2 (log alpha)^3. Schoen, "Near optimal bounds in Freiman's theorem", Duke 158 (2011) 1-12 (CITED-READ abstract): dimension at
  most K^{1 + C (log K)^{-1/2}}, size at most exp(K^{1 + C (log K)^{-1/2}}) |A|. Green-Ruzsa, "Freiman's theorem in an arbitrary abelian
  group", JLMS 75 (2007) 163-175, arXiv math/0505198 (CITED-READ abstract): coset progression of dimension d(K), size f(K)|A| in any
  abelian group (d, f polynomial resp. exponential in K: FROM MEMORY for the shape). Sanders, "On the Bogolyubov-Ruzsa lemma", Analysis
  & PDE 2012 (CITED via search results / Lovett's exposition): 2A - 2A contains a proper symmetric GAP of rank d = log^{6+o(1)} K and
  size >= 2^{-d} |A|; Konyagin's refinement d = log^{3+o(1)} K (CITED-SECOND via Sanders, "The structure theory of set addition
  revisited", Bull. AMS 50 (2013) 93-127, search result). Raghavan, "Improved bounds for the Freiman-Ruzsa theorem", arXiv 2512.11217
  (Dec 2025, rev. Feb 2026; UNREFEREED; CITED-READ abstract): |A + A| <= K|A| => A covered by exp(C_eps log(2K)^{1+eps}) translates of a
  convex coset progression of dimension and size-exponent C_eps log(2K)^{1+eps}; "nearly" PFR.
- Polynomial Freiman-Ruzsa: Gowers-Green-Manners-Tao, "On a conjecture of Marton", Annals of Math. 201 (2025) 515-549 (CITED-READ
  abstract): Marton's conjecture (PFR) in characteristic 2, extending to odd characteristic; bounded-torsion groups in their follow-up
  (FROM MEMORY). In Z / torsion-free groups PFR remains OPEN as far as the refereed record goes; the conjecture there (FROM MEMORY,
  Green's notes): |A + A| <= K|A| => A covered by K^{O(1)} translates of a GAP of dimension O(log K) and size <= |A|. Flag: arXiv
  2512.04433 (Kazemi Moghadam, Dec 2025, unrefereed) claims "PFR for Z and Z/NZ" but its abstract's conclusion ("a subgroup H of index at
  most K^{O(1)} such that A is contained in at most K^{O(1)} cosets of H") is vacuous for Z (take H = Z): not usable as stated.
- Bourgain's large values with energy: TTY Theorem 32 [Bou00] (CITED-READ, l.960-1025): the parameters alpha_1, alpha_2 and the pieces
  (17) rho <= max(alpha2 + 2 - 2s, -alpha2 + 2t + 4 - 8s, -2 alpha1 + t + 12 - 16s) or the energy-type alternative (18), proved from Bourgain's
  decomposition |R| <= |R^(1)| + |R^(2)| and Heath-Brown's double zeta sum bound [HB79b, Thm 1]. Bourgain, IMRN 2000 no. 3, 133-146
  (CITED-READ abstract): widens the density hypothesis from 11/14 to 25/32 (Table 2's Bou00 rows). Bourgain [Bou91] LNM 1469, 153-165:
  the counterexample to the l^2 form of Montgomery's conjecture (CITED-SECOND via GM l.149 and TTY l.914); per V0e's direct reading
  (cited from the lead, not read by me) the counterexample is the short block construction of Bou91 section 2, while the Kakeya /
  Besicovitch-Perron construction of Bou91 section 5 concerns the N^{epsilon} factor. Not read in the original. [v2 wording fix at bb's
  request; pre-edit copy out/target_pre_v2.md = ba699eb4]
- Heath-Brown's large values: [HB79b] "A large values estimate for Dirichlet polynomials", JLMS s2-20 (1979) 8-18 = GM Theorem 1.6
  (CITED-READ, GM l.205-213): for 1-separated T in an interval of length T and |a_n| <= T^{o(1)}, sum_{t1, t2} |sum_n a_n n^{i(t1 - t2)}|^2
  <= T^{o(1)} (|T|^2 N + |T| N^2 + |T|^{5/4} T^{1/2} N); sharp for N in [T^{2/3}, T] (footnote 2). GM Lemma 1.7 and Prop. 11.1 are its
  energy consequences. [HB79c] JLMS s2-19 (1979) 221-232: the zero-density bound behind TTY (14) and the energy relation TTY Thm 63.
- GM sections 9-13 (CITED-READ, locations in section 0 above): Prop. 9.1's two sharp examples (random U -> M^6 ||f||_1^2; Farey U -> M^4
  ||f||_2^2, l.1858-1875); Prop. 10.1's proof assembles S3 via S3,0 <= (N^2/M) S3,1^{1/2} S3,2^{1/2}, S3,2 <= (S3,3 S3,4)^{1/2}, each
  bounded by Prop. 9.1 with f = psi |R~|^2 (l.2300-2412); Prop. 11.1 and its Remark (l.2438-2466); Prop. 11.2 (l.2468-2474); the assembly
  (12.1) and the choice T = N^{6/5} (L0 1.4); the critical-case Remark (l.3204-3219).

The Kronecker-scale remark of section C (bb asked M1 to source it): PROVED in density form: by the Kronecker-Weyl theorem, for
Q-independent log p_1, ..., log p_k the orbit (t log p_j / 2 pi)_j is equidistributed on the k-torus, so the set {t : ||t log p_j/2 pi|| <= eps
for all j} has density (2 eps)^k; a height T sees on average T (2 eps)^k such t, which is < 1 unless T >= (2 eps)^{-k} = exp(k log(1/2 eps)).
With k = pi(2N) - pi(N) ~ N/log N frequencies this is exp(c N / log N) >> N^{O(1)} = T. The quantitative first-hit bound is the "local
Kronecker theorem" of Korolev-Rezvyakova, "On simultaneous approximations to the logarithms of primes", Chebyshevskii Sb. 23:5 (2022) 87-100
(CITED-READ abstract: an explicit h(eps, lambda) such that every interval of length h contains such a t). At polynomial heights only the
dependence of {log n : n ~ N} (log mn = log m + log n, spacing 1/N) is visible, which is what GM's Prop. 7.1 exploits (GM l.1369-1386).

----------------------------------------------------------------------------------------------------------------------
## 4. The loss budget, route by route (PROVED exponent arithmetic; literature constants as in section 3)

The gain needed at the critical point: N^{kappa}, kappa = s - sigma2(delta) <= kappa_max(delta) = 0.57 delta (1 + O(delta)) (section 1.1).
Write K_E = |W|^3/E(W) for the energy ratio of a hypothetical W in the gap region at (s, tau0*).

Route H (high energy -> BSG -> Freiman / approximate group -> model set / Farey structure):
  Step 0, the hypothesis. By (E*), K_E >= N^{2s - 1 - kappa} >= N^{5/13 - 0.6 delta} for EVERY W in the gap region. There is no high-energy
    case: a dichotomy "E >= |W|^3 / N^{eta} or not" has an empty first branch for every eta < 2s - 1 - kappa. Route H never starts.
  Step 1, BSG, if one applies it anyway at K = K_E (Reiher-Schoen 2024): |A'| >= |W| N^{-(2s-1)/2}, |A' - A'| <= N^{4(2s-1)} |A'|, while
    trivially |A' - A'| <= 2T + 1 = N^{tau0*}: at (9/13, 5100/3883) the trivial bound is better by N^{25/26} (COMPUTED, out/target.out C).
    Even a hypothetical PFR-strength BSG (|A' - A'| <= K^C |A'|) is vacuous for C > (tau0* - rho)/log_N K_E = 1. Vacuous, not lossy.
  Step 2, Freiman in Z (losses as functions of the doubling K after BSG, if it were non-trivial): Chang: dimension K, size exp(K^2 log^3 K);
    Schoen 2011: dimension K^{1+o(1)}, size exp(K^{1+o(1)}); Sanders 2012 / Konyagin: dimension log^{6+o(1)} K resp. log^{3+o(1)} K and
    size losses exp(log^{3..6} K); Raghavan 2025 (unrefereed): exp(log^{1+eps} K) translates and size; PFR (open in Z): K^{O(1)} translates
    of a GAP of dimension O(log K). For K = N^{eta} the losses are, respectively, exp(N^{2 eta}), exp(N^{eta}), exp((eta log N)^{3..6}),
    exp((eta log N)^{1+eps}), N^{O(eta)}. Only PFR-strength losses are even of the same order N^{O(eta)} as a gain N^{kappa}, and this
    matters only in a regime (eta <= kappa/O(1)) that (E*) shows is empty.
  Step 3, finitary -> Meyer / model set: no finitary theorem exists on the record; the infinite one (Konieczny Thm 1.3) loses (d + log K)^{6+}
    internal dimensions and needs relative density, which W lacks (density N^{1-2s}).
  Verdict on Route H: the loss budget is irrelevant because the route's hypothesis is empty in the window. The relevant stop-rule clause is
  not "polynomial-Freiman losses no better than the gain" but the stronger fact that the structural (Meyer / approximate-group) branch
  cannot occur for the critical configuration (section 2.3). This also answers KT-MQ1 v2 Q2 for any Meyer-type candidate: the structure
  step cannot be load-bearing, since no set in the regime has the structure.

Route R (random energy; GM's affine / Farey machinery):
  The binding object is Prop. 9.1's second term M^4 ||f||_2^2 with f = psi |R~|^2 (sharp for Farey-concentrated level sets), through
  Prop. 10.1's energy term T N |W|^{1/2} E^{1/2} = T^{1/2} N |W|^{5/2} at the floor. Its excess over the refutation threshold at MVT size
  is N^{(7 - 10s)/2} (= N^{1/26} at 9/13), the affine term's N^{(t + 3 - 6s)/2}; both independent of delta. To reach the TARGET (|W| =
  N^{3-3s} at tau0*) the excesses are 2 tau0* - 3/2 - 3s/2 (affine; = 1/13 + 2 (tau0* - 17/13) at s = 9/13) and tau0* + 3/2 - 4s (energy
  term, with E at Prop. 11.1's |W|^3 N^{1-2s}; = 1/26 + (tau0* - 17/13) at s = 9/13; 4461/100958 = 0.0442 at delta = 1/100; out/target.out D). So GM's S3 would have to be improved by a factor between N^{1/26} and
  N^{1/13} (plus O(delta)) at (9/13, tau0*): about 2 to 5 times the whole gain N^{kappa} <= N^{0.57 delta} that the target itself
  represents, because GM's method is below MVT there to begin with. No loss budget at these exponents is available in the literature;
  this is GM's own stated open end (l.3211-3219).

Summary of section 4: no route has a provable loss budget. Route H is empty (a theorem, via Prop. 11.1), not merely lossy. Route R needs an
improvement of GM's Farey/affine step by a fixed power N^{>= 1/26} at s = 9/13 just to reach MVT, plus the N^{kappa} target gain. The
literature improvement that would be needed is not in additive combinatorics (PFR in Z would not help): it is a non-concentration or
structure theorem for the large spectrum of large-value sets on Farey fractions (section 5).

----------------------------------------------------------------------------------------------------------------------
## 5. The random-energy side: the exact statement that would be needed (CONJECTURED shapes; exponents PROVED/COMPUTED)

Notation (GM section 7-10): M ⪅ T/N; R~(v) = sum_{t in W} v^{it} (smoothed as in GM (7.5)); f(u) = psi_1(u) |R~(u)|^2 on u ~ 1;
J(f) = sup_{M_i <= M} ∫ (sum_{|m1| ~ M1, m2 ~ M2, |m3| << M3} f((m1 u + m3)/m2))^2 du. GM: S3 ⪅ (N^2/M) |W|^{1/2} J(f)^{1/2} (from l.2300-2412)
and Prop. 9.1: J(f) ⪅ M^6 |W|^2 + M^4 E(W).

Hypothesis (H): s in (sigma2(delta), 9/13], t in (tau_fail(s, delta), tau0*(delta)], |b_n| <= 1, W 1-separated in an interval of length
T = N^t, |D| >= N^s on W, |W| >= N^{3 - 3s + eta} for some eta > 0. Then by (E*) E(W) <= N^{kappa + o(1)} |W|^4 / T is automatic.

Needed conclusion, version 1 (an improved affine bound for large-value spectra):
  (R1)  S3 ⪅ N^{3 (3 - 3s + eta) + 6s - 3 - eps} for some eps > 0 under (H), i.e. S3 below the refutation threshold; since S3 ⪅ (N^2/M) |W|^{1/2}
        J(f)^{1/2}, it suffices that J(f) ⪅ N^{-2e} (M^6 |W|^2 + M^4 E(W)) with e > e*(s, t, eta) := max(2 t - 3/2 - 3s/2 - 3 eta/2, t + 3/2 - 4s - eta)
        (the two excesses of section 4 at |W| = N^{3-3s+eta}, PROVED by the same arithmetic; e*(9/13, 17/13, 0) = max(1/13, 1/26) = 1/13,
        growing with tau0* - 17/13). At delta = 0,
  s = 9/13, t = 17/13 this is an improvement of GM's S3 bound by N^{1/13} (affine term) and N^{1/26} (energy term). Prop. 9.1 itself
  cannot be improved as a statement about f (both terms are attained, GM l.1858-1875); (R1) must use that f = psi |R~|^2 comes from a
  large-value set. Nothing in the record does this.

Needed conclusion, version 2 (the structural dichotomy, bb's "Farey concentration of R(v)"): for A = |W|/M and U_A = {v ~ 1 : |R~(v)| >= A}
(measure <= N^{kappa} M^4/T),
  EITHER (R2a) U_A is not Farey-concentrated at any scale: for every B <= T^{1/2}, the N^{c}/T-neighbourhood of {r/s : r, s ~ B} carries
         at most a fraction N^{-c'} of ∫_{U_A} |R~|^4, and under this hypothesis Prop. 9.1 improves to J(f) ⪅ M^6 ||f||_1^2 + N^{-2e} M^4 ||f||_2^2
         (an "affine equidistribution theorem under non-concentration"; CONJECTURED; the random-U term stays, so this covers only the
         energy term's excess, and the affine term's excess N^{(t+3-6s)/2} must be absorbed by subdivision or by a separate argument);
  OR     (R2b) U_A is Farey-concentrated at some scale B: then |W| <= N^{3 - 3s + o(1)} by a different argument. Unpacked, (R2b)'s hypothesis
         says the spectrum of W is large (|W^(xi)| >= |W|/M, W^(xi) := sum_W e^{i t xi}) on the set {log r - log s : r, s ~ B} = Lambda - Lambda,
         Lambda = {log n : n ~ B}: a multiplicative structure in the frequency variable, coefficient-agnostic (a property of {log n}, as
         section C allows), and NOT an additive structure of W. At (9/13, 17/13): |W|/M = N^{2-2s} = N^{8/13}, B ~ T^{8/17}, |Lambda - Lambda| ~
         N^{16/13}; the configuration saturates the large sieve and is consistent with Chang's lemma up to logarithms (section 2.5).
  What is PROVED about (R2b): nothing beyond consistency. What would refute it: a W whose spectrum peaks on Lambda - Lambda at level
  N^{2-2s} with |W| = T N^{1-2s} and |D| >= N^s; none is known (L1 4.4); its existence would contradict nothing on the record and would
  make MVT sharp (hence Ingham optimal) at the window.

Either version is a statement about Guth-Maynard's S3 term at random energy: exactly the place GM name as the only possible source of
further improvement (l.3209-3219), transposed from their (7/10, 6/5) to our (9/13^-, tau0*). I know no method for (R1), (R2a) or (R2b).
Approximate-group / Meyer-set theory addresses neither: both concern a sparse, additively pseudorandom W whose only structure, if any,
is multiplicative and spectral.

----------------------------------------------------------------------------------------------------------------------
## 6. Honest assessment (one paragraph)

The target is exact and small: on (sigma2(delta), 9/13], at t in (tau_fail, tau0*], beat the mean-value theorem by N^{kappa} with
kappa <= 0.57 delta (and the external bound by <= 0.49 delta above 9/13); this is the same structural problem any uniform improvement of
the published 30/13 faces at 7/10, and it is the problem Maynard-Pratt describe as "essentially no progress in the 80 years since
Ingham" for s <= 3/4 (L0 section 3), which Guth-Maynard broke only for s > 7/10. By Guth-Maynard's Prop. 11.1 the critical configuration
in the window has additive energy at the random floor exactly (E = N^{o(1)} |W|^4 / T), so the premise behind the round, high energy
forcing Meyer / approximate-lattice / model-set structure, is not merely unproved but false in the regime: the high-energy branch is
empty, Balog-Szemeredi-Gowers is vacuous there, and the Freiman / PFR loss budget never comes into play. What remains is the
random-energy side, where the binding object is Guth-Maynard's affine-transformation step (Prop. 9.1, Farey-tight) through Prop. 10.1,
and the needed statement (section 5) is an improvement of that step by a fixed power (N^{1/26} to N^{1/13} at s = 9/13, before the
N^{kappa} target gain) that no known method gives; it is not equivalent to Montgomery's conjecture (it is far weaker in degree), but it
is the open end the authors themselves point to, and the quasicrystal toolbox has no purchase on it. My reading of the KT-MQ1 v2 stop
rule: the structural route of section 2 of the plan is blocked by a theorem, not by a loss budget; M2 should start only if the lead
redirects it to (R1)/(R2) with eyes open that this is Guth-Maynard's own stuck case, and I would not expect it to pass KT-MQ1 v2 on
paper.

----------------------------------------------------------------------------------------------------------------------
## 7. Ten-line labelled summary

1. COMPUTED/PROVED: A* = 39/17 - delta needs, by Cor. 43, LV(s, t) <= (3-3s) t/tau0* on (sigma2, 9/13] x (tau_fail, tau0*] with tau0* = 51/(39-17 delta),
   sigma2 = (27-34 delta)/(39-17 delta), tau_fail = (2s-1) tau0*/(tau0* - 3 + 3s); deficit over MVT at tau0*: kappa = s - sigma2 <= 289 delta/(13(39-17 delta)) = 0.57 delta.
2. COMPUTED: companion above 9/13: against the external curve on [9/13, (189+51 delta)/(7(39-17 delta))), deficit <= 1734 delta/(91(39-17 delta)) = 0.49 delta;
   against the published record it is the same MVT-beating statement up to 7/10, then GM on [7/10, (138+51 delta)/(5(39-17 delta))).
3. PROVED (GM Prop. 11.1 + Cauchy-Schwarz): every MVT-size large-value set in the window has E(W) = N^{o(1)} |W|^4/T; in the whole gap region
   E <= N^{kappa} |W|^4/T; K_E >= N^{2s-1-kappa}. High energy is NOT forced; it is excluded.
4. PROVED: BSG at these energies returns a bound weaker than the trivial |A'-A'| <= 2T+1 (by N^{25/26} at (9/13, 5100/3883)); the Meyer /
   approximate-group branch of any dichotomy is empty in the window; Freiman / PFR losses never enter.
5. PROVED: in GM's machinery at the MVT configuration the S3 terms exceed the refutation threshold by N^{(t+3-6s)/2} (affine) and N^{(7-10s)/2}
   (energy, = N^{1/26} at 9/13, independent of t); both vanish at (7/10, 6/5), GM's critical case; S2 is fine with k = 3.
6. CITED-READ: Meyer's theorem (Konieczny Thm 1.1 / Moody Thm 1), Lagarias 1996/1999, Moody 2000 Thm 12 (pure point diffraction), Bjorklund-Hartnick
   2018, Machado 2020/2023, Konieczny Thm 1.3 (quantitative Meyer with (d + log K)^{6+} internal dimensions): all presuppose relative density.
7. CITED-READ (abstracts): BSG constants (Schoen 2015; Reiher-Schoen 2024: K^{-1/2}, K^4); Freiman in Z (Chang 2002, Schoen 2011, Sanders 2012,
   Konyagin, Raghavan 2025 unrefereed log^{1+eps}); PFR: GGMT Annals 2025 in characteristic 2 / odd characteristic; OPEN in Z on the refereed record.
8. CITED-READ: Bourgain's energy-type large values theorem = TTY Thm 32 [Bou00]; Heath-Brown [HB79b] = GM Thm 1.6; GM sections 9-13 as located.
9. CONJECTURED: the needed random-energy statements (R1) (S3 below threshold at random energy) and (R2a)/(R2b) (Farey non-concentration of the
   large spectrum of W on {log r - log s : r, s ~ B}, or a bound in the concentrated case); no method known; consistent with every known example.
10. Assessment: blocked for the quasicrystal route (by a theorem), open and GM-hard for the Farey route; not within reach by anything on record.

## 8. What is NOT established

- No new large-value estimate; (C_delta), (R1), (R2) are targets, not theorems. Cor. 43 gives sufficiency only; that (C_delta) is
  NECESSARY for A* rests on Heuristic 54 (TTY: "not fully rigorous").
- The external curve and its input are used only as transcribed on the record (L0 8.2, bb's cross-check); I did not read the repository.
- Section 2.4-2.5 are exponent arithmetic inside GM's published propositions; they say what GM's method needs, not what every method needs.
  Chang's lemma is FROM MEMORY and applied heuristically to a continuous setting.
- Web sources were read at abstract level unless a theorem number is quoted; Meyer 1972/1995, Bombieri-Taylor 1987, Moody 1997, Balog-Szemeredi,
  Gowers, Bourgain 1991/2000 in the original, Green-Ruzsa's constants, Sanders 2012 in the original: not read; labelled accordingly.
- The two unrefereed 2025 arXiv claims about PFR in Z are reported, not endorsed; one abstract is vacuous as stated.
- Not RH: a sharper A(sigma) is a count o(T) of possible zeros, never zero. conjecture1_proved = False.

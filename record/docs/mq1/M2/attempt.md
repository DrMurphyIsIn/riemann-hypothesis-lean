# MQ-1 / M2: the Farey (random-energy) case, attempted (2026-10-18)

Track M2 of round MQ-1 (lead: the Riemann researcher session; KT-MQ1 v2 IN FORCE, PLAN.md Addendum 1). Written by the M2 session:
AI work, UNREVIEWED until bb (the Riemann Auditor) records it; not an operator read-back. conjecture1_proved = False. Nothing here
is progress on RH: a zero-density exponent bounds N(sigma, T) by T^{A(1-sigma)+o(1)}, never by 0 (CORE's (W)).

Revision v2 (2026-10-18), after bb's review [auditor's tree]/review_mq1/M2/REVIEW_M2.md (967f9ba1; AI review, not an operator read-back)
of v1 (fad5e540; pre-edit copy out/attempt_pre_v2.md): M2-B1 ("max" -> "min", 1.5, 4.1), M2-B2 (4.1 and summary item 3 scoped to
D-agnostic bounds of the |R|-functional; the D-dependent case added to section 6), P1 (3.3 and summary item 5: |W| >= T^{2/3}, i.e.
B^3 <= T, is also used), P2 (1.3: infimum, not minimum). Wording and scope only; no mathematics or computation changed.

**Up front.** The user chose to redirect M2 to the Farey case, knowing the odds. What is attempted below is Guth-Maynard's own stuck
case (GM l.3204-3219: "any further improvement would have to come from the S3 term ... essentially tight if the R function is
taking ... values ... highly concentrated on rationals"), transposed from their (7/10, 6/5) to M1's window (sigma2(delta), 9/13] x
(tau_fail, tau0*]. It is NOT expected to pass KT-MQ1 v2, and it does not: no candidate is produced. The exit is the stop rule's
last clause ("no candidate passes KT-MQ1 v2 on paper"). delta = 1/100 throughout (tau0* = 5100/3883, sigma2 = 2666/3883).

Labels: PROVED (derivation here, exact arithmetic in out/farey.py, or a trivial consequence of a cited theorem) / CITED-READ (location
in the text extraction lv1/L0/papers/2405.20552.txt = GM, or in the record memos) / COMPUTED (out/farey.py -> out/farey.out;
Fractions only, no numpy, BLAS pins set and exported anyway; no numerics were run) / CONJECTURED / FROM MEMORY. Not read, not used:
the external Lewko repository (KT-MQ1 v2 Q1). No Lean, no git.

----------------------------------------------------------------------------------------------------------------------
## 0. Inputs (all CITED-READ unless stated)

- GM = Guth-Maynard arXiv 2405.20552: Sketch section 2 (l.277-469, esp. (2.1)-(2.2) l.403-430 and l.451-463); Lemma 4.2 and
  Prop. 4.6 (l.649-863); Prop. 6.1 (l.968-971); Prop. 7.1 and proof (l.1270-1367; the triangle inequality at l.1351-1356); (7.6) and
  Prop. 7.2 (l.1418-1539); Lemmas 8.2-8.4 (l.1567-1712); the level-set heuristic (l.1769-1802); Prop. 9.1 and Remark (l.1819-1878);
  Lemma 9.2 and proof (l.1883-2279; the Cauchy-Schwarz producing the M^4 ||f||_2^2 term is (9.8), l.2255-2269); Prop. 10.1 and proof
  (l.2285-2407); Prop. 11.1, Remark, Prop. 11.2 (l.2438-2474); Lemmas 11.4-11.9 (l.2514-2938, the gcd split l.2708-2729); (12.1) and
  the Remark after it (l.2982-3014); the critical-case Remark (l.3204-3219).
- TTY Thm 31 (MVT), Cor. 43, Heuristic 54 as transcribed in L1 largevalues.md (cb4d6a98) section 0 and M1 target.md section 1.
- M1 target.md 0cd36fe1 (RECORDED by bb as ba699eb4 plus the Bourgain wording fix; the two differ only at l.249-252, checked by diff):
  the target (C_delta), (E*), sections 2.4-2.5, 4 (Route R), 5 ((R1), (R2a), (R2b)). bb's REVIEW_M1.md.
- L1 largevalues.md (cb4d6a98) sections 1-4.

Notation. D(t) = sum_{N<n<=2N} b_n n^{it}, |b_n| <= 1; W 1-separated in an interval of length T = N^t, |D| >= N^s on W, |W| = N^rho;
M = T/N = N^{t-1}; R(v) = sum_{W} v^{it} = W^(log v/(-2pi)); f = psi |R~|^2 (GM (7.5)); E(W) the additive energy; P_B(t) :=
sum_{n ~ B} n^{it}. "Threshold" = GM's refutation threshold: by Prop. 4.6, |W| = N^rho is refuted iff S1 + S2 + S3 < N^{3 rho + 6s - 3}.

----------------------------------------------------------------------------------------------------------------------
## 1. Where GM's S3 bound loses at random energy in the window (exact bookkeeping; PROVED/COMPUTED, out/farey.out A-B)

1.1 The chain (CITED-READ). Prop. 7.2: S3 ⪅ (N^2/M) sum_{|m1|~M1, |m2|,|m3|≍M} I~_m. Proof of Prop. 10.1: S3,0 <= (N^2/M) S3,1^{1/2}
    S3,2^{1/2}, S3,1 << |W| (Lemma 8.2), S3,2 <= (S3,3 S3,4)^{1/2}, each S3,j <= J(f) with f = psi |R~|^2, and Prop. 9.1: J(f) ⪅
    M^6 ||f||_1^2 + M^4 ||f||_2^2 with ||f||_1 ~ |W| (Lemma 8.2) and ||f||_2^2 ⪅ E(W) (Lemma 8.3). Hence (10.1):
        S3 ⪅ N^2 M^2 |W|^{3/2} + N^2 M |W|^{1/2} E^{1/2} = T^2 |W|^{3/2} + T N |W|^{1/2} E^{1/2}.
    Three facts about this chain matter below. (i) Props. 7.1-10.1 use nothing about D or b_n: they are statements about an arbitrary
    T^eps-separated W (the hypotheses of Props. 8.1, 10.1 are only that). D enters S3 only through E(W) (Prop. 11.1) and through
    Lemma 4.1. (ii) The phases of R are discarded at Prop. 7.1 (l.1351-1356, "using the triangle inequality") and again in (7.6)
    (sum of |I_m|); from there on everything is a functional of |R|. (iii) Prop. 9.1's two terms are each attained (Remark l.1858-1878):
    the first by a "random" f (f ≈ ||f||_1 spread over u ≍ 1, e.g. |R| ≈ |W|^{1/2} everywhere), the second by f concentrated on the
    1/T-neighbourhoods of {r/s : r, s ~ B}, B < T^{1/2}.

1.2 The two excesses at MVT size with E at the random floor (PROVED; closed forms asserted on a grid in farey.py A). At |W| = N^{1+t-2s}
    and E = |W|^4/T (M1's (E*), PROVED from Prop. 11.1 in the window), with threshold N^{3t}:
        affine term  T^2 |W|^{3/2}:                  excess  (t + 3 - 6s)/2
        energy term  T N |W|^{1/2} E^{1/2}:           excess  (7 - 10s)/2
    (bb verified both in REVIEW_M1.) The ratio of the two J-terms is M^4 E / (M^6 |W|^2) = |W|^2/(M^2 T) = N^{4 - 4s - t}, so the affine
    (random-U) term dominates J(f) iff t > 4 - 4s, equivalently the affine excess exceeds the energy excess iff t > 4 - 4s.

1.3 In the window the AFFINE term binds everywhere (COMPUTED, farey.out B, asserted). At delta = 1/100: 4 - 4 sigma2 = 4868/3883 =
    1.2537 < tau_fail(s) for every s in (sigma2, 9/13] (tau_fail(sigma2) = tau0* = 1.3134; tau_fail(9/13) = 2125/1642 = 1.2942), so t >
    4 - 4s throughout. Table (s, t, excesses):
        s = 9/13,  t = tau0* = 5100/3883:  affine 8055/100958 = 0.0798,  energy 1/26 = 0.0385   (at (9/13, 17/13): 1/13 and 1/26)
        s = 9/13,  t = tau_fail:           affine 0.0702,                 energy 0.0385
        s = sigma2, t = tau0*:             affine 0.0970,                 energy 0.0671
    Infimum of the affine excess on the window: 2995/42692 = 0.0702, approached at (9/13, tau_fail) but not attained, the window being
    open at tau_fail; so the excess is > 2995/42692 everywhere on it. At the TARGET size |W| = N^{3-3s}, t = tau0*,
    s = 9/13: affine 4461/50479 = 0.0884, energy (with Prop. 11.1's third term) 4461/100958 = 0.0442 (M1 section 4, re-derived).

1.4 What the affine term alone implies (PROVED). Solving |W|^3 N^{6s-3} = T^2 |W|^{3/2} gives |W| ⪅ T^{4/3} N^{2-4s} (GM (12.1)'s fifth
    term), rho = 4t/3 + 2 - 4s. At (9/13, tau0*(1/100)): 49570/50479 = 0.9820, versus MVT 46885/50479 = 0.9288 and the target 12/13 =
    0.9231. So the random-U term of Prop. 9.1, by itself, puts GM's S3 route N^{0.0532} ABOVE MVT in the window (N^{2/39} at (9/13, 17/13));
    with GM's subdivision at N^{6/5} (TTY (16)'s tau-term) still N^{1/65} above MVT. The condition for the affine term to beat MVT is
    t < 6s - 3 (6/5 at s = 7/10 — GM's choice of T = N^{6/5} — and 15/13 at s = 9/13, far below the window). This is the exact form of
    "GM's method beats MVT only for s > 7/10" (L1 1.2): below 7/10 the term that is sharp for a set with uniform square-root cancellation
    in R already exceeds the threshold.

1.5 Consequence for the Farey route (PROVED, the main negative of this memo). Farey concentration of the level sets of |R| is the
    extremal configuration of Prop. 9.1's SECOND term only. (R2a) (non-concentration improves M^4 ||f||_2^2 to N^{-2e} M^4 ||f||_2^2) and
    (R2b) (a separate bound on |W| in the concentrated case) both leave the first term M^6 ||f||_1^2 untouched, and in the window that
    term alone exceeds the threshold by N^{(t+3-6s)/2} > N^{2995/42692} = N^{0.0702}. Therefore:
        Even a complete proof of (R2a), together with the strongest conceivable (R2b), does not bring GM's S3 bound below the
        refutation threshold anywhere in the window; the route's bound would be at least rho = 4t/3 + 2 - 4s, which lies ABOVE MVT
        there (by t/3 + 1 - 2s > 0; 1.4), so the best available bound min(MVT, route) stays MVT, with no gain.
    M1 section 5 noted this in parentheses ("the affine term's excess must be absorbed by subdivision or by a separate argument");
    subdivision cannot absorb it (M1 1.3 and 1.4 above: GM's subdivided bound is N^{1/65} above MVT at (9/13, tau0*)). The Farey
    question is therefore the SMALLER of the two obstructions in the window, by a factor N^{(t - 4 + 4s)/2} >= N^{0.0299}.

----------------------------------------------------------------------------------------------------------------------
## 2. The Farey-concentrated configuration in the window, stated exactly (PROVED/COMPUTED, farey.out C-E; corrects M1 2.5's numbers)

2.1 The energy-critical level (PROVED). Decompose f = psi |R~|^2 by levels |R~| ~ A on U_A, |U_A| <= min(|W|/A^2, E/A^4) (Lemmas 8.2,
    8.3). The energy-term contribution of level A to S3,0 is (N^2/M)(A^2 |U_A|)^{1/2}(M^4 A^4 |U_A|)^{1/2} = N^2 M A^3 |U_A| <= N^2 M
    min(A |W|, E/A), maximal where the L2 and L4 caps coincide: A_E^2 = E/|W|. At the random floor E = |W|^4/T this is
        A_E = |W|^{3/2} T^{-1/2} = N^{(3 rho - t)/2},    |U_{A_E}| = T/|W|^2,    number of 1/T-cells  B^2 := T |U| = (T/|W|)^2,  B = T/|W| = N^{2s-1}.
    At that level ALL the L2 mass (A^2|U| = |W|) and all the L4 mass (A^4|U| = E) of f sit on the B^2 Farey cells, and the energy term
    equals N^2 M (E |W|)^{1/2}, i.e. Prop. 10.1's second term exactly. GM's critical case (7/10, 6/5) has A_E = |W|/M = N^{3/5}, B = N^{2/5}
    = T1^{1/3}, B^2 = T1^{2/3} cells: exactly the Remark's numbers (l.3214-3219), so this is the right transposition. In general A_E =
    |W|/M iff t = s + 1/2.

2.2 Correction to M1 section 2.5 (does not affect any conclusion of M1). M1 took the level |W|/M = N^{2-2s} = N^{8/13} and the L4 cap
    E/A^4 = M^4/T, i.e. N^{16/13} = T^{16/17} cells, B ~ T^{8/17}. In the window t ≠ s + 1/2, and: (i) at level |W|/M the L2 cap
    T|W|/A^2 = N^{t + rho - 4 + 4s} (= N^1 at (9/13, 17/13)) is smaller than the L4 cap N^{4(t-1)} = N^{16/13}, so N^{16/13} cells are not
    attainable; (ii) the energy-critical level is A_E = N^{19/26} at (9/13, 17/13) (N^{74355/100958} = N^{0.7365} at tau0*(1/100)), with
    B^2 = N^{10/13} = T^{10/17} cells and B = N^{5/13} = T^{5/17}. GM's Remark conditions hold: B < T^{1/2}, B > M (= N^{4/13}), so the
    first construction of the Remark (s = de, d ~ M) applies; also B^3 <= T. M1's statements about S3's excesses, (E*), the large
    sieve and Chang's lemma are unchanged (they were made at the level of the S3 terms, which do not depend on the level split).

2.3 Dictionary (PROVED, trivial). sum_{r,s ~ B} |R(r/s)|^2 = sum_{t1,t2 in W} |P_B(t1 - t2)|^2 and sum_{r,s ~ B} R(r/s) = sum_{t in W}
    |P_B(t)|^2, with P_B(t) = sum_{n~B} n^{it}, B = T/|W| = N^{2s-1} (N^{5/13} at 9/13). So "the spectrum of W is concentrated on the Farey
    frequencies of height B" is a statement about the short Dirichlet polynomial P_B on W and on W - W; equivalently, with x_n :=
    (n^{it})_{t in W} in C^{|W|}, R(r/s) = <x_r, x_s> is the Gram matrix of the B vectors x_n, n ~ B, each of norm |W|^{1/2}, and the Farey
    configuration says |<x_r, x_s>| ≈ A_E = |W| B^{-1/2} for all r ≠ s ~ B (coherence B^{-1/2}). B = N^{2s-1} < |W|, so the Welch bound is
    vacuous (FROM MEMORY for Welch's statement; not used).

2.4 Consistency of the configuration with everything on the record (PROVED; farey.out E). Write diag := sum_{r=s} = B |W|^2 = T |W|.
    Farey off-diagonal: B^2 A_E^2 = T |W|. Random off-diagonal (|R| ≈ |W|^{1/2}): B^2 |W| = T^2/|W|, smaller by |W|^2/T = N^{2 rho - t}
    (N^{7/13} at (9/13, 17/13)). Heath-Brown's bound (GM Thm 1.6 = Lemma 11.5 with M = B): |W|^2 B + |W| B^2 + |W|^{5/4} T^{1/2} B, whose
    first term is T |W|. The large sieve over the 1/B^2-spaced Farey frequencies: (T + B^2)|W| ≈ T |W|. So the Farey configuration is
    within a factor 2 of Heath-Brown, of the large sieve, and of Parseval (it saturates sum_cells |W^|^2 = T|W|), and (E*) puts its energy
    at the random floor. Every L2 statistic on the record is saturated by it to within a constant, and the L4 statistic (E) is at its
    minimum. The two configurations ("random": |R| ≈ |W|^{1/2} on every cell; "Farey": |R| ≈ A_E on B^2 Farey cells, ≈ 0 elsewhere)
    differ only in HOW the L2 mass T|W| is distributed over the T cells, and no moment of |R| of order <= 4 sees that at the N^eps level.

----------------------------------------------------------------------------------------------------------------------
## 3. The attempts at (R2a)/(R2b), each with its failure point

3.1 Large sieve / Farey-fraction distribution (section C tool: spacing of {log r - log s}). Attempt: bound the number of Farey cells at
    level A_E by the dual large sieve, sum over 1/B^2-spaced xi of |W^(xi)|^2 <= (T + B^2)|W| (FROM MEMORY for the exact constant of the
    continuous version; exponent-level statement PROVED from Lemma 8.2 + 1/T-local constancy, GM Lemma 11.7). Result: #cells <= (T +
    B^2)|W|/A_E^2 = (T + B^2) T/|W|^2 = B^2 (1 + B^2/T): exactly the configuration's cell count. FAILS: saturated to a constant; a
    constant-factor improvement of the large-sieve constant could only remove a constant fraction of the mass, which changes nothing at
    the N^eps level (Prop. 9.1's Farey tightness needs only a positive proportion of the mass on Farey cells).

3.2 Heath-Brown's second and fourth discrete moments (GM Lemmas 11.5, 11.6) at M = B. Second moment: see 2.4, saturated (first term T|W|).
    Fourth moment: sum_{r,s~B} |R(r/s)|^4 ⪅ |W|^4 B + B^2 E + E^{3/4} |W| T^{1/2} B = |W|^4 B (1 + B/T + T^{-1/4}) at E = |W|^4/T; the
    configuration's off-diagonal fourth moment is B^2 A_E^4 = |W|^4, below the bound by B (the bound is dominated by the r = s diagonal,
    B |W|^4). FAILS: no tension. The gcd split of Lemmas 11.8-11.9 is already built to handle R large at low-height rationals and is what
    gives Prop. 11.1 = (E*): it has been used, and its output is the random floor, not a contradiction.

3.3 Moments of the short polynomial P_B on W (section C tool: the multiplicative structure {log n : n ~ B}; the only genuinely new attempt
    here). The aligned-phase form of Farey concentration, sum_{r,s~B} R(r/s) ≈ B^2 A_E (all R(r/s) ≈ A_E > 0), is by 2.3 the statement
    sum_{t in W} |P_B(t)|^2 ≈ B^{3/2} |W|. Hoelder and MVT (TTY Thm 31) on P_B^3 (length B^3 <= T in the window, coefficients <= d_3(n),
    sum of squares <= B^{3+o(1)}): sum_W |P_B|^2 <= |W|^{2/3} (sum_W |P_B|^6)^{1/3} ⪅ |W|^{2/3} (T B^3)^{1/3} = |W|^{2/3} T^{1/3} B. The
    aligned value exceeds this by N^{(t - rho)/6} = (T/|W|)^{1/6} = B^{1/6} > 1 (5/78 at (9/13, 17/13); COMPUTED farey.out D, asserted at
    four window points). PROVED: aligned-phase Farey concentration at level A_E is impossible for every W with T^{2/3} <= |W| < T (the
    lower bound is B^3 <= T, used in the MVT step; it holds in the window, rho >= 2t/3, e.g. 12/13 >= 34/39; for B^3 > T the same
    argument with (T + B^3) B^3 excludes only |W| > T^{3/5}); no large-value hypothesis on W is needed. Equivalently: a set W of MVT size cannot be a set on which the short polynomial P_B, B = T/|W|, is large in mean
    square at the level B^{3/4}; this excludes the natural candidate "W = large values of P_B" and every Bohr-set-type W with positively
    biased phases. FAILS for (R2b): Prop. 9.1's functional J(f) depends only on |R|, so the Farey extremal of GM's Remark needs only
    |R(r/s)| ≈ A_E with arbitrary phases, and the sum sum_{r,s} R(r/s) then has no lower bound. Higher powers P_B^k, k >= 4, and the
    k = 2 case give the same or weaker conditions (k = 2 gives exactly the Heath-Brown saturation of 3.2). Mixed moments sum_W |P_B|^{2k}
    with a_n-twists reduce to the same L2/L4 statistics once the phases are free. Located failure: the information discarded at GM
    l.1351-1356 (the phases of R) is exactly the information this tool needs.

3.4 Bombieri-Iwaniec double large sieve (FROM MEMORY as to its exact form; used only at the exponent level). The bilinear form
    sum_{t in W} sum_{(r,s)} c_{r,s} (r/s)^{it} with t 1-separated in [0, T] and the Farey frequencies 1/B^2-spaced is bounded by
    (1 + T B^2)^{1/2} ||1_W||_2 ||c||_2 -type expressions: an L2 statement equivalent, at the exponent level, to 3.1. FAILS as 3.1.

3.5 Amplification over the ratio variable m. The dyadic parameters of Prop. 7.2 are M1 <= M ⪅ T/N; both S3 terms N^2 M^2 |W|^{3/2} and
    N^2 M |W|^{1/2} E^{1/2} increase with M, so the critical range is |m_i| ~ T/N (pairwise distances |t_i - t_j| ~ T by Lemma 6.2's
    reflection), where there is no slack in M to trade. The affine averaging over (m1, m2, m3) is already what Prop. 9.1 extracts; the
    Remark (l.1863-1878) shows that for u near r/s with s = de, d ~ M, restricting to m1 = d already gives ≫ M^2 of the M^3 affine images
    on Farey cells. FAILS: nothing left to amplify.

3.6 Divisor structure of the ratio set. The Farey near-invariance uses that s ~ B has a divisor d ~ M (first case of the Remark) or that
    s | m3 with gcd(m1, r m3/s + m2) ~ M/B (second case). A non-concentration argument could try to use that not every s ~ B has a divisor
    in [M, 2M]: the proportion that do is H(B; M, 2M)/B, which is (log M)^{-delta_E}(log log M)^{-3/2}-small with delta_E = 1 - (1 + log log
    2)/log 2 (Ford's theorem; FROM MEMORY), i.e. a logarithmic, not a power, saving. FAILS: the ⪅ notation absorbs it; and the second case
    of the Remark covers s with no such divisor anyway.

3.7 A gain in the concentrated case from the Dirichlet polynomial D itself (where section C's "all 1-bounded coefficients" bites). In the
    concentrated case the only D-dependent inputs on the record are Lemma 4.1 (|W| N^{2s} <= s1(M_W)^2 N) and Prop. 11.1. The Farey
    configuration says the |W| x B matrix P = (n^{it})_{t in W, n ~ B} has Gram matrix P^* P with off-diagonal entries of modulus A_E =
    |W| B^{-1/2}, hence tr((P^*P)^2) ≈ 2 B |W|^2 = 2 (tr P^*P)^2/B: the B columns of P span effectively B/2 dimensions. This is a statement
    about the matrix M_W of GM section 4 restricted to the columns n ~ B (not n ~ N), and the singular-value machinery of Lemma 4.2 applied
    to it gives s1(P)^2 <= 2 tr((P^*P)^3)^{1/3}... which again needs a third-moment bound for P, i.e. the same S3-type problem one scale
    down (length B instead of N, at the same W). FAILS: circular; and in any case it would bound large values of P_B on W, which by 3.3 are
    already excluded, not large values of D.

Nothing in 3.1-3.7 uses anything beyond properties of {log n} valid for all 1-bounded coefficients (section C), and none of it is
load-bearing anywhere: no gain was obtained.

----------------------------------------------------------------------------------------------------------------------
## 4. The obstruction, as a statement; scoring

4.1 Obstruction (PROVED, exact arithmetic). Let s in (sigma2(delta), 9/13], t in (tau_fail(s, delta), tau0*(delta)], delta = 1/100. Any
    D-AGNOSTIC bound on S3 — one obtained by first taking absolute values of R (GM Prop. 7.1, l.1351-1356, and (7.6)) and then bounding
    the resulting functional of |R| by an estimate valid for every T^eps-separated W, as Props. 7.1-10.1 are (1.1(i)) — is >= the value
    of that functional at |R| ≡ |W|^{1/2}, because a random W of the same size realises that profile; for GM's chain that value is
    T^2 |W|^{3/2}, exceeding the refutation threshold at MVT size by N^{(t+3-6s)/2} > N^{2995/42692}. Farey concentration /
    non-concentration of the level sets of |R| concerns the other term, T N |W|^{1/2} E^{1/2}, whose excess (7-10s)/2 is strictly smaller
    on the whole window. Hence (R1) cannot be reached through (R2a)/(R2b): the Farey dichotomy addresses the smaller of two independent
    excesses, and removing it entirely leaves the route's bound at rho >= 4t/3 + 2 - 4s > MVT, so min(MVT, route) = MVT. This conclusion
    about (R2a)/(R2b) does not depend on the D-agnostic scoping: the non-concentrated branch keeps Prop. 9.1's first term as it stands.
    What the scoping excludes is a method that takes absolute values at Prop. 7.1 and then uses D to bound the |R|-functional (e.g. by
    showing that large-value sets of D cannot have uniform square-root cancellation in R, the way Prop. 11.1 uses D to bound E); that is
    not addressed here (section 6). To beat MVT below 7/10 with the r = 3 trace and a D-agnostic functional one must retain the phases of
    R across the m-sum in Prop. 7.1, which is a different problem from Farey concentration and is not addressed by any property of
    {log n} on the record.

4.2 Secondary statements (PROVED): the transposed Farey configuration in the window lives at level A_E = |W|^{3/2} T^{-1/2} on B^2 =
    (T/|W|)^2 cells, B = N^{2s-1} (2.1-2.2); its aligned-phase version is impossible by MVT on P_B^3 (3.3); its unaligned version is
    indistinguishable from a random set by every moment of |R| of order <= 4 and by the large sieve, to within a factor 2 (2.4, 3.1-3.2).
    So (R2b) in the form Prop. 9.1 needs (a bound on |W| from |R|-concentration alone) would have to come from a statement about the
    spectral SUPPORT of a point set that is not a moment; the only such tool named on the record, Chang's lemma (M1 2.5, FROM MEMORY),
    permits the configuration up to logarithms.

4.3 Scoring against KT-MQ1 v2. There is no candidate: no claimed bound A(sigma) <= A*(sigma) and no claimed large-value estimate with a
    consequence for A. Items 0-7 of KT-LV1 v2 and Q1-Q4 therefore have nothing to score; for the record: Q1 — the external 39/17 curve was
    used only as the target, as transcribed by M1; Q2 — the structural property (Farey concentration) was shown NOT to be load-bearing
    for the bound in the window (4.1), which is the opposite of what Q2 requires; Q3 — everything above is coefficient-agnostic, and the
    only D-dependent step that could enter (3.7) is circular; Q4 — the statements of 2-3 are consistent with all known examples (they
    are upper-bound bookkeeping and one impossibility, 3.3, which excludes a configuration no example realises). Item 5: 3.3 is not
    stronger than Montgomery's conjecture (it is MVT applied to P_B^3). Item 4 (where zeta enters) is moot: no density bound is claimed.
    Item 7: not RH. Stop rule: the last clause fires — no candidate passes KT-MQ1 v2 on paper. This is the expected outcome.

----------------------------------------------------------------------------------------------------------------------
## 5. Ten-line labelled summary

1. PROVED/COMPUTED: at MVT size with E = |W|^4/T, GM's S3 terms exceed the threshold by (t+3-6s)/2 (affine, random-U term) and (7-10s)/2
   (energy, Farey term); the affine term binds iff t > 4 - 4s, which holds on the whole window at delta = 1/100 (min excess 2995/42692).
2. PROVED: the affine term alone gives rho = 4t/3 + 2 - 4s = 0.9820 at (9/13, tau0*), N^{0.0532} above MVT (N^{1/65} even after GM's
   subdivision); it is attained by any W with uniform square-root cancellation in R, and no Farey hypothesis touches it.
3. PROVED: hence (R2a) and (R2b), even if both held in their strongest form, do not bring S3 below the threshold anywhere in the window;
   the route's bound stays >= 4t/3 + 2 - 4s > MVT, min(MVT, route) = MVT, and the Farey route cannot reach (R1). The floor T^2 |W|^{3/2}
   is forced for every D-AGNOSTIC bound of the |R|-functional (valid for all T^eps-separated W); a D-dependent bound of that functional
   is not addressed. This is the exact obstruction (4.1).
4. PROVED (correction to M1 2.5, conclusions unchanged): the energy-critical level is A_E = |W|^{3/2} T^{-1/2} = N^{19/26} at (9/13, 17/13),
   on B^2 = N^{10/13} cells, B = T/|W| = N^{2s-1}; A_E = |W|/M only when t = s + 1/2 (GM's case).
5. PROVED (3.3): aligned-phase Farey concentration, i.e. sum_W |P_B|^2 ≈ B^{3/2}|W| with P_B = sum_{n~B} n^{it}, is impossible for
   T^{2/3} <= |W| < T (B^3 <= T, as in the window; for B^3 > T only |W| > T^{3/5} is excluded) by Hoelder + MVT on P_B^3 (excess (t - rho)/6 = 5/78 at (9/13, 17/13)); it excludes "W = large values of P_B" and biased Bohr-type sets.
6. PROVED (2.4): the unaligned Farey configuration saturates Parseval, Heath-Brown's second moment and the large sieve to a factor 2, has
   energy at the random floor, and differs from a random set only in how the L2 mass is spread over cells: invisible to moments of |R| of
   order <= 4.
7. FAILED attempts, each located: large sieve (3.1, saturated), HB moments and gcd split (3.2, saturated / already used), P_B-moments (3.3,
   needs phases GM discard at l.1351), double large sieve (3.4, = 3.1), amplification in m (3.5, critical M = T/N has no slack), divisor
   density of s ~ B (3.6, log saving only), D-dependent gain (3.7, circular).
8. CITED-READ: GM l.277-469, 649-863, 968-971, 1270-1367, 1418-1539, 1567-1712, 1769-1878, 1883-2279, 2285-2407, 2438-2474, 2514-2938,
   2982-3014, 3204-3219; M1 0cd36fe1 (= ba699eb4 + l.249-252); REVIEW_M1; L1 cb4d6a98.
9. FROM MEMORY (none load-bearing): exact constant of the continuous large sieve; Bombieri-Iwaniec's form; Ford's H(x; y, 2y); Welch; Chang.
10. Outcome: no candidate; KT-MQ1 v2 stop rule, last clause. Not RH; conjecture1_proved = False.

----------------------------------------------------------------------------------------------------------------------
## 6. What is NOT established

- No new large-value estimate; (C_delta), (R1), (R2a), (R2b) remain CONJECTURED targets. Nothing here moves A(sigma).
- 4.1 is a statement about GM's chain and any chain that passes through |R| at Prop. 7.1 AND then bounds the |R|-functional D-agnostically
  (for every T^eps-separated W): it says what THAT kind of method needs, not what every method needs. Not addressed: a method keeping the
  phases of R; a method that takes |R| but then uses D to bound the functional (e.g. a proof that large-value sets of D cannot have uniform
  square-root cancellation in R, in the way Prop. 11.1 uses D to bound E); a method not based on the r = 3 trace.
- 3.3 excludes only aligned phases; the unaligned Farey configuration is neither exhibited nor excluded. Its existence as a large-value
  set would make MVT sharp at the window (M1 section 5); no example on the record (L1 4.4) comes near it.
- The constant-factor statements of 2.4 and 3.1 rely on exact large-sieve / Parseval constants that were not pinned (FROM MEMORY); only
  the exponents are PROVED, and nothing here uses the constants.
- No numerics were run (the brief allowed small sanity checks; none seemed decisive at feasible N given L1 4.4's finding that no example
  reaches the regime).
- Not RH: a sharper A(sigma) would be a count o(T) of possible zeros, never zero. conjecture1_proved = False.

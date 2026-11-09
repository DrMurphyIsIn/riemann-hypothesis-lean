# CMP-3: pushing the determinant cutoff below 565 (v1 rev 6; **KT-CMP3 v1 IN FORCE**: the user's decisions of 2026-10-26 (§5), and bb's delta check of rev 2-4 PASSED
(REVIEW_CMP3_PLAN Addendum 1, 4237875d); rev 5 folds in bb's N1-N4)

rev 2 applies bb's REVIEW_CMP3_PLAN.md (d6d9c4c1): R1-R7. Pre-edit copy PLAN_v1_rev1_d5b14853.md.

Author: the lead, 2026-10-26, at the user's request ("yes, write the CMP-3 plan"). Status: a PROPOSAL. Nothing here is executed
until bb has reviewed it and the user has approved it. Agents are available after Wed 2026-10-28 16:00 ET. Before then only short
lead estimates are allowed (minutes, scratch directory, labelled EXPLORATORY).

## 0. Target and honest frame

- **The target.** Lower the released analytic cutoff h(Q(sqrt D)) = 1 => |D| < 565 (tenth-discriminant v1.3.0,
  10.5281/zenodo.23665245) by extending the certified determinant bands below 565. The theorem class stays the same: unconditional,
  Heegner-free, with the 7/8 quasi-Riemann input above 652 (through CN-1's kernel-checked d <= 652).
- **What it is worth.**
  - It measures how far the light determinant method reaches. On CMP-1's scale, q < 565 is "worth" sigma_eq = 0.8600.
  - A gain changes no candidate until the bound passes 547, the next prime q = 19 (mod 24) below the cut. Even then, the finite
    check below the cutoff is trivial.
  - What the challenge compares is the method's strength, so the number matters as a measurement, not as a classification.
- **What it is not.**
  - It is not progress toward GRH. GRH gives 199 through the Chowla-Selberg reduction, and 163 is the true floor.
  - It is not kernel-checked. The same blocker holds as in v1.3.0: explicit prime estimates of this quality are not in Lean
    without trusted numerical inputs or sorry. Sharper modern prime inputs (lever (ii)) move further from Lean, not closer.
- **Relation to Q78-1.** CMP-3 is orthogonal to Q78-1. Q78 attacks the zero-free input; CMP-3 improves the method that needs no
  zero-free input on [Q*, 652]. They share no code, and both report against the same scale (Q78_SCOPE §7.1).
- **Credit.** As for CMP-2: the method is twinheterodox's v0.6.1 (commit 44c7d6fc), after Green, van Dijk, Pratt and Kerr. That
  repository has no licence, so we use its mathematics with credit and copy nothing. Any modern prime-bound source is credited at
  source.

**P0 result (2026-10-26; P0/P0.md, md5 in the cover message; EXPLORATORY).** At degree 20 with our existing X1-abs machinery,
the gap at Q0 only (no section 8.1 band check yet):
- **Realistic modern prime inputs** (Büthe 1.95 sqrt(x); theta < x; RS kept for the Mertens slot) reach about **q < 553**.
- The **prime-input ceiling** (the eps -> 0 idealisation theta(x) = x; bb N3: exact counts have theta < x, so it is not "exact
  prime counts") reaches about **q < 550**.
- **bb N1 (reproduced in bb's own copy, bb_review/bb_mertens_probe.py fd9a7ee1).** The whole realistic-to-ceiling difference is
  the Mertens (3.21) slot. With a modern Mertens bound (stand-in 4/sqrt(M) + 1e-6), the realistic profile IS the ceiling:
  - [560,565] +0.04692; [553,556] +0.02053; [550,553] +0.00896;
  - [547,550] -0.00282 (x1 err 0.00185).
- **No new source class is needed for the Mertens slot.** It follows by partial summation from the theta inputs already accepted:
  - A(x) - log x - E = R(x)/x - integral_x^inf R/t^2 dt, with R = theta - t;
  - Büthe for R(x)/x;
  - theta < t on [x, 1.39e17], so that part of the integral is >= 0;
  - plus a tail beyond 1e19 that needs a DECREASING theta - x bound (see S2).

So the realistic target of CMP-3 is **Q* about 550** (bb N1), which is also the ceiling of this version of the method. That is a gain
of about 15 over 565, which meets the proposed size rule (Q* <= 560). Reaching 547, the next prime q = 19 (mod 24), would need S1 plus a
better sieve: at the ceiling, kappa is set by the split-count and lattice terms, not by primes.

## 1. What the probes found (EXPLORATORY; lead, 2026-10-26; scratch directory `probe/`; NOT results)

All of these use our released code (comparison/code) and the sieve rows of our earlier [560, 565] attempt (r0code/cert_560_565.json,
35 rows, gamma = 2341/10000). Each value is the generalized eigenvalue of the kernel problem, i.e. the MAIN gap of the best
normalised kernel `e^{-dx} P(e^{-x/25})^2` with **d = 1/5** (bb R7: v1.3.0 uses d = 1/4; every table below is at d = 1/5 unless labelled), minus the ramified allowance log 560/(2*559) = 0.00566. There is NO
Poisson-mode error, NO section 8.1 band check, NO integer rounding of P, and the conditioning is unchecked.

| inputs | degree 20 | degree 24 | degree 28 | degree 32 |
|---|---|---|---|---|
| as released (RS 1962) | no positive direction | no positive direction | -0.0016 | **+0.0019** |
| RS Table I epsilons x 1/2 | | | +0.0018 | +0.0054 |
| RS Table I epsilons x 1/10 | | | +0.0054 | +0.0088 |
| 16 stages instead of 8 | | | unchanged | unchanged |

**Reading** (with the caveats above):
- **(i) Kernel degree** is a real lever. At degree 32 the main gap clears the ramified allowance on [560, 565]. That is
  impossible at degree <= 24.
- **(ii) Sharper explicit prime bounds** are a second lever of the same size. Halving RS 1962's Table I errors is worth about as
  much as 4 more degrees. The scaling is a crude proxy, not a real bound.
- **Refinement stages** are saturated.
- **What blocks lever (i).** It is blocked by the Poisson-mode error, not the mathematics. Our released X1-abs accounting bounds
  each mode in absolute value, so the kernel's cancelling coefficients (S = sum |c_j| F_j up to about 1e45) multiply it. At
  degree 28 that error is about 4e7. Lever (i) needs an error about ten orders of magnitude smaller (bb).

**Second probe: re-deriving the rows (the decisive one).** The probe above kept each row's interval ratio kappa fixed. But kappa
(the auxiliary inert prime lies in (U, kappa U]) is set by the sieve test, whose prime-counting input is the same Rosser-Schoenfeld
bound. So sharper prime inputs ALSO shrink kappa. With the rows re-derived by own_params.own_rows (minimal kappa), same caveats:

| prime inputs | kappa at 2^18 / 2^50 / 2^52 | degree 20 | degree 24 | degree 32 |
|---|---|---|---|---|
| RS 1962 (rows re-derived) | 1.419 / 1.101 / 1.195 | | | +0.0013 |
| Table I epsilons x 1/2 | 1.419 / 1.054 / 1.094 | | +0.0095 | +0.0216 |
| Table I epsilons x 1/10 | 1.419 / 1.020 / 1.026 | **+0.0194** | +0.0273 | +0.0393 |

The kappa sensitivity, checked separately at degree 32 with the rows fixed: every kappa 1% smaller gives +0.0058, and 2% smaller
gives +0.0116. tau and t are near-optimal (tau = 1/4 or 7/20 gives about +0.0005; t = 2/64 or 4/64 gives no positive direction).

**bb R3: the proxy is the wrong shape (CITED-READ rs1962 + COMPUTED by bb).**
- **It understates modern bounds by orders of magnitude.** Table I (psi) is nearly flat at about 3e-3 over b = 30-37, where a
  25,000-zero verification runs out of height. A sqrt(x)-type modern bound is 1e2-1e5 times sharper over the rows' range
  (eps_RS * sqrt(x) = 162 at b = 18.4, 1.2e4 at b = 30, 2.1e5 at b = 36).
- **Kappa saturates on another term.** At 2^50 under x1/10, kappa - 1 = 0.020 while 2 eps is only about 6.4e-4. So a
  split-count, Bonferroni or gamma term binds (INFERRED); P0 must name it.
- **Only Table I was scaled.** Rows a <= 26 sit below b = 18.4 and use RS Thm 4 (4.0% at 2^18 against 0.2% for 1/sqrt(x)). The
  envelope's Thms 6, 9, 14 and (3.21) were not scaled either.

The table above therefore shows the DIRECTION, not the size. P0 is replaced by bb's three runs (section 2).

**Revised reading.**
- **(ii) Sharper prime inputs, acting mainly THROUGH KAPPA, are the dominant lever.** With epsilons 10x smaller, even
  DEGREE 20 clears [560, 565] by +0.019, a margin comparable to the released [570, 580] band. At degree 20 our existing X1-abs
  accounting is adequate, so lever (ii) needs no new mode machinery.
- **(i) Kernel degree** is secondary and stacks on top.
- **The smallest scales are untouched.** kappa at a = 18-20 (about 1.42) did not move at all. There the binding prime input is
  RS Theorem 4's 1 +/- 1/(2 log x), not Table I. Modern bounds, or COMPUTED prime data (exact theta at those scales, which is
  q-free prime data, not a per-d search), could cut it too. That headroom is untested.

An earlier same-day reading ("tops out near 563") was wrong and has been withdrawn. The -0.00566 seen at degrees 20-24 was the
ramified term alone, because the optimiser found no positive direction (Q78_SCOPE v1.5 §7 records the correction).

## 2. Workstreams

| id | what | depends on |
|---|---|---|
| P0 | **Pre-gate, lead, short jobs only (bb R3).** All runs at degree 20 with X1-abs (no new machinery), with the rows re-derived, at d = 1/4 and 1/5. (i) The CEILING: eps -> 0 in EVERY prime slot (Thm 4, Table I, Thms 6, 9, 14, (3.21)). Report the gap and the NEXT binding constraint in the kappa test. (ii) A STAND-IN profile eps(x) = 1/sqrt(x) in every slot. (iii) Exact computed data for x <= 1e12 with RS above, which isolates S2b; this needs the certified computation of S2b, so it runs after the gate. S2's sources are then chosen from (ii) and (iii): a moderate source may already reach the ceiling. Also: (a) conditioning of degree 28-36 at 250 and 400 digits (for S1 only); (b) reach on [555, 560] and [550, 555]. Output: `P0.md` with md5s, sent to bb. | none |
| S2c | **Mertens slot by partial summation (bb N1).** Derive A(x) - log x - E >= -(explicit) for x >= e^m from the accepted theta bounds: Büthe (1.6) for R(x)/x, PT2016 theta < x on [x, 1.39e17], and a DECREASING theta - x bound for x > 1e19 (to be read and double-transcribed in S2; a constant eps makes the tail integral diverge). Certified in Arb; it replaces RS (3.21)'s 1/(2 log x). | S2 |
| S2b | **Computed prime data at small scales.** For x up to about 1e12 (rows a = 18 to about 40), replace analytic theta bounds in the sieve and in the envelope by certified computed values: segmented-sieve theta at grid points plus monotonicity between them, frozen with md5s and checked against published tables. This is prime data, independent of q, so it is not a per-d search (cf. Q78 §7.1 U3; bb R2 agrees). It is cheap and attacks the kappa ~ 1.42 rows directly. bb R2 conditions, written into the KT as item 1b: (a) prime functions only, never chi_{-d}(p), splitting, norm-form or class data; (b) the grid and x-range fixed per band, nothing tuned per integer; (c) certified computation: exact segmented sieve, a rigorous log-sum (Arb, or fixed-point integers with a per-term bound; naive doubles over about 3.8e10 terms are NOT acceptable), monotone interpolation, md5 freeze; (d) control C10. Above about 1e12 (rows a > 40), S2 is still needed. **bb N2 (implementation):** d_low(m) must hold for EVERY x >= e^m, so code it as 1 - max(1.95 e^{-m/2}, eps_tail), where eps_tail is the bound above 1e19. 1 - 1.95 e^{-m/2} alone is valid only for a <= 53. c_up = 1 + 2e-8 is uniform. **bb N4:** every modern value is RELAYED, PENDING FILES until S2's two-reader transcription. | P0 |
| S1 | **X1-signed** (now SECONDARY: needed only for degree > 20 on top of S2). Evaluate the Poisson modes of the norm series as ONE signed sum over modes, `M(v) = sum_{(b,n)} sum_j c_j F(d_j) m_{b,n}(s_j, v)`, with `m_{b,n}(s, v) = 4(-1)^{nb} pi^s n^{s-1/2} (bv)^{1/2-s} K_{s-1/2}(2 pi n b v)/Gamma(s)`, `v = sqrt(q)/2`, `s_j = 1 + d + je`, in Arb at precision about log2(S) + 120 bits (about 270 bits; bb R6). An optional alternative (bb, INFERRED): move the j-sum inside the K_nu integral representation. Then: (a) truncate at nb <= N, with the tail bounded in absolute value, since each mode is about e^{-2 pi n b v}, roughly e^{-74 nb} at q of about 560; (b) make it uniform over the band by a Taylor model in v on cells, with the coefficients exact point evaluations (arb_series) and a Cauchy-estimate remainder on a complex disk, the method of band81.py; (c) add `sup_band |M(v)|` as a uniform error at Q0, in place of X1-abs. This keeps section 8.1 unchanged; only the error term changes. | P0 |
| S2 | **Modern explicit prime inputs.** Replace or augment RS 1962 Table I, Thm 4 and Thm 9 in the ranges P0 (i)-(ii) flag with sharper published explicit bounds for theta(x) and psi(x). Post-gate reading list (located and relayed by the contrarian; RELAYED, PENDING FILES until read here): BKLNW 2021 Table 13; Büthe 2018 (1.5)/(1.6); Platt-Trudgian 2016 Thm 1; and, for S2c, a DECREASING theta - x bound above 1e19. Each input is CITED-READ, with theorem or table number and page, and transcribed as data with page cites (like rs_table_I.json, md5-frozen). Then a TRUTH TEST: every transcribed bound is checked against exact theta(x) and psi(x) on a grid up to 1e9, plus the published table points beyond. Several such bounds rest on numerical verification of RH up to a height. These are the same input classes as RS 1962, at larger scale (bb R1), and were ACCEPTED by the user on 2026-10-26 (§5). Label them, with the chain of sources. | P0 (i)-(ii) |
| S3 | **Kernel search at high degree.** Run the eigenproblem at the precision P0(a) sets; round to an integer P (h stays >= 0 exactly); add (d, e, degree) scans and, optionally, Lukacs-type positive families. Only the certified gap counts. | S1 |
| S4 | **Bands and schedule.** Bands [Q*, 565] with OUR rows (own_params.py: minimal kappa, sieve sizes, gamma = max beta/4 rounded up), each certified: gap at Q0 > 0 with X1-signed; section 8.1 on Taylor cells; the H-monotonicity criterion. Then the finite range below Q* by reduced forms. Q* is whatever certifies. | S1-S3 |
| S5 | **Independent replay** by bb with its own code (high-precision floating point, plus its own signed-mode evaluation), band by band, after our numbers are frozen and md5-sent. | S4 |
| R | **Release** (only on the user's word): a new version of tenth-discriminant, comparison/ updated or a new directory, labelled NOT kernel-checked like v1.3.0. | S5, the user |

## 3. Kill test KT-CMP3 v1 (PROPOSED)

KT-CMP2 v1 items 0-7 apply unchanged unless amended here. A claimed cutoff Q* < 565 counts only if every item holds.

- **0. Statement.** h(Q(sqrt D)) = 1 for fundamental D < 0 implies |D| < Q*. List every input with source and lines: the bands,
  CN-1's d <= 652, the finite check below Q*, and the prime inputs by range.
- **1. Labels.** PROVED, CITED-READ, CERTIFIED or COMPUTED for every load-bearing step; nothing FROM MEMORY. Every new prime
  input is read at source and transcribed with page cites. Transcriptions in (1e9, 6e15], where C9 cannot check them, are
  DOUBLE-transcribed (two independent readers), with spot checks against published exact values (bb R5).
- **1b. Computed prime data (S2b).** bb R2's conditions (a)-(d) hold. The data are prime functions only, on a grid fixed per
  band, certified, and frozen.
- **2. Independence and freezing.** Our band numbers are frozen and md5-sent to bb before any comparison (bb's protocol). Nothing
  of v6.1 is copied. Parameters are ours.
- **3. Controls:**
  - **C1, truth sandwich.** C1a at q = 163 (and 67 and 43 where valid) is re-run with the NEW prime inputs and the NEW error
    accounting, stage by stage, as in CMP-2. C1b is VACUOUS (bb R4): at small q the sieve certifies no row, as
    in CMP-2's entry 9. It is recorded, not run; C1a is the real control.
  - **C2, regression.** With the v1.3.0 configuration (RS 1962, X1-abs, degree 20), [560, 565] must still FAIL, and the four
    released bands must reproduce freeze v8 byte for byte.
  - **C3, degradation.** A new prime input made 1% worse, or one row's kappa made 1% worse, must lower the gap at first order.
  - **C5, X1-signed against X1-abs.** For a degree-20 kernel, the certified sup |M(v)| must lie below the X1-abs bound on every
    released band. Signed can only be sharper.
  - **C6, mode cutoff.** N and 2N must agree within the certified tail bound.
  - **C7, sign and normalisation of the modes.** At three sample q, the signed mode sum plus F_q must match a direct lattice-sum
    evaluation of A_q(s) at a real s > 1 to the lattice sum's own error. This is the CN-1 M1 lesson.
  - **C8, Taylor-model stability.** Order k and k + 4, and cell widths w and w/2, must agree within their remainders.
  - **C9, input truth test.** Every transcribed prime bound must hold against exact theta and psi on the grid (S2).
  - **C10, computed-data controls (bb R2(d)):**
    - an independent second computation of the S2b grid (bb's S5 may be it);
    - a reverse truth test: the computed values must satisfy RS 1962's own inequalities, e.g. Thm 4 (p. 70);
    - a mutation control: one grid value bumped up by one unit in its last place must be caught.
- **4. Certification.** Arb with outward rounding everywhere. S-aware precision, recorded per band. Uniformity in q over each
  band by section 8.1 and by the Taylor model in v for M(v). Explicit tail bounds.
- **5. Independent replay** (S5). bb reproduces each band's gap to its stated tolerance with its own code, including M(v).
- **6. Kernel check.** NOT claimed. Any release says "NOT kernel-checked" first, as v1.3.0 does.
- **7. Governance.** Nothing leaves the team without the user's word. The user writes any public comment. AI use is disclosed.
  Attribution is checked at source. A new cutoff goes to the user before anything else.
- **8. Size rule (proposed; the user's call).** A release needs Q* <= 560, a gain of at least 5. A smaller certified gain is
  recorded in the memo and not released, to avoid version churn.

**Stop rules:**
- **T1 (P0).** At degree 32, if the eigenvalue moves by more than 10% between 250 and 400 digits, or if main minus ramified on
  [560, 565] is not positive at both precisions, re-scope before any agent work.
- **T2 (S1).** If the certified sup |M(v)| over a band exceeds 25% of the main gap at the degree S3 needs, lever (i) has failed.
  Report it, and continue with lever (ii) alone (degree 20, X1-abs).
- **T3 (S2).** If no source sharper than RS 1962 in the P0 (i)-(ii) ranges can be read at source and passes C9, lever (ii) has failed.
  Report it.
- **T4.** If no band below 565 certifies with the levers that survive, the outcome is an honest negative memo with the measured
  certified gaps, and the method's measured reach. This is still a useful number for the challenge's comparison.
- **T5, budget.** 6 agent-days without a certified band below 565: stop and report.

## 4. Effort and order

- **P0:** the lead, before the gate, short jobs (about 1-2 hours of compute). It may move the plan.
- **After the gate (revised order: lever (ii) first):**
  - S2 plus S2b: about 2 agent-days, including reading at source, transcription, the truth test and the computed prime data. This
    is now the core.
  - S1: about 2 agent-days, only if S2/S2b leave the cutoff above the target, or to stack degree on top.
  - S3 and S4: about 1.5 agent-days.
  - S5: bb.
- **Total:** about 5-6 agent-days. Q78-1 Tracks A and B start at the same time; the user sets the priority if capacity is short.
- **Resources:** Arb via python-flint; at most 8 workers, with BLAS threads pinned to 1. No Lean.

## 5. Decisions for the user (before approval)

**THE USER'S DECISIONS (2026-10-26):** "agree with accepting the modern prime bounds at the larger scale. Yes, the release threshold.
Priorty granted."
1. **Modern prime inputs at the larger scale: ACCEPTED.** They are labelled in any release with the full chain of sources: "RS
   1962, which uses Lehmer 1956's 25,000 zeros"; BKLNW 2021 (computation only); Büthe 2018 (zeros to height 1e11).
2. **Size rule KT-CMP3 (8): ACCEPTED.** A release needs Q* <= 560.
3. **Priority: CMP-3's prime-input work (S2/S2b) runs FIRST** when agents are available (Wed 2026-10-28 16:00 ET), ahead of
   Q78-1's tracks.

The original options follow, for the record.

1. **Scale and replication of the prime inputs, NOT a new input class (bb R1, CITED-READ rs1962.pdf).** RS 1962 itself rests on
   numerical RH verification, "the first 25000 zeros ... have real part equal to 1/2", Lehmer 1956, §6 p. 78. It also rests on
   computed prime tables: Lehmer's table to 1e7, the Rand list to about 1e8, and Rosser's own checks (§5 pp. 74-75, §3 p. 70).
   So v1.3.0 already depends on both kinds of input. S2 and S2b only extend them: verification to a far greater height, and
   computed primes to about 1e12.
   - The decision: accept that larger scale, with independent replication (C10, S5).
   - Recommendation: accept it, labelled, and name the chain in any release ("RS 1962, which uses Lehmer 1956's 25,000 zeros";
     "Büthe-type bounds, which use verification to height T").
2. **The size rule KT-CMP3 (8)** (Q* <= 560 to release): accept, or change the threshold.
3. **Priority against Q78-1** if agent capacity is short. Recommendation: P0 now, then S1 beside Q78 Track A.

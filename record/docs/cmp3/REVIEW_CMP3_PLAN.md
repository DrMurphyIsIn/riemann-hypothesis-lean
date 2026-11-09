# REVIEW_CMP3_PLAN: the CMP-3 plan (v1 DRAFT rev 1)

*AI review by bb, NOT an operator read-back.* 2026-10-26.

**What was reviewed.** `cmp3/PLAN.md`, md5 d5b14853bb59b68c794030f7970e5dd5, 150 lines; the pre-edit copy is
PLAN_v1_draft0_046b468e.md. It is a proposal only. Nothing is executed before the gate (Wed 2026-10-28 16:00 ET) and the user's
approval.

**What bb did.** All read-only, plus one short script:
- read RS 1962 at source: `cmp2/refs/rs1962.pdf`, md5 357d126e, via pdftotext;
- read the frozen Table I: `comparison/data/rs_table_I.json`, md5 2fc5051e;
- ran `bb_rs_eps_profile.py` (md5 861aac6c; output 2ea38482), which compares Table I's epsilons with a 1/sqrt(x) STAND-IN
  profile over the rows' range. The stand-in is not a theorem.

## Verdict

**The plan is SOUND in structure, and the reordering (lever (ii) first) is right.** Before approval, fix three things:
- **R1.** The §5 decision 1 framing is factually wrong. RS 1962 already rests on numerical RH verification and on prime tables.
- **R2.** The lead's first question: S2b is q-free under U3. It holds, with four conditions that should go into the KT.
- **R3.** The lead's second question: "epsilons x 1/10" is not the right proxy. Real modern bounds are 10^2 to 10^5 times sharper
  than Table I over the rows' range, not 10 times, while kappa appears to saturate on other terms. P0 should therefore measure
  the epsilon -> 0 ceiling of lever (ii), and apply the improvement to ALL prime inputs, not only Table I.

Smaller items are R4-R8. None blocks P0.

## R1 (factual; CITED-READ): §5 decision 1 is not a new input class

§5.1 and S2 call prime inputs "that rest on numerical RH verification" a "new input CLASS". RS 1962 itself already rests on both
kinds of computation (rs1962.pdf, md5 357d126e, pdftotext):
- **Numerical RH verification.** §6, printed p. 78: "The most significant sharpening of results from Rosser [12] arises from the
  fact that it is now known that the first 25000 zeros of the zeta function have real part equal to 1/2, as shown in Lehmer [8]
  and Lehmer [9]." Reference [8] is D. H. Lehmer, Acta Math. 95 (1956).
- **Computed prime tables.** §5, printed pp. 74-75: D. N. Lehmer's table of primes to 10^7, the Rand list to "slightly beyond
  10^8", and "By use of Lehmer's Table, Rosser verified Theorem 16 and the right half of (4.5) for x <= 10^6 ... extended to 10^7".
  §3, p. 70: corollaries "can be verified by reference to Lehmer's table of primes".

So the released v1.3.0 cutoff already depends, through RS 1962, on a numerical verification of RH (25,000 zeros) and on computed
prime tables. Neither S2 (Büthe- and Platt-type inputs) nor S2b (computed theta) adds a class. They extend the same two classes
to a much larger height and range: on the order of 1e12 zeros (FROM MEMORY), and x up to about 1e12.

**Restate decision 1** as a question of scale and replication. Something like: "The modern inputs rest on far larger
verifications (Platt-type, interval arithmetic, FROM MEMORY), each run once by its authors. Accept, labelled, with the dependency
chain named in any release?" bb's recommendation is unchanged: accept, labelled.

Any release should name the chain explicitly, for example "RS 1962 (which uses Lehmer 1956's verification of the first 25,000
zeros)".

## R2 (the lead's question (a)): S2b is q-free under U3

**Yes.** U3 forbids using a property of an individual d (class numbers, values of L(s, chi_{-d}), per-d computations).
- Values of theta(x), psi(x) or pi(x) are facts about the primes. They are the same for every q in a band.
- They enter the certificate in exactly the slots where RS's bounds sit now, as functions of x.
- In role, they are what RS 1962 does with Lehmer's tables (R1).

**Four conditions, to write into KT-CMP3 (items 0, 1 and 3):**
- **(a) Prime functions only.** The data are theta, psi or pi (or prime lists) at grid points. Never chi_{-d}(p), splitting data,
  norm-form values or class data for any d. That would be a per-d search.
- **(b) Band-level use.** The grid and the x-range are fixed per band, from the band's rows. Nothing is tuned per integer q.
  This is the same rule as CMP-2's q-free certificates (safeguard S1 of 10-25).
- **(c) Certified computation.**
  - Use an exact integer segmented sieve.
  - Sum log p rigorously: in Arb, or in fixed-point integer accumulation with a per-term rounding bound. At about 3.8e10 terms
    to 1e12, naive double summation is not acceptable.
  - Pass to non-grid x by monotonicity.
  - Freeze with md5s.
- **(d) Controls (a new C10).**
  - An independent second computation of the grid values (bb's S5 can be it).
  - A reverse truth test: every computed value must satisfy RS 1962's own inequalities, for example Theorem 4 (p. 70), wherever
    they apply.
  - A mutation control: one grid value perturbed upward by one unit in its last recorded place must be caught.

**One caution.** S2b's reach is the computed range. Above about 1e12, rows a > 40 still need analytic inputs (S2).

## R3 (the lead's question (b)): "epsilons x 1/10" is not the right proxy

Three problems.

- **(1) It understates the available improvement by orders of magnitude.** Table I (for psi) is nearly flat at about 3e-3 over
  b = 30-37, which is the height-truncation regime of a 25,000-zero verification. A sqrt(x)-type modern bound would give a
  relative error of about 1/sqrt(x).
  - The shape is FROM MEMORY, on the order of Büthe-type bounds for x <= 1e19; it must be read at source.
  - bb's stand-in ratio eps_RS(b) * sqrt(x) is computed below.
  - So a real source would be 10^2 to 10^5 times sharper than Table I across the rows, not 10 times.

  | b | x | eps_RS(b) | eps_RS * sqrt(x) | row a |
  |---|---|---|---|---|
  | 18.4 | 9.8e7 | 1.63e-2 | 162 | 26.5 |
  | 22 | 3.6e9 | 9.29e-3 | 556 | 31.7 |
  | 26 | 2.0e11 | 5.16e-3 | 2.3e3 | 37.5 |
  | 30 | 1.1e13 | 3.62e-3 | 1.2e4 | 43.3 |
  | 34 | 5.8e14 | 3.26e-3 | 7.9e4 | 49.1 |
  | 36 | 4.3e15 | 3.21e-3 | 2.1e5 | 51.9 |

- **(2) Kappa appears to saturate on something else.** At 2^50 the plan's rows give kappa - 1 = 0.020 under x 1/10, while
  2 eps is only about 6.4e-4 there. So kappa - 1 is already set mostly by another term: the split-count bound, the Bonferroni
  terms, or gamma log(q/Q0) (INFERRED; P0 should name it).
  - Beyond some point, sharper prime inputs buy nothing.
  - Which source is needed depends on where that point is. If a moderate source reaches the ceiling, the large-verification
    sources, and possibly decision 1, are not needed.
- **(3) It scales Table I only.**
  - Below b = 18.4 (rows a <= 26, x < 1e8) the binding input is RS Theorem 4 (p. 70): x(1 - 1/(2 log x)) < theta(x) for
    x >= 563, and theta(x) < x(1 + 1/(2 log x)). That is a 4.0% relative error at 2^18, against 1/sqrt(x) = 0.2%, and exact data
    error near 0. This is why kappa at a = 18-20 did not move.
  - The envelope's other RS inputs (Theorems 6, 9 and 14, and (3.21)'s E) were not scaled either.

**Replace P0's x 1/2 and x 1/10 rows with three runs:**
- **(i) Ceiling.** Exact prime inputs everywhere: epsilon -> 0 in every prime slot, Thm 4 included. Report the gap and which
  constraint binds next. This is the most informative single number for the plan.
- **(ii) Stand-in profile.** eps(x) = c/sqrt(x) in every slot (c = 1, labelled STAND-IN, FROM MEMORY shape), to see whether a
  realistic source reaches the ceiling.
- **(iii) S2b regime.** Exact data for x <= 1e12 and RS above, which isolates S2b's own worth.

All three at degree 20 with X1-abs, since lever (ii) needs no new mode machinery. Then S2's reading list is chosen by what (ii)
and (iii) show. The contrarian's at-source reading of Büthe, Dusart and Platt–Trudgian should report, for each source:
- eps(x) or the absolute bound over x in [2.6e5, 6e15];
- theta versus psi, and the conversion between them;
- the verification height it rests on.

## R4: C1b is vacuous

As in CMP-2 (R0 log entry 9), the sieve certifies no row at small q. So "band constants for [163, 163] must not certify"
passes trivially, and it is not a control. Either label it vacuous, or drop it. C1a (the stage-by-stage truth sandwich at 163,
67 and 43, with the new inputs) is the meaningful one. Keep it, run with S2b's data.

## R5: KT-CMP3 additions

- **Item 0.** The input list should include "computed prime data, by range, with md5s" and the dependency chain of every
  analytic source (R1).
- **Item 1.** Add R2 (a)-(d).
- **Item 3.** Add C10 (R2 (d)).
- **C9 (the input truth test).** The grid to 1e9 cannot check a transcribed bound in (1e9, 6e15], where most rows sit.
  - For that range, require double transcription by two separate readers, as bb did for all 120 rows of RS Table I.
  - Add spot checks against published exact values: pi(10^n) is known far beyond 6e15 (FROM MEMORY), and theta or psi values
    where published.
  - A transcription error that makes a bound stronger than the truth is otherwise caught nowhere.

## R6: S1 (X1-signed)

SOUND in outline: one signed sum, a tail bounded in absolute value, a Taylor model in v, and C5-C8. C7, the direct lattice-sum
check of sign and normalisation, is the right lesson from CN-1 M1.
- **Precision.** About log2(1e45) + 120, roughly 270 bits.
- **An optional alternative, INFERRED, to try before Taylor models.** Move the j-sum inside the integral representation
  K_nu(z) = ∫_0^∞ e^{-z cosh t} cosh(nu t) dt and bound the combined integrand. If F_j's dependence on j is mild, this may avoid
  the 1e45 cancellation analytically.
- With R3, S1 is secondary. The plan already says so.

## R7: smaller points

- **The probes.** They use d = 1/5; v1.3.0's bands use d = 1/4 (the CI log shows d = 1/4, e = 1/25). P0(a)'s d-scan covers this.
  State the probe's d next to each table, so that no number is compared across d.
- **§0's "changes no candidate until 547".** Confirmed: 547 is the next prime q = 19 (mod 24) below 565.
- **T1 (the conditioning stop) is good.** Apply it to the ceiling run R3 (i) too, if that run uses degree > 20.
- **The size rule (8)** is the user's call. If R3 (i) shows a large ceiling, consider reporting the method's measured reach,
  with the input class named, even when a release is not made.

## R8: what the probes do and do not show

The lead's caveats stand: eigenvalue main gaps only, no mode error, no §8.1 check, no integer rounding, conditioning unchecked.
Read as such, the second probe is a strong reason for the reorder. The +0.0194 at degree 20 with x 1/10 epsilons is on
[560, 565] only, and the band schedule below 560 is untested (P0(b)).

## Not covered

- The contrarian's at-source reading of the modern bounds (pending).
- P0's outputs (bb reviews P0.md when sent).
- Q78_SCOPE v1.6 (separate).

---

## Addendum 1: the delta check of rev 2-4 (PLAN f1412b1e) and P0 (P0.md f68913f5), 2026-10-26

*AI review by bb, NOT an operator read-back.* bb diffed rev1 d5b14853 → rev2 68c11649 → rev3 1e4064c2 → rev4 f1412b1e, read P0.md
to the end, verified its 51 file md5s, and ran a short EXPLORATORY check of its own (below).

### Delta check: PASS. KT-CMP3 v1 may come into force.

- **rev 2 matches R1-R7.**
  - R1: §5 decision 1 is restated as scale and replication, with RS's chain to Lehmer 1956 and its tables, cited by page.
  - R2: KT item 1b and the S2b conditions (a)-(d) are in, with C10.
  - R3: P0 is replaced by runs (i)-(iii), and R3's paragraph is added.
  - R4: C1b is marked VACUOUS.
  - R5: double transcription is required for (1e9, 6e15], with spot checks.
  - R6: about 270 bits, with the K_nu alternative.
  - R7: d = 1/5 is labelled.
- **rev 3** adds the P0 summary. Two notes on it follow (N1, N3).
- **rev 4** records the user's decisions verbatim, as relayed: "agree with accepting the modern prime bounds at the larger scale.
  Yes, the release threshold. Priorty granted." It also records the three decisions and the source chain.
- None of the notes below is a KT defect. Fold them into rev 5.

### P0 checks

- **Files.** All 51 md5s in P0.md match.
- **The probe code** imports from the lead's scratch directory copy `.../[session ref].../scratch directory/probe/code_p0`. bb verified that it is the
  released comparison/code with the one hook: 10 files byte-identical, and assemble.py = P0/assemble_probehook.py (1def2447).
  The hook's default A_CORR(L) = 1/(2L) reproduces the released term. Since scratchpads are transient, P0.md should state this
  equivalence.
- **Reproduced.** bb reran the realistic [560, 565] from its own copy (release + hook, `bbP0/`) and got +0.0271881 with x1 err
  0.000542, identical to the lead's reach_560_565.out (bb's output: mp_560_565_rs.out, md5 1e09c613).
- **All prime slots are covered.** In code, the prime inputs enter only through primes.c_up, primes.d_low, primes.C0 (in c_up and
  B_H) and the (3.21) term 1/(2 log M) in assemble.Kbase. E_RS is a constant, not an error bound, and _P,
  small_prime_consts and theta_exact are exact. The ceiling run patches all four slots, so run (i) is a true every-slot ceiling.

### N1 (substantive): the realistic-to-ceiling gap is ENTIRELY the Mertens (3.21) slot

The lead's "realistic" run kept RS's 1/(2 log M) for A(M) = Σ_{p<=M} log p/p. That is 0.024 at M = 2^30 and 0.014 at 2^52.
bb varied that one slot, keeping the lead's realistic c_up, d_low and C0 verbatim (bb_mertens_probe.py fd9a7ee1; degree 20,
X1-abs, rows re-derived, best d; certified gap at Q0 only):

| band | lead realistic (RS Mertens) | Mertens slot 0 | Mertens STAND-IN 4/sqrt(M) + 1e-6 | lead ceiling |
|---|---|---|---|---|
| [560, 565] | +0.0272 | +0.04693 | +0.04692 | +0.04698 |
| [553, 556] | +0.0009 | -- | +0.02053 | +0.0206 |
| [550, 553] | fails | +0.00897 | +0.00896 | +0.0090 |
| [547, 550] | -- | -- | -0.00282 (x1 err 0.00185) | (fails at [545, 550]) |

The output md5s are mp_560_565_zero 8651c012, mp_560_565_stand fde27232, mp_553_556_stand f07a4430, mp_550_553_stand e1bc830b,
mp_550_553_zero feac4d73 and mp_547_550_stand 8621036b.

- **What this means.** With a modern Mertens bound, the realistic profile IS the ceiling. The realistic target is therefore
  **Q* about 550, not 553**, and 547 is still out of reach at degree 20.
- **No new source class is needed.** Partial summation gives the bound from the θ inputs the user has already accepted:
  - A(x) - log x - E = R(x)/x - ∫_x^∞ R(t)/t^2 dt, with R = θ - t. This follows from A(x) = θ(x)/x + ∫_2^x θ(t)/t^2 dt and
    E = 1 - log 2 + ∫_2^∞ R/t^2.
  - Only the lower side is used. There R(x)/x >= -1.95/sqrt(x), the Büthe-type bound as relayed.
  - On [x, 1.39e17], -∫ R/t^2 >= 0, because θ < t there (Platt–Trudgian 2016, as relayed).
  - What remains is ∫ over (1.39e17, ∞) of max(R, 0)/t^2. That is about 5e-9 to 1e19 (the ψ bound, as relayed), plus a tail
    beyond 1e19.
  - So the bound is about 1.95/sqrt(x) + tail. bb's stand-in 4/sqrt(M) + 1e-6 is more conservative, and the table shows the
    coefficient does not matter: anything << 1/(2 log M) reaches the ceiling.
- **Add to S2's reading list:** a θ - x bound for x > 1e19 out to infinity (BKLNW's large-b table, or an RS- or
  Platt–Trudgian-type asymptotic; FROM MEMORY), read at source, to bound the tail integral. A constant eps does NOT do: its
  integral diverges. The bound must decrease in x. C9 cannot test this range, so double-transcribe it.

### N2 (implementation): guard realistic d_low over all x >= e^m

d_low(m) must hold for EVERY x >= e^m, including x > 1e19, where Büthe's range ends.
- The lead's 1 - 1.95 e^{-m/2} is valid only while 1.95/sqrt(e^m) >= the eps beyond 1e19, that is e^m <= (1.95/1.9667e-8)^2,
  about 9.8e15 (a <= 53).
- The probes' rows stop at a = 52 (a = 53 is dropped), so P0 is unaffected.
- S2 should code it as d_low(m) = 1 - max(1.95 e^{-m/2}, eps_tail) (valid for e^m >= 1423), so that no later row can pick up an
  invalid bound.
- c_up = 1 + 2e-8 is already uniform, by the relayed chain θ < x to 1.39e17, the ψ bound to 1e19, and 1.9667e-8 beyond.

### N3 (wording, rev 3)

- rev 3 calls the ceiling "exact prime counts". The ceiling is the eps -> 0 idealisation θ(x) = x in every slot. Exact counts
  satisfy θ(x) < x in range, so d_low < 1. Say "the eps -> 0 ceiling".
- After N1, §0's "realistic target of CMP-3 is Q* about 553" should read about 550, provided the Mertens slot is sharpened.

### N4 (record)

All the modern values in P0 are RELAYED, PENDING FILES: BKLNW Table 13, Büthe (1.5)/(1.6), Platt–Trudgian 2016 Thm 1 and the
1.9667e-8 tail. P0 labels them so. S2's two-reader transcription at source is what makes them inputs.

### Verdict

**PASS. KT-CMP3 v1 may come into force.** Fold N1-N4 into rev 5. N1 changes the plan's realistic target, not the KT. bb's probe
files are in [auditor's tree]/review_cn1/cmp3/bbP0/: bb_mertens_probe.py, the mp_*.out outputs, and code/ (release + hook).

The pre-addendum review is kept as REVIEW_CMP3_PLAN_pre_add1_d6d9c4c1.md.

---

## Addendum 2: rev 5 (PLAN 7d81ddfa), P0.md 3224e184 and Q78_SCOPE v1.8 56e6d509, 2026-10-26

*AI review by bb, NOT an operator read-back.*

- **rev 5: N1-N4 applied, VERIFIED.**
  - N1: the target is Q* about 550, with the table and probe cited, and the new S2c row (partial summation; a DECREASING tail
    above 1e19; a constant eps diverges).
  - N2: d_low = 1 - max(1.95 e^{-m/2}, eps_tail), valid alone only for a <= 53; c_up uniform. This is in the S2b row.
  - N3: the ceiling is the theta(x) = x idealisation.
  - N4: RELAYED, PENDING FILES until the two-reader transcription.
  - The header says KT-CMP3 v1 IN FORCE.
- **One stale row, which bb's Addendum 1 delta check missed.** R1 named both §5.1 AND the S2 row, but rev 2 restated only §5. The
  S2 row (PLAN.md l.117) still says "this is a new input CLASS: label it, and get the user's decision on whether it is
  acceptable (§5)". That contradicts §5's restated decision 1 and the user's acceptance. Fix three things in it:
  - the class sentence, to "the same input classes as RS 1962, at larger scale (R1); ACCEPTED by the user 2026-10-26 (§5)";
  - the candidate list, to the post-gate reading list: BKLNW 2021 Table 13; Büthe 2018 (1.5)/(1.6); Platt–Trudgian 2016 Thm 1;
    and the decreasing theta - x bound above 1e19 for S2c;
  - the dependency "P0(c)" (P0's (c) no longer exists), to "P0 (i)-(ii)".

  This is a wording fix, not a KT defect, so KT-CMP3 v1 IN FORCE stands. The miss is bb's: Addendum 1 checked R1 against §5
  only.
- **P0.md 3224e184.** The code_p0 provenance paragraph, the N3 relabel and the N1 note are correct. All 51 listed md5s still
  match.
- **Q78 v1.8 56e6d509.** The OpenAI LS item is CITED-READ via REVIEW_OAI_LS_PAPER (29c37e1b), worded accurately.

The pre-addendum review is kept as REVIEW_CMP3_PLAN_pre_add2_4237875d.md.

---

## Addendum 3: rev 6 (PLAN 6398713f), 2026-10-26

*AI review by bb, NOT an operator read-back.* bb diffed rev 5 (7d81ddfa) against rev 6: 3 lines changed, the header, S2 at
l.117 and T3 at l.168.
- **The S2 row.** It now carries the class sentence ("the same input classes as RS 1962, at larger scale (bb R1) ... ACCEPTED by
  the user on 2026-10-26 (§5)"), the post-gate reading list labelled RELAYED, PENDING FILES, and the dependency P0 (i)-(ii).
- **T3** now reads "P0 (i)-(ii) ranges".
- **Search results.** In rev 6, "P0(c)" occurs 0 times, "new input CLASS" 0 times, and "P0 (i)-(ii)" 3 times.
- **VERIFIED.** The CMP-3 plan review is CLOSED from bb's side. KT-CMP3 v1 IS IN FORCE. Next from bb: the E-B protocol when it
  is sent, and S5 replays after the gate.

The pre-addendum review is kept as REVIEW_CMP3_PLAN_pre_add3_c3057e13.md.

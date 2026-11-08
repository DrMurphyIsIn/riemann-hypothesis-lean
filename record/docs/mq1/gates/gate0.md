# MQ-1 gate 0: quasicrystal / structured large values below sigma = 9/13 (lead, [session id], 2026-10-18) — FINAL (recorded by bb)

Version note: this file = the recorded draft gate0_DRAFT.md 04faea30 (snapshot gate0_DRAFT_as_sent_04faea30.md) plus bb's notes G1
(the gap-region energy clause) and G2 (this note), REVIEW_GATE0_MQ1 7d22658a. Earlier drafts: gate0_DRAFT_pre_v2.md = draft v1 before
M0 was filled; gate0_DRAFT_pre_v3.md = draft v1 with M0 filled, before M0b.

conjecture1_proved = False. All the work is AI work. Nothing here is progress on RH: a zero-density bound, however sharp, never gives
N(sigma, T) = 0 (CORE's (W)). Reviews are AI reviews by bb (the Riemann Auditor), NOT operator read-backs, scoped as each record
states. The user decided (relayed in this session, 2026-10-18) that MQ-1 closes after M0 and M0b report, on M2's recorded negative.

## Verdict

**NO.** No candidate large-value estimate was proposed, so none passes KT-MQ1 v2 on paper. The round's output is the exact target (M1)
and a located obstruction for the Farey / random-energy route (M2), in the scope M2's record states and no wider.

## Kill test of record

KT-MQ1 v2 = MQ-1 PLAN.md (file d91dc6b5) Addendum 1 (md5 57ca44f1; in-force text out/KTMQ1_v2_in_force.md 706f6634), user-approved
as drafted, recorded by bb (REVIEW_PLAN_MQ1 21e0cffa). It requires KT-LV1 v2 items 0-7 (lv1/PLAN.md Addendum 1, md5 51dea875, with
the user's §B and §C rulings) and items Q1-Q4.

**Stop rule (KT-MQ1 v2 §F, verbatim):**

> **Stop rule.** The round stops at its gate if M1 shows the needed estimate (§A, quantitative per §D) is false (a counterexample family),
> or equivalent to a known open conjecture of at least Montgomery strength, or reduces to a polynomial-Freiman-type statement in ℝ with
> losses no better than the needed gain; or if no candidate passes KT-MQ1 v2 on paper.

**Clause that fired:** the last, "no candidate passes KT-MQ1 v2 on paper". The first three clauses did NOT fire: M1 exhibits no
counterexample family to the needed estimate, does not show it equivalent to a conjecture of Montgomery strength, and shows that
Freiman / PFR losses never enter, because the Meyer / approximate-group branch is empty in the window (M1 summary items 3-4).

## Closure rule (CORE.md :40–44, verbatim; file 263fc7da)

> A mechanism "passes the calibration set" iff (i) run on each zoo fake it FAILS at exactly the axiom that fake breaks, with the
> failing step named (DH, EP5/EPQ2: no Euler product; TW: FE + continuation; G: single pole + Ramanujan; N8/ζ_A: real weights;
> BDR-deletion, PT2: no FE / support), and (ii) run on the quadratic ζ_K it is consistent with the verified zeros (Platt 2016;
> Watkins 2004; Lu–Zaman–Zhao 2026). An empty calibration set is never "passed". A gate's verdict is NO unless a kill test is
> passed by a mechanism that also passes the calibration set.

No mechanism was proposed, so none passes the kill test, and the verdict is NO by this rule independently of the calibration set.

## Gate 0 question and answer

**Question (KT-MQ1 v2 §F, verbatim):** Is there a coefficient-agnostic large-value estimate beating MVT just below σ = 9/13 at τ just
above 2 − σ (with the companion estimate above 9/13), proved by a structural dichotomy that covers the critical configuration of the
bound it beats (MVT's below 9/13; the external or Guth–Maynard bound above), which moves the uniform exponent below 39/17 (or A(σ)
somewhere on [1/2, 0.874957]) and passes KT-MQ1 v2? If not: the exact quantitative statement that would be needed, and what blocks it.

**Answer: no.** The needed statement and what blocks it:

- **The target (M1, recorded: target.md d587523b with Erratum 1, REVIEW_M1 a5d641ad).** A* = 39/17 − δ needs, by TTY Cor. 43,
  LV(s, t) ≤ (3 − 3s) t/τ0* on (σ2, 9/13] × (τ_fail, τ0*], with τ0* = 51/(39 − 17δ), σ2 = (27 − 34δ)/(39 − 17δ); the deficit over MVT
  at τ0* is κ ≤ 289δ/(13(39 − 17δ)) ≈ 0.57δ. The companion estimate above 9/13 is stated in M1 §1.2.
- **The quasicrystal branch is empty (M1, PROVED).** Every MVT-size large-value set in the window has additive energy at the random
  floor, E(W) = N^{o(1)}|W|^4/T (GM Prop. 11.1 + Cauchy–Schwarz), and in the whole gap region E ≤ N^κ|W|^4/T with κ ≤ 0.57δ
  (M1 summary item 3), which covers the sizes where an improvement would act. High energy is excluded, not merely unforced. So the Meyer / BSG /
  Freiman branch of any dichotomy has nothing to act on; the critical case is random-energy.
- **The Farey / random-energy route is obstructed (M2, recorded: attempt.md 5dfa3034, REVIEW_M2 18539aa3), in this scope:** at MVT
  size with E at the random floor, Guth–Maynard's S3 bound fails by two independent excesses, the affine (Prop. 9.1's random-U term)
  (t + 3 − 6s)/2 and the Farey / energy term (7 − 10s)/2. The affine excess is the larger on the whole window (it exceeds the
  energy excess iff t > 4 − 4s; infimum 2995/42692, not attained). The Farey hypotheses (R2a)/(R2b), in their strongest form, remove
  only the smaller excess, so every D-AGNOSTIC bound of the |R|-functional (valid for every T^ε-separated W, as GM Props. 7.1–10.1
  are) stays at or above MVT: min(MVT, route) = MVT. Aligned Farey concentration is impossible for T^{2/3} ≤ |W| < T.
- **Not addressed by M2's obstruction (its recorded scope):** methods that keep the phases of R that GM discard at Prop. 7.1
  (l.1351–1356) and (7.6); methods that use D itself to bound the |R|-functional (as Prop. 11.1 uses D to bound E); methods not based
  on the r = 3 trace. The unaligned Farey configuration is neither exhibited nor excluded.

## KT-MQ1 v2 items Q1–Q4 and KT-LV1 v2 items 0–7

No candidate, so nothing to score. Q2 is answered negatively for the window: Meyer structure is excluded by M1's (E*), and Farey
structure is not load-bearing for D-agnostic |R|-functional routes (M2).

## M0 and M0b: calibration only (KT-MQ1 v2 §E, Q4)

KT-MQ1 v2 §E removes M0 from the stop rule: its regime contains no known example, so it cannot test the theorem. M0 and M0b are
reported as finite-N evidence only. Nothing in them is read as an asymptotic exponent, and they neither support nor refute (R1)/(R2)
beyond what the runs show.

- M0 (recorded: calibration.md 82600a4a, REVIEW_M0 ae7da00d; finite-N, N ∈ {512, 1024, 2048, 4096}, no exponent fitted; N-dependence
  reported as four values per line). Against a run-preserving shuffle of W (null2; the random-coefficient families sit at median |z| < 0.4
  against it), peak height maxI/|W|², energy E/|W|³, |W − W|/|W| and the rank-2/3 GAP ratio (clean sets only) separate AP-blocks from
  generic-blocks in about half the cells; the Bragg mass fraction does not; the Farey test at T^{1/3} measures an orthogonal arithmetic
  axis (characters, smooth supports, Bohr sets), with both block families at 0. The random 1-separated point set is the wrong null for
  large-value sets, which come in runs of consecutive points: every family, random coefficients included, separates from it. Separation
  thresholds |z|, |d| ≥ 3 are heuristic (3-sample sds with floors), not significance levels. Run history: the first-pass point-set
  jobs (396) crashed on a duplicate key and were rerun (396 rows, 0 errors). M0 makes no statement on (R1)/(R2), MVT or any LV exponent.
- M0b (recorded: evolve.md 558756fe, REVIEW_M0b c90727b9, with bb's correction of record; Telperion-style adversarial search
  for coefficients maximising the large-value count; finite-N, N = 512, 1024, 2048, 4096, 8192, 39 runs, 226052 evaluations). At all
  four targets, A (0.69, 1.30), B (0.70, 1.30), C (0.70, 1.00) and D (0.75, 1.50), the best sets found count 5.4–6.9 × N^{2−2σ}
  in every run, with the same factor at the τ = 1 control, where MVT = Montgomery is a theorem; the finite-N excess over 2 − 2σ is
  log(≈ 6)/log N. Nothing enters the gap at any N tested. Guth–Maynard-type blocks transferred with fixed parameters stay at
  4.0–4.5×; the log-chirp b_n = exp(−iβ log² n) is a second Montgomery-scale witness at 4.67–4.81× (prediction 4.62×, M0b's own
  stationary-phase heuristic, re-derived by bb); characters reach ≤ 0.17× and random signs 0–3 counts. Several set shapes reach
  Montgomery scale (at A, 5 of 10 best sets are near-APs). In bb's corrected form: GAP cover separates the near-AP best sets from
  blocks; Bragg peak height does so at A but not reliably at B or D. The least-squares slopes in the memo (block transfer over four
  octaves; tail shapes) are finite-N, method stated. The N = 8192 runs were budget-limited (lower bound), seed spreads come from 2–3
  samples, and the search maximised Σ|D| over the set rather than the count, so a stronger adversary could find a larger constant.
  The best sets (≈ 6N^{2−2σ}) lie outside the scope of M1's (E*), and B, D lie outside M1's window: M0b neither supports nor
  opposes (R1)/(R2)/(E*).

## Not established

- No new large-value estimate, and no improvement to A(σ) anywhere on [1/2, 0.874957].
- M2's obstruction is not a theorem about every method: phase-keeping, D-dependent and non-r = 3-trace methods are outside it.
- The unaligned Farey configuration is neither exhibited nor excluded.
- (R1), (R2a) and (R2b) remain CONJECTURED shapes; no method is known.
- M2's constants are not pinned (exponents only); M0 and M0b are finite-N.

## Statuses

- MQ-1 CLOSED NO on the user's decision, on recording of this gate by bb.
- Not progress on RH. conjecture1_proved = False.

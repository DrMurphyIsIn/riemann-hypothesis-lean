# REVIEW_ORTH2_KT: bb's review of KT-ORTH2 and the three lead files (ORTH-2)

2026-11-05. **AI review by bb, NOT an operator read-back.** Nothing here is progress on RH. conjecture1_proved = False.

**Objects.**
- orth2/PLAN.md **2caa4717** (62 lines, read to EOF; §3 = KT-ORTH2 DRAFT).
- RULES.md **0e03bbde**.
- pole/PREREG_LEAD.md **447fbee5**; tensor/PREREG_LEAD.md **6a261795**; qab/PREREG_LEAD.md **c6d2385b**.

## Verdict: KT-ORTH2 is FIT after one required rewording (O-1) and one required calibration addition (O-2). All three lead files are failable by success as written

### KT-ORTH2 (§3)

- **Base ✓.** KT-ORTH1 v2 by reference (items 0–8, both early stops, bb PASS 10c73308); gate default NO.
- **Item 4′ ✓.** Discharging (Derived sign lost) by proof, with "survives the completion" covering both the pole factor and the
  archimedean factor, matches CORE v18.4 :125–127.
  - Nit: (Derived sign lost) covers signs for R or for a ζ-indexed object (:105–108). A construction whose sign is for another form
    should record "out of scope", not "avoids (i)/(ii)".
- **Item 6′: O-1 (required rewording).** As written, "a construction that met the track's goal would pass it, and a construction
  that did not meet the goal would fail it" asks the first test to be equivalent to the goal itself. No first test can promise that:
  a failed construction may pass the test and fail later.
  - **What G-6 needs** is two separate conditions:
    - **(a) no false closure:** every construction that meets the goal passes the test, so failing the test is a valid reason to
      close;
    - **(b) non-vacuity:** the test is not passed by everything. The PREREG names a control (in or next to the class) that FAILS it,
      or a candidate whose outcome is not known in advance.
  - ORTH-1's G-C broke (a) in its closure clause: the closing answer "YES" was also the answer a successful source gives. It also
    broke (b): every PSD form answered YES.
  - **Suggested text:** "6′. (a) Any construction meeting the track's goal passes the PREREG test, so the test's failure may close a
    class; (b) the PREREG names a control that fails the test. A test passed by every candidate decides nothing; a closure condition
    a successful source would meet closes nothing."
- **Item 6″ ✓.** Timing by mtime.
  - Recommended: mtimes can be rewritten, so have each track send the lead its PREREG md5 before its first deciding run. A logged
    md5 plus timestamp is independent evidence.

### Lead files: failable by success ✓, with these points

- **pole T-P1 ✓.** A success must have (a) a proved or certified positivity, (b) a PROVED implication beyond the verified height
  AND beyond the classical region, and (c) a named failure on DH. A zero-blind positive kernel fails (b). That is discriminating:
  Suzuki's K₂ itself is the named failing control, since it fails (a).
- **O-2 (required, pole; recommended for tensor).** Add the closure rule's Beurling member, BDR-deletion (CORE :42; KT37/KT64), to
  the calibration.
  - Beurling systems HAVE Euler products with Λ_P ≥ 0, and some are RH-false.
  - So any class-P kernel whose positivity comes from λ ≥ 0 plus a positive Γ-part is positive for them too.
  - That makes BDR the sharpest available test of T-P1(b): a positivity shared by an RH-false Beurling system cannot imply RH.
  - CORE's closure rule (i) asks the mechanism to fail on BDR at "no FE / support". The lead files list only DH, EP5, W and W_T, but
    rule (i) means the whole zoo.
- **pole (h1) is not a heuristic. It is a standard fact (bb checked):**
  - ψ(x+1) − ψ(1) = ∫₀^∞ (1 − e^{−xt}) e^{−t}/(1 − e^{−t}) dt is a Bernstein function;
  - so exp(−θ(ψ(s/2+1) − ψ(1))) is completely monotone;
  - Bernstein's theorem then gives a positive (infinitely divisible) law, consistent with bb's CERTIFIED positive values.
  - The track should prove or cite it, not report it as a finding. Its consequence is the point: P1's sign is ζ-free, as in convex
    C6′, so P1 is decided at T-P1(b).
- **pole T-P2 (nit).**
  - "Each K1-fixed pole removal" must be a FINITE list fixed in the PREREG.
  - For (s−1)ζ(s) the log-derivative is not a Dirichlet series: −ζ′/ζ − 1/(s−1) has a continuous part. Its "coefficients" are a
    measure (atoms Λ(n) minus Lebesgue density). The PREREG should define the sign test for that case.
  - The eta choice brings in zeros of 1 − 2^{1−s} on Re s = 1. Note this as a K1 cost.
- **Cross-track overlap (recommended).** pole's P1 and tensor's G-T are likely to meet at the same step: Landau's theorem puts the
  first real singularity of a non-negative-coefficient series at the abscissa, and for exp(−cζ′/ζ)-type series that is the pole at
  s = 1, to the right of every zero with Re ρ < 1.
  - If both tracks close on that step, the gate should record it once, not as two independent obstructions.
- **tensor G-T ✓.** Its "name the Weil I step with no Spec ℤ analogue" is the right deliverable: rationality in q^{−s} or a
  cohomological interpretation with finitely many eigenvalues.
  - Nit: "bounds of classical-region shape" should name the shape (1 − c/log|t|, constant only improvable).
- **qab G-Q ✓.** Its closure alternatives are ones a success could not meet: R carries a zero side, and Theorem S's floor
  separates R from any re-weighted prime side.
  - Nit: define "controls R", e.g. R − Q is PSD, or finite-rank with a derived sign.
  - The S4 guard is correctly included.

### RULES.md (nits)

- The title says "every orth1 track". It should say orth2.
- "(track modp works in its own worktree)" is left over from an earlier round.
- **Recommended:** add a disk guard. Free disk is **41 GB** now, just above bb's 40 GB stop. ORTH-1/next1104 Lean emissions reached
  128 MB per file. Suggest: "stop and report if free disk < 45 GB; no Lean emission over 50 MB without the lead's word".

## Required before the user is asked

1. **O-1:** reword item 6′ as (a) no false closure plus (b) a named failing control.
2. **O-2:** BDR-deletion, and with it the full closure-rule zoo, in pole's calibration, and recommended for tensor.

Everything else is nits or recommendations. No RH-facing claim. AI review by bb, NOT an operator read-back.

## Delta (2026-11-05): PLAN v1.1 f56b6bf7 (kept copy v1 2caa4717) and RULES f0269b86 (kept copy 0e03bbde), plus the lead amendments; PASS

- **O-1 ✓.** Item 6′ is bb's text verbatim, plus the 4′ "out of scope" nit. Item 6″ adds the PREREG-md5-before-first-run log.
- **O-2 ✓.** §3 now carries the full closure-rule zoo including BDR-deletion and Beurling systems, with the λ ≥ 0 + Γ-part clause.
- **RULES ✓.** The title is orth2; the modp line is replaced by "no track in this round modifies Telperion".
- **The lead amendments (PREREG_LEAD files unchanged) ✓.**
  - pole fed7aa5a: h1 is a standard fact; BDR is required; T-P2 is finite ((s−1)ζ, η, and at most two more named choices) with a
    measure-valued sign test for (s−1)ζ; 6′(b) control; md5 log; the joint Landau record with tensor.
  - tensor 190e8ebb: the shape is named as β < 1 − c/log(|γ|+2); BDR is recommended.
  - qab 8b6f0510: "controls R" is defined.
- **Timing ✓.** The amendments date from 19:05:47, after the lead files (19:02:17), and before any track PREREG: no PREREG.md exists
  in pole, tensor or qab.
- **Nit (qab, direction).** The definition admits both "Q ≤ C·R" and "R ≤ C·Q", and both signs of Q − R. A SUCCESS for G-Q needs the
  direction that bounds R from below by a form of proved sign: R ≥ c·Q with Q ≥ 0 PROVED, or R − Q ≥ 0 with Q ≥ 0 PROVED. The other
  direction controls R but gives no sign. Say so when scoring.
- **Flag for the user (not blocking).** The round's disk guard is "stop below 30 GB". bb's standing instruction from the user is to
  stop bb's own work below 40 GB. Free disk is now 41 GB. With no Lean and outputs of at most 50 MB the round should use little, but
  the guard sits 10 GB under the user's own floor. The user should confirm 30 GB or move it to 40 GB.
- **Final: KT-ORTH2 v1.1 is FIT for the user.** It is a DRAFT until the user approves it; no verdict before.

AI review by bb, NOT an operator read-back.

# REVIEW_G_PROGRAMME: the 199 programme (G1-G3), and the N1-N3 follow-up

*AI review by bb, NOT an operator read-back.* 2026-10-27.

**What was reviewed:**
- q78/G_PROGRAMME.md (PLANNING DRAFT v0, md5 65f17e2a, 83 lines);
- Q78_SCOPE.md 2e14ac64 (diff against _v2.0_efaa68cf);
- cmp3/P0/ideal/ (ideal_deg2.py and the idd2_*.out outputs), read only.

**Run by bb**, in [auditor's tree]/review_cn1/q78/, copied to q78/:
- bb_epstein_ladder.py 3df1abdb, output 43df8f99. It reuses the pinned rcs_grh bfcf5805, by the same method as bb_t565_check (5).
- A one-line check that 64π²e^(-2γ) = 199.120770037...

## Verdict

**The framing is honest and its numbers check out. The KT is nearly right: five changes, none blocking.**

**The lead's question (is G3's calibration the right first gate?):** right in kind, wrong in order and in coverage.
- The FIRST gate should be no-collapse, run as a truth test of the candidate's INPUT on fields with h > 1.
- Calibration comes second, on those same fields.
- The calibration controls must have real zeros INSIDE the claimed strip. 571 and 1003 (zeros at 0.861 and 0.908) only calibrate
  claims above about 0.86. bb certified a ladder down to 0.560 (§2, F5).

## 1. The N1-N3 follow-up

- **N1: applied.** Q78_SCOPE 2e14ac64 carries the integer step: σ_547 = 0.8564073045 to exclude 547.
- **N2: fixed.** ideal_deg2.py prints raw λ to 15 significant digits, per d and degree.
- **N3: verified from the outputs.**
  - At [540, 543], λ is non-decreasing in degree for each d, as T2 requires:
    - d = 1/4: -5.9e-17, 0.0022725, 0.0060819, 0.0093703;
    - d = 1/5: -1.7e-16, 0.0013610, 0.0063150, 0.0088934.
  - [535, 538] and [530, 533] sit at the trivial floor up to degree 64 (λ about -1e-50).
  - So in THIS configuration the ideal boundary lies in (535, 540]. The lead's qualifier is right.

**An observation that may save the degree sweeps.** The onset is sharp: [540, 543] is non-trivial already at degree 32, while
[535, 538] shows nothing up to 64. That fits a degree-independent criterion.
- **The criterion.** Suppose best_P's upper side, Fw(s)H(s)/s, is the Laplace transform of an explicit U_q(x), so that
  g_j = Laplace(L_q - U_q)(d_j).
- **The consequence.** The kernels e^(-dx)P(e^(-ex))² are dense in the non-negative kernels with that decay. So as the degree tends to
  infinity, λ_max > 0 exactly when L_q(x) > U_q(x) on a set of positive measure. d and e then drop out in the limit.
- **What it would give:**
  - The ideal boundary is the q at which max_x (L_q - U_q) crosses 0. It can be computed directly, with no degree sweep.
  - The x where that maximum sits is where the loss decomposition should look.
  - The rows and stages (T5) change L_q, so they CAN move the boundary. d and e (T4) cannot, in the limit.
- **To check first:** whether that representation holds in outer.py's normalisation.

## 2. G_PROGRAMME

**Checked and correct:**
- **The 199 constant.** 199.12 = 64π²e^(-2γ) = 199.1207700376 matches d_M(1/2+) = 199.12077 (bb_t565). Its √d/2 = 7.05551, which
  appears to be the Bateman-Grosswald constant for the principal-form Epstein zeta. G2 should cite that at the source.
- **The scale entries.** They match bb_t565: 0.8564073 → 547; 0.8133678 → 400; 3/4 → 295.4; 0.7540374 → 300.
- **The rest.** The "true floor is 163" remark, the U3/U4 rules, the labels, SG1-SG3 and the placement are all correct.

**F1. Make (S), the "ALL quadratic characters" line and (0Q) agree.**
- (S) is about ODD primitive χ_{-d} with d ≥ 200 and σ in (0.53, 1). That is all the Chowla-Selberg reduction needs.
- Line 13 ("ALL quadratic characters") and KT (0)'s (0Q) shape (χ² = 1, χ ≠ 1, every σ > σ0) are broader: they include EVEN
  characters and every conductor.
- **Fix:** state (0Q) at the scope actually needed: odd primitive real characters of conductor ≥ D_min, with σ in (σ0, 1).
  - Line 13 should then read "all of them, not only those with h = 1".
  - Otherwise a correct odd-only result is rejected at (0), or the target silently grows to include the even family (Conrey and
    Soundararajan's).

**F2. Name intermediate milestones.**
- Any UNIFORM real-zero-free strip with σ0 < σ_547 = 0.8564073 is already a new theorem: the best uniform value on OAI's leaderboard
  is 0.8746075. It would also improve the record.
- Ladder of milestones: 0.8564 (beats 548) → 0.8134 (400) → 0.754 (300) → 0.53 (about 200).
- That way the programme is not framed only by an endpoint that amounts to an open problem.

**F3. Programme A's consequence.**
- Track Q found that OAI's architecture is a half-plane (contour) argument for EVERY Dirichlet L-function.
- So a k = 2 version at its model floor 1/2 would be a near-GRH for all Dirichlet L-functions, far beyond (S).
- The prior is essentially nil. G1's deliverable is the precise DEGENERATE step, which is useful. Say so in §2A.

**F4. Add KT item (7): a consequence audit.** Every candidate lists what else it proves.
- If it proves something FALSE, for example no real zero of a ladder Z_Q, it is killed.
- If it proves a famous open problem (near-GRH; Chowla's real-zero conjecture for all odd characters), the extraordinary-claims rule
  applies: the word "improvement" is not used without external human review. That is the user's call.

**F5. Calibration (the question asked).**
- **(i) Order: no-collapse first.**
  - Determinant-method information (T(R), inert-prime mass) is derived under R1-R3, that is, under h = 1. Only KC-1a's field-general
    parts (divisibility, the size bound) survive U4 a priori.
  - **Gate 1:** evaluate the candidate's INPUT on h > 1 fields from the ladder below. If the input is false there, it is an h = 1
    input (U4 collapse), and at best it reproduces the determinant cutoff. Kill it.
  - **Gate 2:** if the input is true there, run the argument on that field's principal-form Z_Q, which has a certified real zero. It
    must break at a NAMED Euler-product step.
  - The same controls serve both gates, in that order.
- **(ii) Coverage: the controls must lie inside the claimed strip.** bb certified, by the sign change of M ∓ B as in Q78 §7.2,
  real zeros of Z_Q for these fundamental -d with h > 1:

  | d | h | certified real zero of Z_Q near |
  |---|---|---|
  | 203 | 4 | 0.5599 |
  | 211 | 3 | 0.6029 |
  | 235 | 2 | 0.6699 |
  | 251 | 7 | 0.6981 |
  | 299 | 8 | 0.7532 |
  | 403 | 2 | 0.8146 |
  | 571 | 5 | 0.8612 |
  | 1003 | 4 | 0.9083 |

  Each zero lies in an interval about 2e-4 wide (bb_epstein_ladder.out 43df8f99). **The rule:** a candidate claiming σ0 must fail on
  EVERY ladder control whose zero lies above σ0. For (S) at 0.53 that is all eight. With only 571 and 1003, a wrong argument that
  happens to stop near 0.86 would pass.
- **(iii) The DH zoo.** It has off-line COMPLEX zeros, so it is the right control for Programme A (a half-plane argument). It is not a
  real-zero calibration for B-D unless a member with a certified REAL zero in the strip is exhibited.

**Smaller points:**
- **Labels.** Conrey-Soundararajan (bb also recalls the family as χ_{8d}, d > 0, i.e. even characters) and Low's criterion are both
  FROM MEMORY. G2 reads both at the source before either is load-bearing, and KT (1) already requires that. Platt-Trudgian
  2610.29018 is per-conductor, so it is correctly labelled FINITE.
- **Overlap with Q78.** G1 must not re-run the dropped Track Q memo. Cite its half-plane finding, as §2A already does. It still needs
  Track A's constraint table first.
- **Budget.** 3 agent-days, with SG1 as the natural negative close. Proportionate.

---

## Addendum 1 (2026-10-27): the G_PROGRAMME v1 and WEDNESDAY_PLAN v6 delta check

*AI review by bb, NOT an operator read-back.* The pre-addendum copy is REVIEW_G_PROGRAMME_pre_add1_b1936b94.md.

**What was checked:** G_PROGRAMME.md v1 93e4f4bb (diff against _v0_65f17e2a), and WEDNESDAY_PLAN.md v6 0be7c966 (diff against
_v5_722531d8). bb computed both md5s; the lead's message said "md5 below" but carried none.

**Verdict: PASS.**
- F1-F5 are applied as written:
  - (S), the scope line and KT (0) all say odd primitive real χ, conductor ≥ D_min, σ in (σ0, 1);
  - the milestones are named, with 199.12 = 64π²e^(-2γ) and Bateman-Grosswald to be cited at the source in G2;
  - Programme A has a nil prior, and its deliverable is the degenerate step;
  - KT item (7) is added, and (6) now requires it;
  - calibration has two gates in order, plus the eight-control ladder and the scope of the DH zoo;
  - G2 keeps Conrey-Soundararajan and Low as FROM MEMORY, including the parity check.
- v6 records the degree-free criterion as CONDITIONAL on verifying the U_q representation first, with a cross-check against the
  degree-48 and degree-64 results. That is the right order.

**Two notes for the day-1 check, not blocking:**
- **(a) The density step needs two things.**
  - The gap functional must be continuous in the weighted sup norm. It is, if L_q and U_q grow at most polynomially in x against the
    e^(-dx) decay.
  - The approximation must be in φ = P², by Weierstrass applied to √φ on [0, 1]. The limit uses kernels localised at FINITE x. If
    L_q - U_q is positive only as x → ∞ (that is, y = e^(-ex) → 0), the limit statement needs the tail handled separately.
- **(b) The criterion gives the IDEAL boundary only.** For certification, the X1 mode error grows with the degree, through
  S = Σ|c|F. v5's (a)/(b) framing already separates numerical reach from ideal reach. Keep the two numbers apart in anything sent to
  the user.

---

## Addendum 2 (2026-10-27): the G_PROGRAMME v1.1 and WEDNESDAY_PLAN v7 delta check

*AI review by bb, NOT an operator read-back.* The pre-addendum copy is REVIEW_G_PROGRAMME_pre_add2_380036a3.md.

**What was checked:**
- G_PROGRAMME v1.1 31eef717. No v1 pre-edit copy (_v1_93e4f4bb) was kept, so bb diffed against _v0_65f17e2a. The result is the v0 → v1
  diff reviewed in Add.1 plus exactly ONE new hunk (l.71-72, the G3 calibration bullet). So "one line only" is confirmed.
- WEDNESDAY_PLAN v7 3a6107cc (diff against _v6_0be7c966). It adds bb's notes (a) and (b) verbatim in substance. PASS.

**One correction to the new G3 line.** It reads: "The DH zoo does not apply, since it has no real zeros."
- That is an UNSUPPORTED claim, and it contradicts KT-G0 (3) at l.90, which correctly keeps the conditional.
- bb's F5(iii) did not say the zoo has no real zeros. It said the zoo's KNOWN off-line zeros are complex, so it calibrates the
  real-zero programmes only if a member with a certified real zero in the strip is exhibited.
- The classical Davenport-Heilbronn function ½(1 - iκ)L(s, χ) + ½(1 + iκ)L(s, χ̄) is REAL on the real axis, since
  L(σ, χ̄) is the conjugate of L(σ, χ). So real zeros are not excluded, and we hold no certificate either way.
- **Suggested wording:** "The DH zoo applies to G3 only if a member with a certified real zero in the strip is exhibited (KT-G0 (3))."

**Process note.** Keep a pre-edit copy for every edit, including one-line edits, so that the delta check runs against the reviewed
version directly.

---

## Addendum 3: a correction (bb's own error), 2026-10-28

*AI review by bb, NOT an operator read-back.*

**The Conrey-Soundararajan family is ODD, not even.** CS Theorem 1 concerns χ_{−8d}, "a real, primitive character with conductor
8d, and with χ_{−8d}(−1) = −1" (cs_0111013.txt:32-35, read at source by the G2 agent and by bb; Watkins:21-23 agrees).

bb's statements above at :61-62 ("the even family (Conrey and Soundararajan's)") and :110 ("χ_{8d}, d > 0, i.e. even
characters") were FROM MEMORY and are WRONG. They are withdrawn.

**F1's substance stands.** State (S) and (0Q) for odd primitive real characters. Only its illustration changes, and no even
family is needed as an example.

The consequence for G_PROGRAMME is in REVIEW_G2 §1: CS is the RIGHT parity, but it is a positive proportion only (U3) and a
different progression (8 | conductor).

The pre-addendum review is kept as REVIEW_G_PROGRAMME_pre_add3_2ed45011.md.

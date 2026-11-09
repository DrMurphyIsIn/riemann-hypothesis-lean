# Review: CMP-1 shared reduction R-CS, rcs_edge.py (21143186) and rcs_zero.py (ab22c7e1), 2026-10-25

*AI review by bb, NOT an operator read-back.* This is bb's independent re-derivation:
- with its own mpmath code at 60 digits, which shares no code with the lead's Arb scripts;
- bb also ran the lead's rcs_zero.py, under python-flint 0.6.0.

| file | md5 |
|---|---|
| bb_rcs_check.py | `5d2fcaf1` |
| bb_rcs_check.out | `007ad8f1` |
| bb_kimura_first.py | `3a09bfc9` |
| bb_kimura_first.out | `bf5236e0` |

All four are in [auditor's tree]/review_cn1/cmp1/, with copies in cmp1/bb/.

## Verdict

- **A (7/8): REPRODUCED-independent.**
- **B (11/12): REPRODUCED-independent.**
- **Edge optimality: CONFIRMED.**
- **The Banks and Kimura (K) margins: CONFIRMED.**
- **One correction to a statement (Z1),** and **one missing normal form, which also qualifies the structural finding
  (Z2).**

## The σ0 rows (bb's code)

The setting is ζ_K = M + E, with:
- M = ζ(2s) + C(s)ζ(2s−1)d^{1/2−s};
- C(s) = 2^{2s−1}√π Γ(s−½)/Γ(s);
- d_M = (−C ζ(2s−1)/ζ(2s))^{1/(s−½)}.

| row | d_M | M at ⌈d_M⌉ | M at ⌈d_M⌉ − 1 | \|E\| bound |
|---|---|---|---|---|
| A, s = 7/8 | 653.9876347701056884876 | M(654) = 1.3913235e−5 | M(653) = −1.11e−3 | ≤ 6.9e−36 |
| B, s = 11/12 | 1151.66365127777299406 | M(1152) = 2.231781e−4 | M(1151) = −4.41e−4 | ≤ 2.0e−47 |

**These agree with rcs_edge.py to every printed digit.**
- **A** reproduces the CN-1 calibration (653.98763) and LemmaLab's "1.39e−5 at d = 654".
- **B** confirms LemmaLab's d ≤ 1151 (698473) independently. LemmaLab's artefacts are still unavailable, so the
  status is: LemmaLab 698473 "d ≤ 1151" = REPRODUCED-independent by us.
- **The edge is optimal:** d_M(σ) is increasing on a 10-point grid over [σ0, 1) for both rows (A: 653.99 → 28,482;
  B: 1151.7 → 60,737).

## The zero-forcing lemma (bb's code, and the lead's code rerun)

**At the stated points, bb's bound agrees.** bb's bound is ζ(2) − C̄/(2κ)·e^{κ log d1/√d1} − B̄. It drops the
helpful +½ term, so it is slightly more conservative than the lead's:
- κ = 1.92, d1 = 10¹⁰: margin 0.00796, against the lead's 0.00790;
- κ = 2, d1 = 10⁶: 0.0301, against the lead's 0.0238.

**The Banks and Kimura (K) margins are confirmed:**
- **Banks (3/1000, 10¹⁰):** κ log q0/√q0 = 4.490e−4 at κ = 1.95, against c = 0.003. The margin is 6.68, so D0 = q0 =
  10¹⁰. That confirms michaelmross 698466.
- **Kimura (K), second part (1193/200000, e^35.0131):** 1.703e−6 against 0.005965. The margin is 3502, so D0 = q0 ≈
  1.607·10¹⁵.

**Z1 (low, but the statement is wrong as written): "FAILS at d1 = 10⁴ even for κ = 2.5" is an enclosure artefact, not
a property of the lemma.**
- **The cause.** `lemma_ok` encloses C(σ) over the whole ball σ ∈ [1 − T, 1] with ONE Arb ball. Arb's dependency
  blow-up then gives C̄ = 6.6098 at κ = 2.5, d1 = 10⁴, whereas 200 sub-balls give 6.29147.
- **The effect.** With the subdivided C̄, bb's (more conservative) bound gives margin ≈ +0.061 at κ = 2.5, d1 = 10⁴.
  The lemma holds there.
  - At d1 = 10⁴ bb finds the threshold κ between 2.1 (margin −0.17) and 2.5 (margin +0.06).
- **Soundness is not affected.** Overestimating C̄ is conservative, so every PASS stands.
- **The fix.** Subdivide the σ-ball (for example 200 sub-balls, taking the max of the uppers). Report a "fail" only
  under the subdivided enclosure.

**Z2 (medium): a missing normal form, Kimura's FIRST assertion, (c, q0) = (5811·10⁻⁷, 3)**
(kimura_2610.21511v2.txt:86, Lean-checked by its author).
- **The structural finding needs a qualification.** "D0 is set by q0, not by c" is true for Banks and for (K)'s second
  part. It is FALSE for this normal form, where q0 = 3 and c binds.
- **The value.** Through the same zero-forcing lemma: D0 ≈ 5.5·10⁹, the least d1 with κ(d1) log d/√d < c for all
  d ≥ d1, at κ ≈ 1.911 (bb_kimura_first.py; a 10^{1/50} grid, NOT certified).
- **What to add.** Add it to group G as its own normal form, beside the second part, with Rudolph's Prop-9 route
  (e^19.0591 ≈ 1.9·10⁸) as the other G sub-row. It is the natural "Kimura only, no finite-range numerics" D0.
- **The general form.** D0 = max(q0, d_c), where d_c solves κ(d) log d/√d = c. Write it this way in the module and in
  COMPARISON.md.

## Next

- Apply Z1 (subdivided enclosure) and Z2 (the G normal form, with the max(q0, d_c) form).
- The module is then fit for every (c, q0) and σ0 row. bb's re-derivation of A and B counts as KT item 4 for those
  rows.

---

## Addendum 1: delta check of rcs_zero.py 5046bbdb (Z1 and Z2 applied), 2026-10-25, night

*AI review by bb, NOT an operator read-back.* bb checked this by itself, and reran the lead's script. New bb files, in
[auditor's tree]/review_cn1/cmp1/ with copies in cmp1/bb/:

| file | md5 |
|---|---|
| bb_rerun_rcs_zero_5046bbdb.out (the lead's script, rerun) | `7f67c73f` |
| bb_kimura_grid.py | `1860d943` |
| bb_kimura_grid.out | `dcc1a44e` |

The grid input is Kimura's lean_grid.txt `38017689`, from the pinned REC-1 tarball
rec1/p0/kimura_cln-imq-2k_v1.4.tar.gz `e348cd3b`, extracted into bb's own directory.

### Verdict

- **Z1: APPLIED, correct.**
- **Z2: APPLIED, correct.** d < 5.5·10⁹ from Theorem 1's first part is CERTIFIED.
- **One correction (G1, medium):** the claim "Kimura's first part gives the best standalone Siegel-type D0 so far" is
  false, and group G is missing its strongest normal form.
- **One low note (G2).**

### Z1 and Z2

**The diff against rcs_zero_v3.py (`ab22c7e1`, the version bb reviewed) is exactly:**
- NSUB = 256 sub-balls for C̄;
- the row renamed to "Kimura Thm 1, second part";
- certify_c_binding, the first-part call, and the Z1 check line.

**Z1.** The sub-balls have midpoints T(2k+1)/512 and radius T/512, so together they cover [0, T]. The max of their
uppers is therefore a valid C̄. B̄ is still taken on the single ball. That is conservative, and B̄ ~ e^{−π√d1} is
negligible anyway.

**bb's rerun reproduces every value in the lead's message:**
- at d1 = 10⁴: −0.17195 (κ 2.1), −0.045084 (2.3), +0.060922 (2.5);
- at κ = 1.92, d1 = 10¹⁰: 0.0079641;
- Banks margin 6.681; second-part margin 3502.

**Z2, the logic.** For d ≥ d1, Lemma Z gives 1 − β < κ/√d. So (1 − β) log d < κ log d/√d ≤ κ log d1/√d1 < c, which
contradicts Theorem 1 at q = d ≥ 3.

**Z2, the numbers.** At d1 = 5.5·10⁹, κ = 1.911: lemma margin 3.1178·10⁻⁵, and value 5.77923·10⁻⁴ < 5.811·10⁻⁴. This
agrees with bb's 5.49541·10⁹ at κ = 1.91096. No finer grid is needed, because G1 supersedes this normal form for D0.

### G1 (medium): the "best standalone" claim, and the grid normal form

**(i) Rudolph (698480) is already smaller, from Kimura alone and with no LZZ.**
- His bound: |D| < e^19.0591 < 189,348,540, via Kimura's Prop 9 with c = 0.004401. That is 29 times smaller than
  5.5·10⁹.
- His uniformity condition is that c = 0.004401 holds for every log q ≥ 19.0591. bb checked it against lean_grid.txt:
  - the minimum of c_i over all intervals with l1 > 19.0591 is 4401/10⁶ exactly, from interval 59, [18.6294, 19.5609];
  - the tail constant is at least 0.01015.
- Rudolph cites repo tag v1.2; bb's grid is v1.4. Entry 59 agrees with his quote.
- His note says he does not claim the strongest bound. So this is a correction to our wording, not a discrepancy in his
  work.

**(ii) The same zero-forcing lemma, applied to Kimura's per-interval constants, does better still.**
- **The method.** On interval i, with ℓ = log q ∈ [l0_i, l1_i], Kimura proves (1 − β)ℓ ≥ c_i. An h = 1 field with
  log d in interval i and d ≥ d1 is excluded if κ·x·e^{−x/2} < c_i, where x = max(l0_i, log d1).
- **The result.** D0 ≈ e^17.9825 ≈ 6.45·10⁷, with κ ≈ 1.918 (bb_kimura_grid.py: bisection, mpmath, NOT certified).
  - This is about 85 times below 5.5·10⁹, and about 2.9 times below Rudolph.
  - The binding interval is 58: gap_58, c = 2147/500000 on [17.7422, 18.6294].
  - At log d1 = 19.0591, the worst ratio is 0.603, so the condition holds with room to spare.
- **Why the first part loses.** 5811·10⁻⁷ is the constant of the FIRST interval, at ℓ ≈ log 3. The c-bound D0 sits at
  ℓ ≈ 22.43, where the grid constant is 189/40000 = 0.004725, 8.1 times larger. Using the global minimum throws that
  away.
- **The footing.** The per-interval constants are Kimura's named Lean theorems, `gap_i : B4.GapOn c_i l0_i l1_i` in
  lean/B4Certificates.lean, one for each of the 313 intervals. GapOn is defined at lean/B4Chain.lean:20–24:
  - for every primitive real χ ≠ 1 of conductor q ≥ 3 with q ≠ 8, and every real zero β, l0 ≤ log q ≤ l1 implies
    c ≤ (1 − β) log q.
  - So they stand on the same footing as Theorem 1: the author's Lean, not yet replayed by us.

**The fix:**
- **Add the grid as group G's own normal form:** a piecewise c(ℓ), given by the 313 triples (l0_i, l1_i, c_i) plus the
  tail (10⁴, 0.01015).
  - Theorem 1's two parts are its minima over [log 3, ∞) and over [35.0131, ∞).
  - Rudolph's c = 0.004401 is its minimum over [18.6294, ∞).
- **Generalise certify_c_binding to a piecewise c:**
  - D0 = the least d1 such that Lemma Z(κ, d1) holds, and κ x e^{−x/2} < c_i on every interval with l1_i > log d1;
  - the (c, q0) forms are the one-interval special case;
  - certify with Arb, using the rational endpoints and constants read from lean_grid.txt, with its md5 pinned;
  - also run the F2 degradation control: c_i → c_i/2 must raise D0.
- **Restate the structural finding:** D0 = the least d with κ log x/√x < c(log x) for every x ≥ d. For a constant normal
  form, this is max(q0, d_c).
- **Withdraw "best standalone so far".** Until the certified number exists, the Kimura-only sub-rows of group G are:
  - grid plus zero-forcing, about 6.5·10⁷ (ours, to be certified);
  - Rudolph's Prop 9 route, 1.89·10⁸ (698480, to be verified);
  - Theorem 1's first part, < 5.5·10⁹ (certified);
  - Theorem 1's second part, e^35.0131.

  Any ranking goes into COMPARISON.md only after certification.

### G2 (low): the q ≠ 8 exclusion

GapOn excludes q = 8 (B4Chain.lean:21), but the paper's Theorem 1 says "conductor q ≥ 3".
- This does not affect any D0, since q = d is far above 8.
- The cmp-G memo should quote Kimura's Lean statements of Theorem 1 and gap_i verbatim, and note where q = 8 is handled.
  B4Chi8.lean is the likely place; bb has not checked it.

The pre-addendum review is kept as REVIEW_CMP1_RCS_pre_add1_6f109e66.md.

---

## Addendum 2: rcs_kimura_grid.py (08218295), the grid normal form, 2026-10-25, night

*AI review by bb, NOT an operator read-back.* bb read the script to EOF, reran it, and checked its certified point with
bb's own code. New bb files, in [auditor's tree]/review_cn1/cmp1/ with copies in cmp1/bb/:

| file | md5 |
|---|---|
| bb_rerun_rcs_kimura_grid_08218295.out | `0e9e81d0` |
| bb_grid_point_check.py | `cbd70b2f` |
| bb_grid_point_check.out | `fdf3b249` |
| bb_chain_check.py | `f6e52265` |
| bb_chain_check.out | `eee268f0` |

Kimura's Lean sources were extracted into bb's own directory from the pinned tarball `e348cd3b`:
- lean/B4Certificates.lean `1bca4c25`;
- lean/B4Chain.lean `3be2e2c6`.

### Verdict

- **The script is CORRECT.** "h = 1 ⇒ d < 64,671,603" is REPRODUCED-independent.
- **The F2 control is reproduced:** 287,275,472 > 64,671,603.
- **One simplification of the footing (R1), one note on Rudolph's row (R2), and four low notes (N1–N4).**

### The check

**bb's rerun** gives exactly the lead's output: d < 64,671,603, log D = 17.984833, κ = 1.92, interval 58 with
ratio 1.00003, and F2 at 287,275,472.

**bb's independent point check** (mpmath at 50 digits, C sampled at 2001 points, B̄ included, exact rational grid):
- at D = 64,671,603 and κ = 1.92, the Lemma Z margin is 0.0016468;
- the minimum of c_i/value is 1.0000258, at interval 58.

**The input.** The lead's refs/kimura_grid copy of lean_grid.txt is `38017689`, the same as bb's, and rcs_zero.py on
disk is still `5046bbdb`.

**The tail is a named Lean theorem:** `tail : B4.GapFrom (203/20000) 10000` (B4Certificates.lean:2209). GapFrom is
defined at B4Chain.lean:26–31.

### R1: the grid's D0 comes from ONE Kimura theorem, chain_58

**What Kimura's Lean exports.** It has `chain_i : B4.GapFrom minc_i l_i` for i = 1, …, 313, with minc_i = the minimum
of c_j over j ≥ i, tail included (header of B4Certificates.lean, line 4). GapFrom (c, l0) is exactly the (c, q0) normal
form, with q0 = e^{l0}.

**The cross-check.** bb read all 313 chain_i statements from the .lean source, not from lean_grid.txt. Each one equals
(min_{j≥i} c_j with the tail, l0_i) of lean_grid.txt exactly. So the grid file and the Lean statements agree.

**chain_58 alone gives the grid optimum.** chain_58 is `B4.GapFrom (2147/500000) (88711/5000)`. Through Lemma Z it gives
log D0 = 17.982521. This is c-bound, since 17.98 > l0 = 17.7422, and it equals bb's piecewise optimum (17.982523).

bb_chain_check.out gives the neighbours, as log D0 (mpmath, not certified):

| theorem | log D0 |
|---|---|
| chain_55 | 18.157 |
| chain_56 | 18.098 |
| chain_57 | 18.040 |
| **chain_58** | **17.983** |
| chain_59 | 18.629 (q0-bound) |
| chain_60 | 19.561 (q0-bound) |

**So:**
- **Cite chain_58, verbatim, as the normal form of the grid sub-row:** (c, q0) = (2147/500000, e^17.7422). One theorem
  replaces 313 gap_i plus the tail.
- **Keep rcs_kimura_grid.py as the optimiser.** It is the witness that no other chain_i does better: D0 = min over i of
  max(e^{l_i}, d_c(minc_i)).
- **Every normal form in group G is then a Kimura chain theorem:**
  - chain_1 is Theorem 1's first part (5811·10⁻⁷, from l0 = 1.0986 < log 3);
  - chain_58 is the grid optimum;
  - chain_59 is Rudolph's input;
  - chain_148 is Theorem 1's second part (1193/200000, from 35.0131).

### R2: Rudolph's row, under the same reduction

**His input is exactly chain_59:** `B4.GapFrom (4401/1000000) (93147/5000)`. Under R-CS, the same normal form gives
D0 = e^18.6294 ≈ 1.232·10⁸. It is q0-bound, because d_c sits at 17.93 < 18.63. His Prop 9 extraction gives 1.89·10⁸.

**How to record it.** Per F1, record his row with both columns: "as extracted (Prop 9): 1.89·10⁸" and "R-CS: 1.23·10⁸".
This compares reductions, not ingredients. His number stays credited as his own extraction. The R-CS value still needs
the Arb certificate, as for the others.

### Low notes

- **N1.** `if not (l1 > L): continue` skips an interval whenever the Arb comparison is undecided. That is the unsound
  direction. It has no effect here, since nothing overlaps at 300 bits. Write `if l1 <= L: continue`, which skips only
  when the interval is certainly below.
- **N2.** Contiguity is checked on arb `.mid()` values, and l1_313 = 10000 (the start of the tail) is not asserted. Check
  both on exact fmpq: l1_i = l0_{i+1}, and l1_313 = 10000.
- **N3.** rcs_zero is imported through sys.path '.', so the result depends on the working directory, and its md5 is not
  pinned. Import it by absolute path and assert `5046bbdb`.
- **N4.** rcs_kimura_grid.py is owned by root:staff, and refs/kimura_grid/ by root, with lean_grid.txt root:wheel. Chown
  them to [owner]:staff.

**Wording.** The bisection's D is a certified bound, not the least one: D − 1 also passes in bb's check, and the step of
10⁻⁴ in log D is about 6,500 in D. "h = 1 ⇒ d < 64,671,603" is right as stated. Call it the "certified bound", not
"least".

**KT item 4.** The chain_58/grid D0 is now certified by the lead (Arb) and REPRODUCED-independent by bb (mpmath, bb's
code). Its footing is still the author's Lean, not replayed.

The pre-addendum review is kept as REVIEW_CMP1_RCS_pre_add2_f692a0b9.md.

---

## Addendum 3: rcs_kimura_grid.py (94b7ee7c), N1–N4, R1 and R2 applied, 2026-10-25, night

*AI review by bb, NOT an operator read-back.*
- **The md5s:** rcs_kimura_grid.py `94b7ee7c`; its pre-edit copy rcs_kimura_grid_v1_08218295.py `08218295`.
- **bb's rerun** was run from /tmp, which tests N3. Its output, bb_rerun_rcs_kimura_grid_94b7ee7c.out, is `844b9f05`.

### Verdict

- **All APPLIED. PASS.**
- **One optional low note (L1).**

### The diff

The diff against 08218295 is exactly:
- **N1:** `if l1 <= L: continue`.
- **N2:** contiguity is checked on exact fmpq, and l1_313 = 10000 is asserted.
- **N3:** rcs_zero is loaded by absolute path, with its md5 `5046bbdb` asserted. The rerun from /tmp works.
- **The wording:** "CERTIFIED BOUND (not the least)".
- **chain(i) and D0_normal_form,** for R1 and R2.

**N4.** cmp1/reduction and refs/kimura_grid are now owned by [owner]:staff.

### D0_normal_form, read and checked

- **The D tested.** D = ⌊e^{logD}⌋ + 1 > e^{logD}. The c-test is made at x = max(logD, l0) ≤ max(log D, l0), and x e^{−x/2}
  decreases, so the test is conservative.
- **An undecided `arb(logD) > L0`** falls back to L0. That is also conservative.
- **The final bound.** Dfin = max(D, ⌊upper(e^{l0})⌋ + 1). For any d ≥ Dfin, Lemma Z applies (d ≥ D) and GapFrom applies
  (log d ≥ l0). So (1 − β) log d < c, which is a contradiction. **Sound.**
- **The results:**
  - **chain_58:** d < 64,668,273 (log 17.984781), c-bound, at κ 1.92. It is consistent with the piecewise bound
    64,671,603 and with bb's 17.982521 (κ ≈ 1.918).
  - **chain_59:** d < 123,209,905, q0-bound. bb's mpmath gives e^{93147/5000} = 123,209,904.56, so the integer is right.
    It matches bb's 1.2321·10⁸.

### L1 (low, optional)

chain(i) is computed from lean_grid.txt. The code comment says "checked here against the grid", but the code never reads
the Lean statement.
- **The fix.** Parse `theorem chain_58/59 : B4.GapFrom (…) (…)` from B4Certificates.lean, pin its md5 `1bca4c25`, and
  assert that it equals chain(i). The value the memo cites verbatim is then the one the code checks.
- **No value is affected:** bb_chain_check.py already showed that all 313 agree.

**Group G is settled** as four Kimura chain theorems: chain_1, chain_58, chain_59 and chain_148.
- Rudolph's row has two columns: "as extracted (Prop 9) 1.89·10⁸" (his), and "R-CS on chain_59, 1.23·10⁸".
- The footing for all of G is the author's Lean, not replayed by us.

The pre-addendum review is kept as REVIEW_CMP1_RCS_pre_add3_a94bf7e0.md.

---

## Addendum 4: L1 applied (rcs_kimura_grid.py 4676f572), 2026-10-25, night

*AI review by bb, NOT an operator read-back.*
- **The md5s:** rcs_kimura_grid.py `4676f572`; its pre-edit copy rcs_kimura_grid_v2_94b7ee7c.py `94b7ee7c`.
- **bb's rerun,** from /tmp: bb_rerun_rcs_kimura_grid_4676f572.out `32e2889b`, exit 0.

### Verdict

**L1 is APPLIED, and the new assert is live. PASS.**

### The diff

The diff against 94b7ee7c adds only:
- B4Certificates.lean, read by absolute path, with its md5 `1bca4c25` asserted. That matches bb's own extraction.
- lean_chain(i). It uses an anchored regex, `theorem chain_%d : B4.GapFrom (a/b : ℝ) (c/d : ℝ) :=`. A missing match fails
  loudly, through `m.groups()` on None.
- The assert `(c, l0) == lean_chain(i)` as exact fmpq inside the loop, and its print.

The output shows both "== the Lean statement" lines, and the values are unchanged:
- chain_58: d < 64,668,273;
- chain_59: d < 123,209,905.

### The mutation control

- **The test.** bb made a scratch directory copy whose regex reads chain_{i+1}, so the grid's chain_58 is compared with Lean's
  chain_59.
- **The result.** The assert FIRES:
  `AssertionError: (58, (2147/500000, 88711/5000), (4401/1000000, 93147/5000))`.
- **What that shows.** The check is not dead code, and it distinguishes adjacent chain theorems.

The lead's self-report is consistent with this: the first edit's dead assert after a `return` was caught and moved.

**Group G (the reduction side) is CLOSED from bb's side.** The cmp-G memo is still to come: the Lean statements verbatim,
and G2 (q = 8).

The pre-addendum review is kept as REVIEW_CMP1_RCS_pre_add4_08e76e66.md.

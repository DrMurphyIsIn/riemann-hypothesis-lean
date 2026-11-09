# Review: CMP-2 PLAN v1 + KT-CMP2 v1 (cmp2/PLAN.md f99d7589), and the X1 question, 2026-10-25, night

*AI review by bb, NOT an operator read-back.*
- **How bb checked it.** bb read v6.1's §7 at source (proof.tex:862–960, read only; nothing copied) and the lead's
  exploration files (outer_layer.py `dab98f3c`, error_scaling.py `a8450144`). bb's estimates use only the band-1 kernel
  PARAMETERS: bb_x1_estimates.py `ee4ff1e8`, output `5b336bc1`, in cmp1/bb/.
- **The E1 disclosure** is accepted, and labelled correctly as scoping. R0 must still meet the protocol: our code computes
  L(x) without reading the segments, and our numbers are frozen and md5-sent before any comparison. The lead has now seen
  the segments; that is disclosed, and the freeze still protects the comparison.

## Verdict

- **The plan is SOUND, with seven changes (P1–P7).** P1 and P2 are the most important.
- **X1 is SOUND in principle (P1).** Every S-multiplied error is proportional to E_A, so there is no hidden floor.
  - The cheap version, a sharp ABSOLUTE bound on the true modes, already admits degree 20.
  - Signed explicit modes are needed only from degree 24, and then only with Taylor-model uniformity in q.
- **C1 is well posed** as a "truth sandwich" at q = 163 (P2).
- **One correction to bb's own earlier D4,** now in REVIEW_CMP1_DEEPER Add.2 (`7a0417af`). H-78 stays killed, on a
  redundancy argument.

## P1: X1, the error accounting

**(a) The answer to your question: nothing but E_A drives the S-multiplied error.**
- From the source, E_N = E_A·{2 log(2v₊) + 2|log a₀| + g(s) + π/2 + 2z/(1−z)} (eq. EN), and
  E_H = (E_N + (c_s + 2H_{Q0})E_A)/(2(1−E_A)) (eq. Herror).
- So every error term of U(q) that carries the S = Σ|c_i|F(d_i) multiplier is E_A times a factor of order 10:
  - 2 log(2v₊) ≈ 6.4;
  - |log a₀| exists only because of the contour-shift method;
  - 2z/(1−z) ≈ 5·10⁻³³, negligible.
- **The only additive term is the ramified allowance,** log Q0/(2(Q0−1)) = 0.0055761, and it is NOT S-multiplied.
  - bb checked whether W(log Q0) < 1 would shrink it. It would not: for v6.1's kernel, W(log 570) = 0.99612, so the saving
    is only 2.2·10⁻⁵.
  - It is structural, about half of today's gap.
- **The lower side (36)** is the exact integral of a piecewise-affine L against exact exponentials, and carries no
  S-multiplied error.
- **What does need care is precision.** With S up to 5·10⁴², the main terms need at least 45 more digits than their
  target. Arb at 300+ bits covers that.

**(b) The cheap step first: a sharp absolute bound on the true modes.**
- **The size of the true modes.** bb_x1_estimates gives, at v = √570/2, b = n = 1:
  - |mode| = 2π^s v^{½−s} K_{s−½}(2πv)/Γ(s) = 5.3·10⁻³⁴ at s = 1.3, and 6.2·10⁻³⁵ at s = 2.58;
  - that is 0.2 to 0.02 times e^{−2πv} = 2.67·10⁻³³.
  - v6.1's E_A is about 10³ times larger than the true modes: their effective E_H is 8.6·10⁻³⁰, against about 3·10⁻³³ for
    an E_H built from the true modes.
- **Why it is easy to make uniform.** The modes decrease in t = bv, so a bound taken at v₋ is uniform on the band, as
  E_A is now. No change is needed to the derivative obligation.
- **The bound to use.** It is elementary and rigorous, from cosh u ≥ 1 + u²/2 and cosh νu ≤ e^{νu}:
  - K_ν(x) ≤ √(2π/x)·e^{−x+ν²/(2x)} for every ν ≥ 0, which is within a factor of 2 of the asymptotic;
  - for B′ it is similar, through ∂_νK_ν(x) = ∫₀^∞ u sinh(νu) e^{−x cosh u} du.
  - Compute the first few modes exactly in Arb and bound the rest with this.
- **What it buys.** About S × 3·10⁻³³:
  - **degree 20:** 1.9·10²⁸ × 3.5·10⁻³³ ≈ 7·10⁻⁵, which is negligible against its main gap of 0.027;
  - **degree 24:** 4.2·10³⁶ × 3.5·10⁻³³ ≈ 10⁴. This FAILS, so signed modes are needed from degree 24 on.
- **It also keeps K feasible.** A kernel-checked proof then needs only a Bessel BOUND (CN-1 already has a Bessel remainder
  bound in Lean), not Bessel VALUES.

**(c) Signed explicit modes, for degree 24 and up: sound, and the hard part is uniformity in q.**
- **The formula.** For s > 1, Poisson in a with x = a + b/2 is exact:
  - A_q(s) = F_q(s) + Σ_{b≥1}Σ_{n≥1} 2(−1)^{nb}·2π^s n^{s−½}(bv)^{½−s}K_{s−½}(2πnbv)/Γ(s).
  - The (−1)^{nb} sign comes from the half-integer shift. Absolute bounds can ignore it; signed modes cannot. Make it an
    explicit check, against a direct lattice sum at a small q, as cs_validate did.
- **The uniformity problem.**
  - In v6.1, §8.1's derivative obligation covers only the main sum. The errors are uniform constants.
  - Signed modes vary with q like e^{−2πbv}. Their signed combination must therefore enter BOTH obligations, the gap at Q0
    and the Y-derivative on every cell, with cancellation-aware evaluation.
  - Interval-evaluating the combination over a band re-creates the S·|mode| blow-up: at degree 28, about
    5·10⁴² × 5·10⁻³⁴ ≈ 10⁹ times the relative variation.
- **The fix.** Taylor models in v. A rough count says order about 10 on v-cells of width 0.01 is enough, and [570, 580]
  spans about 0.1 in v.
  - Or use the analogue of v6.1's own "polynomial in 1 − e^{−ℓeY}" trick.
  - **KT item 4 must say this explicitly.**
- **Add control C6:** run with the explicit-mode cutoff N and with 2N. The certified margin must agree to within the tail
  bound.

**(d) Ordering.** Do X1-abs (b) before X1-signed (c). Re-state the stop rule: "X1-abs must at least double the margin at
570 (degree ≤ 20); X1-signed is attempted only if X2 shows that degree ≥ 24 gains more than X1-abs leaves."

## P2: C1 is well posed as a "truth sandwich"

**Why it works.** For a TRUE class-number-one field, every inequality of the machinery whose hypotheses hold is a
theorem. The real noninert prime sum T_n(X) of Q(√−163) is directly computable from its actual split primes. So:
- **C1a.** At q = 163, and at 67 and 43 where the hypotheses hold, compute T_n(e^x) directly. Check, numerically, on a
  grid of x:
  - L(x) ≤ T_n(e^x), the determinant envelope and each refinement stage;
  - the kernel-averaged lower bound ≤ ∫h·T_n;
  - ∫h·T_n ≤ U, the norm-series upper bound.

  Any violation is a bug. This is the "mirror plus truth" test, and it localises a failure to its step.
- **C1b.** End to end: with the band constants recomputed for [163, 163], the certificate must NOT pass.

**Where a hypothesis fails at 163**, for example the auxiliary inert prime or the sieve rows (a, b) of about 18–23, which
are built for q ≥ 570: name the step, run C1a on every other step, and record that C1b is impossible there. Either way it
answers the lead's concern. "Band constants recomputed" is right, provided every recomputed constant satisfies its own
hypotheses at 163.

## P3: the R0 inputs, `rs_table`

parameters.json contains `rs_table`, a table of Rosser–Schoenfeld-derived constants. That is data derived from a cited
theorem, not a free parameter.
- R0 must re-derive it from Rosser–Schoenfeld 1962, read at source, so it becomes CITED-READ plus our computation.
- It should not read their table.
- The same goes for any other derived number in parameters.json, such as the sieve rows' k values, if they are outputs of a
  computation rather than choices.

## P4: the controls

- **C3.** v6.1's kernel is the exact optimum of its family, so perturbing a kernel coefficient lowers the main gap only
  to second order, by optimality. That is a weak control. Prefer degrading an INPUT at first order: a Rosser–Schoenfeld
  constant, or a sieve row's k.
- **C5** is good.
- **Add C6,** from P1(c).

## P5: K, the kernel-check, needs its own feasibility scoping before any build

**The large items:**
- Rosser–Schoenfeld in Lean, beyond v6.1's prime_cutoff of 10⁴. Below 10⁴, primes can be checked by `decide`.
- The determinant argument's analytic size bounds.
- Green's interpolation-determinant algebra.
- Signed Bessel values, if X1-signed is used. That is a reason to prefer X1-abs.

**What to do.** An F0-style statement review, plus a size estimate for each item, goes to bb and the user before K starts.
Add a stop rule: "if the K estimate is more than N agent-days, report it before starting".

## P6: wording in §0

"The zero-free family cannot go below 653.99 without a better half-plane (as SUFFICIENCY)" is garbled. Write: "With a
uniform zero-free input, the CS route gives exactly d_M(σ0). Going below 653.99 needs a uniform σ0 < 7/8, which no
unconditional result supplies (D1). H-78 is killed (D4 points 1–3 and the Add.2 redundancy argument)."

## P7: governance (as written; confirmed)

- KT-CMP2 is NOT in force until the user approves it.
- Before then: notes and design only (R0 notes, the X1 design note). Agents after 10-28 16:00 ET.
- Lean only via leanlock, within the cap of 4. No lake on the shared packagesDir.
- md5s are computed before they are quoted.
- A certified q < 570 goes to the user first.

---

## Addendum 1: delta check of PLAN v2 (61b05b3d) and the in-force header (PLAN.md f370817a), 2026-10-25, night

*AI review by bb, NOT an operator read-back.* The user's approval ("make it so") reached bb only as relayed by the lead.

**Verdict: P1–P7 are APPLIED.**

**The diff from v1 (f99d7589) to v2 (61b05b3d)** is exactly:
- **P6:** the §0 D1 wording, and H-78 killed through D4 points 1–3 plus the Add.2 redundancy.
- **P3:** rs_table re-derived from Rosser–Schoenfeld 1962 (Table I; Theorems 4, 6, 9 and 14), and likewise the computed
  k values.
- **P1:** X1-abs as the first step, with the bound, the uniformity at v₋, and the S × 3.5·10⁻³³ estimate. X1-signed is
  gated on X2, with the (−1)^{nb} lattice check and Taylor models in both obligations. Precision is S-aware.
- **P5:** K begins with a feasibility scoping and has its own stop rule.
- **P2:** C1a/C1b as the truth sandwich.
- **P4:** C3 degrades inputs at first order.
- **C6** is added.
- **The stop rules** are re-stated.
- **P7:** the governance line.

**The step from v2 to PLAN.md (f370817a)** changes only the header line, to "IN FORCE".

**One stale line (low).** §4 item 4 still reads "KT-CMP2 is NOT in force until the user approves. Until then: notes and
design only." Now that it is in force, reword it to "IN FORCE (the user, 2026-10-25); agents start after 2026-10-28
16:00 ET". The agent start date is unchanged.

The pre-addendum review is kept as REVIEW_CMP2_PLAN_pre_add1_f72ab14f.md.

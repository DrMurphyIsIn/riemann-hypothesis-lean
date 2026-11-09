# REVIEW_KC1_PLAN_F0: KC-1 plan (b20e8563) and F0 draft (KC1Statement_F0_draft.lean 79bc3a43; F0_NOTES 06b848a7)

*AI review by bb, NOT an operator read-back.* 2026-10-26.

**Status.** The user approved KT-KC1 v1 (relayed) before this review. By our rule it comes into force once this review passes, and
material amendments go back to the user. bb read the plan, the F0 Lean file and the notes, all to the end. bb ran
`kc1/bb_f0_truth.py` (fbf57f0a; output e468387) and read CN-1's sources and Mathlib's `Chebyshev` at the pin (d13f23b).

## Verdict

**The plan and the hypothesis block are SOUND**, with the lead's two corrections (547, 1.94) and the P2 `1 < x` vacuity fix. **Two blocking items:**
- the missing inputs (§3b: Büthe (1.7) and Mertens' constant E are used but are not hypotheses);
- a design change: the deny-list alone cannot make the theorem meaningful. A STRUCTURAL audit (A1-A4) is needed, and it is a
material amendment for the user. There are also two text fixes, and a different pilot band.

## 1. The lead's question: is the deny-list enough? NO. A structural audit is needed

**Why a name list fails.**
- `cutoff_548` is TRUE and finitely decidable on [548, 652] once d <= 652 is known. There are 26 fundamental discriminants there,
  and 3 survive the congruence conditions (571, 619, 643).
- A deny-list of NAMES (CN1.Finite.\*, HCN.Finite.\*, `classNumber_eq_one_iff`) cannot stop a FRESH finite proof written inside
  KC-1, for example a new lemma showing that a small prime splits for q = 571, or a decide over reduced forms. And "no class-number
  enumeration" is not mechanically checkable in general.
- The plan also REUSES ELEM assets. ELEM's residue sieve below 2^15 and its main theorem (q >= 2^15 ⇒ False) settle [548, 652]
  outright, and the deny-list as drafted does not name them.

**Proposal (the analogue of bb's CMP-2 safeguards S1-S3).** Make the band machinery's content live in two INTERNAL theorems that
cannot be closed by a finite search, and audit the factorisation:
- **A1 `KC1.bands` (field-free, real q):**
  `∀ q : ℝ, 548 ≤ q → q ≤ 652 → ∃ D ∈ frozenBandData, Admissible D q ∧ Contradiction D q`.
  - Its closure must contain NO `NumberField`, `classNumber`, `discr` or number-field constant. That is a mechanical check, and it
    makes encoding a class-number computation impossible.
  - It is a statement about real q, so it carries the measurement.
- **A2 `KC1.bridge` (unbounded in q):**
  `∀ K (the CN-1 setup), classNumber K = 1 → ∀ D, Admissible D |discr K| → ¬ Contradiction D |discr K|`.
  - It has NO upper bound on |discr K| among its hypotheses (check syntactically), so no finite enumeration can prove it.
  - **Deny-list on ITS closure:** CN1.Finite.\*, `CN1.classNumber_eq_one_iff*`, `disc_le_652*`, `CN1.Assembly.Positivity`, and OAI
    `Nonvanishing` and `SiegelZeros` (the determinant method needs no zero-free input). Also ELEM's main theorem and residue sieve,
    and HCN's finite and classification modules.
  - With an unbounded statement, a classification is the only possible cheat, so the deny-list now has teeth.
- **A3 the factor check:** the proof term of `cutoff_548` must be (checked mechanically) `KC1.assemble bands bridge disc_le_652`.
  Only the assembly may use CN-1's d <= 652 and 7/8, for q > 652.
- **A4 negative controls of the audit itself, which must be REJECTED:**
  - (i) a planted `bridge'` that uses `CN1.classNumber_eq_one_iff`;
  - (ii) a planted `cutoff_548'` proved by a finite check, bypassing `bands` (it must fail A3);
  - (iii) a planted `bands'` whose closure contains a `NumberField` constant (it must fail A1).
- `Admissible` and `Contradiction` are internal definitions shared by A1 and A2, so their consistency is enforced by type-checking.
  They need not be in the statement file. Fix them at L4/L5.

This amends KT-KC1 item 2: "the audit is mechanical and published" becomes A1-A4. **A material amendment: the user's read-back.**

## 2. CN-1's d <= 652: what it bounds, and its closure (the lead's open item)

- **Object.** `CN1.disc_le_652_of_epstein` (formalization/CN1/Assembly/Core.lean:59) concludes `disc m ≤ 652`, where
  `disc m = m` if m ≡ 3 (mod 4) and `4m` otherwise (Foundations/Basic.lean:47-49). So it bounds |D|, matching `|discr K|` through
  Foundations/Discr. **`|discr K| < 548` is the right conclusion.** It is Mathlib's integer discriminant, -|D| for these K.
- **Closure, by static evidence.** Its proof uses `LFunction_seven_eighths_nonneg_of_isQuadratic` (Assembly/Positivity, which
  imports OAI Nonvanishing), `Numerics.disc_le_652_of_CS` (Numerics/Glue.lean:74), `isDisc_disc` and `seven_le_disc`.
  - bb grepped: **none of Epstein/\*, Numerics/\*, ChowlaSelberg/\*, Foundations/\* or Assembly/Positivity imports CN1.Finite.**
  - **But its MODULE Assembly/Core.lean imports CN1.Finite.Bridge**, because it also holds the main theorem.
  - **Recommendation:** KC-1 restates the 652 bound in a KC-1 module that imports only the analytic modules (`Numerics.Glue`,
    `Epstein.Bridge` for `epstein_identity_Z`, `Assembly.Positivity`), so that even the import graph is Finite-free. Still run the
    closure walk. No re-proof from Positivity/Threshold is needed.

## 3. The P1-P5 hypothesis shape (the lead's question)

**Data fidelity: VERIFIED by program** (bb_f0_truth.py). Every Lean rational equals bb's OWN reader-2 transcription bumped by one
unit in the last digit:
- Table 13: **113/113** (D4[1e8,1e9) excluded);
- Table 14: **33/33**, plus the 19 log 10 row as 4917/250000000000.

**Truth of every instance at the exact Lean expressions, up to 1e9** (the lead's proposed check (c); NUMERICAL, exact θ):

| hypothesis | result |
|---|---|
| P2 | **47/47** in-range instances TRUE, including x in (1, 2). The tightest is D0(5e6, 1e7), sup/D = 0.9999992: it is TRUE ONLY because of the bump. |
| P1 | TRUE (max θ/x = 0.99998) |
| P3 | TRUE on [1427, 1e9] (max (x - θ)/sqrt x = 1.9372) |
| P4, row 20 | TRUE on (e^20, 1e9] (sup 7.55e-5 < 9.164e-5) |

Beyond 1e9 the hypotheses rest on the papers. That is the conditional, and it is honest. The truth test also blocks ex falso: a
false hypothesis refutable by a θ computation at or below 1e9 would let the theorem be proved vacuously. The D4 erratum shows
published values can be false. Computing θ in the kernel above 1e9 is infeasible.

**Shape checks.**
- **Mathlib θ at d13f23b (confirmed):** `theta x = ∑ p ∈ Ioc 0 ⌊x⌋₊ with p.Prime, log p`, with floor semantics, right-continuous,
  and 0 for x < 2, including negative x. bb's exact θ is this function.
- **Degenerate points:**
  - P1 holds on [0, 2) since θ = 0.
  - P2 with k = 0 has log^0 = 1. The `1 < x` fix is right: the [1, 1e5) row then holds on (1, 2) because D_k > log(x)^k
    (checked).
  - P3 uses sqrt only for x >= 1427.
  - P4 uses `Real.exp l0 < x`. The 13800.7464 row is 17250933/1250 (checked).
  - P2's precedence `-(D) * x / log x ^ k` is ((-D) x)/(log x)^k, as intended.
- **P5 strictness:** the Lean has `10^19 ≤ x`, while BKLNW Table 15 states x > X1. It is TRUE at x = 1e19 anyway, since by Büthe
  |θ - x| <= 1.95 sqrt x, about 6.2e9, far below 3.798e-5·1e19/(log 1e19)^2, about 1.98e11. Prefer `10^19 < x`, to match the
  source verbatim.
- **TEXT FIX (PLAN.md l.43):** the plan's P5 reads "|theta x - x| < M2/(log x)^2", which lacks the factor x. Taken literally that is
  FALSE, and a false hypothesis would make the theorem vacuous. The Lean is right ((3798/10^8) x/(log x)^2). Fix the plan text,
  since it is what the user approved.
- **Trimming:** keep the FULL tables. They are verified transcriptions and TRUE, and trimming later changes the statement, which
  means a re-F0 and a second read-back. Then KT item 4 ("load-bearing") should be **collective**: RS-1962-strength hypotheses in
  place of ExplicitPrimeBounds must make [548,550] fail. Record which instances the certificates actually use. Per-instance
  load-bearing is impossible by design for unused rows.

**Tampers (the lead's list).**
- `|discr K| < 163` is FALSE (Q(√-163) has h = 1). It is good as the soundness and statement-binding tamper.
- "P1 removed" leaves a TRUE statement (the classification). It is a PROOF-side control: KC-1's proof must not elaborate without
  P1. Removing P1 entirely breaks the sieve's θ(U) upper bound, so it should fail. Label it proof-side.
- Add the RS-strength replacement (collective load-bearing), and A4's three audit controls.

## 3b. MISSING INPUTS: two quantities the certificate uses are not in P1-P5 (blocking for F0)

- **(M1) Büthe (1.7), θ(x) < x on [1, 1e19].** The frozen S2c Mertens bound (modern_profile A_corr) drops -∫_x^{1e19} R/t^2 dt
  because R < 0 there, and that uses (1.7). P1 (Cor 2.1) only gives R <= 1.93379e-8 t.
  - **Either** add P6 = Büthe (1.7): it is published and TRUE to 1e9 (bb: min (p - θ(p))/sqrt p = 0.2604 > 0.05;
    bb_mertens_E_check 685f893f, output 38213ff5), and Cor 2.1 itself rests on it.
  - **Or** derive S2c from P1, which costs an extra 1.93379e-8 · log(1e19/x), at most about 6e-7. That is negligible, but the
    Lean numbers then differ from FREEZE v1, which KT item 5 must allow for.
  - bb prefers adding P6.
- **(M2) Mertens' constant E** (Kbase uses Aconst = -E with RS 1962 (2.11), E = -1.33258227573322087).
  - L5's "S2c Mertens bound by partial summation from P1-P5" bounds A(x) - log x - E. It does not give E's VALUE. And the gap's
    sensitivity to E is about 1:1.
  - E is consistent with exact A(x) to 1e9 (bb: A(x) - log x - E = +3.4e-2 at 1e3 ... +3.3e-5 at 1e9, positive and decreasing,
    as the S2c lower bound requires).
  - **Options:**
    - **(a) P7**, an enclosure of E (defined in the statement, for example as `-γ - ∑' p, log p/(p(p-1))`, or as a limit), cited
      to RS 1962 (2.11). That is computational, the same class as everything else.
    - **(b) Prove it in Lean** from E = -γ - Σ_p log p/(p(p-1)): exact primes to about 1e5 (9592 log enclosures), a tail bounded
      through P2/P1 (about ε(P)/P, roughly 2e-8 at P = 1e5), and an enclosure of Euler's γ to about 1e-9. Mathlib's bounds on
      `Real.eulerMascheroniConstant` are likely too weak, so price that in the pilot.
  - Either way, **F0 must say which.** With (a), E's defining expression is a new statement-level definition to review.

## 4. The pilot (the lead's question)

- **Use the BINDING band [548,550]**, with a certified margin of 1.33e-3 against X1-abs 1.56e-3. K2 as written prices [560,565],
  whose margin is 0.047 and which is the easiest band. A pilot on the easiest band under-prices the precision needed.
- **Precision budget FIRST (Python Arb, pre-gate, minutes):**
  - bisect `ctx.prec` down until the frozen [548,550] certificate fails, which gives the minimal working precision;
  - record S = Σ|c_j|F_j for that kernel.
  - That sets the rational-enclosure width every transcendental input needs in Lean. bb's estimate is about 165-200 bits (S about
    1e45, margin 1e-3).
- **Pilot units, each timed and memory-measured in the kernel (through leanlock):**
  - U1: the final inequality at Q0 (lower - upper_main - X1 - ram > 0) with the actual degree-20 P (41 exponents), the
    cancellation-heavy part;
  - U2: the WORST §8.1 Taylor cell of [548,550], probably the costliest (Cauchy remainders on a complex disk);
  - U3: one sieve row (a = 18, under P2/P4);
  - U4: one envelope stage.

  Extrapolate per band: U1 + 8·U2 + 35·U3 + 8·U4. **Apply K2 to the extrapolated per-band total**, not to one unit.
- **Also price the positive-kernel quadrature form** of the lower integral: h >= 0 evaluated directly, so there is no 1e45
  cancellation. It needs modest precision and more cells. CMP-2's outer test showed it agrees with the Laplace expansion to 2e-15,
  so either form can be the certificate.
- **The transcendental inventory:** list every constant the certificate code evaluates (ζ(1+d_j), ζ(2s_j) and its derivative, Γ
  ratios, digamma, log κ, 2^{-a d_j}, π^s, the K-Bessel exponentials) and map each to an existing CN-1/HCN enclosure or a new L5/L6
  lemma.

## 5. Other points

- **KT item 6:** "replays one band certificate". L7 RE-CERTIFIES the four released bands under the modern profile (new data), so
  bb's numerical S5 should cover ALL nine bands as re-frozen, plus the Lean replay of one band.
- **KT item 5** (numerical fidelity to FREEZE v1): for the re-certified released bands, the reference is their new modern-profile
  freeze, which bb must S5 first.
- **§6, release v1.4.0** (q < 548, labelled NOT kernel-checked) before KC-1: this is the user's call. bb sees no conflict.

## Summary of the changes needed before KT-KC1 v1 comes into force

1. **Structural audit A1-A4 (blocking):** this replaces the name-only deny-list in KT item 2. Material, so the user's read-back.
2. **The CN-1 652 bound** comes from a KC-1 module with a Finite-free import graph.
3. **PLAN.md l.43 P5 text:** add the factor x. P5 should use `10^19 < x`.
4. **KT item 4** becomes collective (the RS-strength replacement). Keep the full tables.
5. **K2 pilot:** use [548,550], do the precision budget first, apply the extrapolated per-band total, and price the quadrature form.
6. **KT item 6:** bb's S5 covers all nine re-frozen bands.
7. **Missing inputs (blocking for F0):** (M1) Büthe (1.7): add P6, or derive S2c from P1. (M2) Mertens' constant E: add P7, or
   prove it in Lean. F0 must decide both.

---

## Addendum 1: PLAN v1.1 (4c1c501a) and F0 draft v1 (e5d59480), 2026-10-26

*AI review by bb, NOT an operator read-back.*

- **Applied correctly:**
  - A1-A4, in the KT and the F0 header;
  - disc_le_652 restated in a module with a Finite-free import graph;
  - P5: the plan text has the factor x, and the Lean uses `10^19 < x`;
  - P6 = Büthe (1.7), `θ x < x` on [1, 1e19]: TRUE (x in [1,2) gives θ = 0; bb's min (p - θ(p))/sqrt p = 0.2604 > 0 up to 1e9);
  - full tables;
  - KT items 0, 4 and 6;
  - the K2 pilot.

### NEW BLOCKING: P7's enclosure of E is FALSE, and the same ball is in our released code

- **The true value (bb, COMPUTED independently).** Using E = -γ - Σ_p log p/(p(p-1)) = -γ + Σ_{k>=2} P'(k), with the prime zeta
  P(s) = Σ μ(n)/n log ζ(ns), at 50 digits (bb_mertens_E_digits.py 950ef788; output 074ef6dd):

      E = -1.3325822757332208817658287760710...

  - The machinery is validated: P(2) matches the known 0.45224742004106549850654336483224793417 to 40 digits, and the explicit
    head over p <= 2e6 matches the series up to the expected tail of about 5e-7 (bb_mertens_E_crosscheck.py 36aafbcd; output
    17a59375).
- **P7 as drafted** is E ∈ [-1.33258227573322088, -1.33258227573322086]. **The true E lies OUTSIDE this interval, by 1.77e-18.** A
  false hypothesis makes the theorem vacuous: in principle it is refutable by computing E in Lean, for example by this same
  prime-zeta route.
- **Source.** RS 1962 gives TWO values:
  - (2.11), p. 65: E = -1.33258 22757 33221. That is 15 decimals and correctly rounded: the true value rounds to -1.332582275733221.
  - p. 76: "we got the approximation E = -1.33258 22757 33220 87". The paragraph above it warns that errors "could be a bit
    greater" than 1e-17.

  Our code and P7 used the p. 76 APPROXIMATION with a +/-1e-17 ball, which the source does not support. **This is NOT an RS
  erratum**, so there is no third-party discrepancy to route to the user. It is our own over-reading.
- **P7 fix:** use RS (2.11)'s 15-decimal value with a one-unit margin, **E ∈ [-1.332582275733222, -1.332582275733220]**. It is TRUE
  (it contains bb's value), cite RS 1962 (2.11), p. 65, and the cost is about 1e-15 of margin.
- **Released code (v1.3.0) and CMP-3 code_frozen:** `primes.py:14`, `E_RS = arb('-1.33258227573322087') + arb(0, 1e-17)`, EXCLUDES
  the true E by 1.77e-18.
  - So the Arb certificates' E input was not a valid enclosure.
  - E enters every row's Kbase additively. With a normalised kernel, a shift δ of all the D's moves every gap by O(δ), about 1e-17
    (bb's estimate), against certified gaps >= 1.33e-3 and ball radii about 1e-14.
  - **The certified conclusions (q < 565, released; q < 548, candidate) are unaffected in substance.** Strictly, though, the
    certificates rest on an invalid input ball.
  - **Fix in the v1.4.0 code:** widen E_RS to RS (2.11)'s value +/- 1e-15 (with the source cite corrected to p. 65), then RE-RUN
    the nine band certificates. Expect identical results to the printed digits. bb will re-verify.
  - **Whether the published v1.3.0 gets a correction note is the user's call** (governance). The claims stand.

### Verdict on v1.1

PASS for everything except P7. With P7's enclosure replaced, as above, the F0 is ready for the user's read-back. The E_RS fix to
the released code goes into the v1.4.0 package review.

The pre-addendum review is kept as REVIEW_KC1_PLAN_F0_pre_add1_c9d23e3f.md.

---

## Addendum 2: the final F0 check before the user's read-back (F0 v2 1f68075c; PLAN v1.2 367d5c06), 2026-10-27

*AI review by bb, NOT an operator read-back.* bb read F0 v2 to the end. The diff against v1 (e5d59480) is the header note plus the
removal of P7, and nothing else.

**(a) Truth of every hypothesis at the exact Lean expressions** (bb_f0v2_truth.py 15e47dcb, run on the v2 file, md5 asserted;
NUMERICAL, with exact θ to 1e9):
- The tables are still equal to bb's own reader-2 transcription, bumped: **113/113** and **33/33**, plus the 19 log 10 row.
- P2: 47/47 in-range instances TRUE, including x in (1,2).
- P1: TRUE.
- P3: TRUE on [1427, 1e9], with max ratio 1.9372.
- P4, row 20: TRUE.
- **P6: TRUE.** θ = 0 < x on [1,2); for primes p up to 1e9 the minimum of p - θ(p) is 1.208 (at p = 3), and min (p - θ(p))/sqrt p
  is 0.2604. The binding points are p itself, because x - θ(x) rises between primes.
- P4' and P5 (x > 1e19) rest on BKLNW alone. That is the conditional, and it is honest. At their range's edge they are consistent
  with Büthe.
- **The degenerate-point walk:**
  - P1 holds at x = 0 and on [0,2), since θ = 0.
  - P2 requires 1 < x, so there is no log 1 = 0 case. On (1,2), θ = 0 and the bound needs D_k > (log x)^k, which holds.
  - P3 uses sqrt only for x >= 1427. At x = 1427, (x - θ)/sqrt x = 1.771.
  - P4 uses `Real.exp (r.1)` with r.1 a rational, and its last row covers out to infinity.
  - P5 has log x > 0 there.
  - P6 is closed at x = 1 (θ(1) = 0 < 1).
  - **No instance is vacuous or false.**

**(b) Theorem shape and vocabulary.** The binders are IDENTICAL to `CN1.classNumber_eq_one_iff` (CN1Challenges/ClassNumberOne.lean,
c162eee6): K, `[Field K]`, `[NumberField K]`, `hK : Module.finrank ℚ K = 2`, `m : ℕ`, `hm : Squarefree m` and
`hsq : ∃ α : K, α ^ 2 = -(m : K)`.
- KC-1 adds `H : ExplicitPrimeBounds` and `h1 : classNumber K = 1`, and concludes `|discr K| < 548`.
- It uses `NumberField.discr`, which is listed in the trust base. That is |D|, matching the paper. It is NOT the radicand m: CN-1's
  conventions note that |disc| is m or 4m.
- The conclusion type-checks as an integer inequality.
- It is satisfiable: Q(√-163) gives |discr| = 163 < 548.

**(c) The header promises no more than A1-A4 deliver.** Two docstring notes, neither of which changes the logic:
- "BKLNW = …, Math. Comp. 90 (2021), arXiv:2002.11068v2": the paper and README cite BKLNW as arXiv v2 with "journal version not
  checked". The statement file should not assert an unchecked venue. Make it "arXiv:2002.11068v2 (journal version not checked)".
- A2's "so a finite search cannot prove it" is accurate only TOGETHER WITH the deny-list, since a classification could prove it.
  Make it "so a finite search alone cannot prove it". The deny-list sentence follows directly.

**(d) The pilot needs no statement change. The hypothesis set is COMPLETE for the modern profile.**

| slot | supplied by |
|---|---|
| c_up and C0 (B_H) | P1 |
| d_low(m) for every x >= e^m | P2 [1, 7e11), P3 [1427, 1e19], P4 (e^{l0}, ∞) out to infinity, and P4' (> 1e19) |
| the Mertens slot | P6 on [1, 1e19], P5 beyond, and E PROVED in L9 (the banned ball excluded) |
| exact primes up to 1e4 (B_H, small_prime_consts) and the CS numerics | PROVED, not hypotheses |

- L7's re-certification of [565, 652] must use only P1-P6, with no Rosser–Schoenfeld Table I. That is consistent with the statement,
  which has no RS hypotheses.
- For K2: the precision budget on [548,550] and the U1-U4 units need nothing more from the statement.

**Verdict: F0 v2 PASSES. It is ready for the user's read-back**, ideally with the two docstring notes applied first (no logical
change). KT-KC1's other items are unchanged.

The pre-addendum review is kept as REVIEW_KC1_PLAN_F0_pre_add2_4380f072.md.

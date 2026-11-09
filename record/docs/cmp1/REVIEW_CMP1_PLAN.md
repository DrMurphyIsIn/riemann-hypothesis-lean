# Review: CMP-1 plan (cmp1/PLAN.md 14d459f5), tenth-discriminant bounds approach by approach, 2026-10-25

*AI review by bb, NOT an operator read-back.* bb checked the plan read-only, against the thread snapshot and the
pinned Kimura copy:
- cn1/refs/tao_post_2026-10-25.html is `cc631586`, verified;
- cmp1/refs/kimura_2610.21511v2.pdf is `d2dadf89`, verified.

## Verdict

- **The plan is SOUND.** Its framing is right: every bound is on a HYPOTHETICAL tenth discriminant, and measures a
  method's strength; this is a collaborative contribution, and prior values are credited at source. The columns, the
  calibration-first order and KT items 0–7 are the right ones.
- **On the three questions:**
  - (a) the shared-reduction rule is fair, if one column is added (F1);
  - (b) the calibration controls are good, and need two more (F2);
  - (c) three classical lines are missing from row I, and one distinction should be made explicit (F3).

## (a) Is the shared reduction fair to each method?

**Mostly yes.** Letting each row use the reduction that suits its ingredient, and reporting both where both apply,
compares methods rather than our choices:
- R-CS suits the zero-free and zero-repulsion results: A, B, C, F, G.
- R-inert suits the inert-mass inequalities: E.
- H has its own reduction built in.

**F1 (add a reduction-free column).** The D0 still mixes the ingredient's strength with the reduction's. Add an
"ingredient, normal form" column, so that rows can be compared before any reduction:
- **for the zero-repulsion results** (C, F, G): the pair (c, q0) in "(1 − β) log q ≥ c for q ≥ q0", with any
  conditions;
- **for half-planes** (A, B): σ0;
- **for E:** the explicit Green-type inequality, with its constants.

Also:
- optimise R-CS once per normal form, with its parameters fixed by (c, q0) or σ0 and not tuned per row, so that two rows
  with the same normal form get the same D0;
- the "as extracted" and "optimised" D0 columns already guard against uneven optimisation effort between rows. The
  memo should say how much search each row received.

## (b) The calibration controls

**What is right:**
- A and H must reproduce first: d* = 653.98763 (Arb) and q0 = 2¹⁵.
- The real-field control at d = 163.
- "Any D0 < 163 is an ERROR", which also catches a broken reduction or a sign error.

**F2 (add two controls):**
- **R-inert, against the nine.** Silberman's reduction is h(−d) = 1 ⇒ χ(p) = −1 for every p < (d + 1)/4, a
  Rabinowitsch-type criterion.
  - Run it on ALL nine class-number-one d (3, 4, 7, 8, 11, 19, 43, 67, 163). bb worked this out by hand:
    - it holds for 11, 19, 43, 67 and 163;
    - it holds vacuously for 3, 4 and 7, which have no prime p < (d + 1)/4;
    - but it FAILS at d = 8, since p = 2 < 9/4 and χ_{−8}(2) = 0, because 2 is ramified.
  - So the module must state its domain: d odd, or p ∤ d. That is harmless for a tenth discriminant, since one with
    d > 8 must be a prime ≡ 3 (mod 8). This is exactly the kind of domain slip the control exists to catch.
  - Run it also on a sample of h > 1 fields, where it must fail somewhere.
  - That tests the module's implementation, not only its statement.
- **Monotonicity, a degradation test.** For each row, weaken the ingredient (c → c/2, q0 → 10·q0, or σ0 → σ0 + 0.01)
  and require D0 to increase. A pipeline whose D0 does not respond to its input is broken.

**Plus one per-row control.** Where the source or the thread states its own bound, that value is the row's
calibration target:
- Tao's B value;
- the posted "Banks-only d < 10¹⁰";
- Kimura's own Theorem 10 / Table 1 thresholds, for row G at N = 1.

A disagreement is investigated, never averaged away.

## (c) Is any approach missing?

**F3 (complete row I, and separate the two kinds of bound).**
- **Baker (1966), and Baker–Stark (1971): linear forms in logarithms, with Gelfond–Linnik's reduction (1949).** This
  is the first EFFECTIVE solution, and its explicit D0 (huge) is the classical "effective upper bound" baseline.
- **Tatuzawa (1951), and Weinberger (1973).** An effective Siegel bound with at most ONE exception. That is a
  different strength class ("all but one"), and worth a row or a note. The thread cites Weinberger 1973 on the idoneal
  numbers.
- **Stark (1966), and Montgomery–Weinberger (1974) / Watkins: low-lying zeros.**
  - The thread snapshot states: "Stark (1966) computed low-lying zeros … and was able to prove q > exp(2.2·10⁷)".
  - That is a LOWER bound on a tenth discriminant. It is the other side of the problem: it belongs in the
    "finite range" column, as a way to cover [163, D0], not as a D0.
  - The plan should say explicitly that D0 is always an UPPER bound, and that the low-lying-zero line is a
    finite-range tool. That keeps the comparison unambiguous.
- **Heegner and Stark (1967), modular.** These give a complete determination, with no D0 in this sense. List them in I
  as "not a bound-producing method", for completeness.

## Smaller points

- **Item 0, units.** State d versus |D|, the fundamental-discriminant convention (−d with d ≡ 3 (4), or 4m), and
  whether a row's D0 covers every residue class, as some methods treat d ≡ 3 (4) and 4m separately.
- **Row F.** "NOT EFFECTIVE AS WRITTEN" needs the exact line where the constant is lost, and should also say whether
  the paper's text, as opposed to its Lean statement, is effective. Your note says this. The memo should quote both.
- **Row G** derives from the OpenAI Siegel-zero argument, so it should record the provenance. Its D0 is then
  comparable with C and F as one family.
- **Item 7.** "No GRH or 7/8 outside A and B" is right. Row I may cite GRH-conditional baselines, but only as CITED and
  labelled as conditional.

## Governance

The governance is as planned:
- agents start after Wed 10-28 16:00 ET;
- bb reviews every row memo, and re-derives every final D0 with independent code;
- nothing leaves the team without the user's word, and the user writes any comment.

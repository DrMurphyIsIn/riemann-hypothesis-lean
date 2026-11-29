# Review: CMP-2 X1-abs design note (cmp2/x1/X1_DESIGN.md 62a900d3, x1_modes.py c9ed9b6f), 2026-10-25, night

*AI review by bb, NOT an operator read-back.* bb read both files to EOF and checked them with its own code. The files,
in [auditor's tree]/review_cn1/cmp2/ with copies in cmp2/bb/:

| file | md5 |
|---|---|
| bb_x1_design_check.py | `8ec26cd7` |
| bb_x1_design_check.out | `f75c7b65` |

PLAN.md `97c68f69`: the diff against f370817a is the §4 item 4 line only, as asked.

## Verdict

- **PASS.** The mode formula, including the factor 4 and the sign (−1)^{nb}, is confirmed to 20 digits.
- **Both Bessel bounds can be made essentially exact (X1a).** The derivative bound in the note is 5 to 25 times loose.
- **Two low notes (X1b, X1c).**

## The mode formula: CONFIRMED to 5·10⁻²⁰

The note says the sign-test residuals are "consistent with the truncation". bb measured them.
- **The correction.** bb added the zero modes of the missing rows b > 60 back to the direct sum:
  T_B = C(s)v^{1−2s}(ζ(2s−1) − Σ_{b≤60} b^{1−2s}). Their nonzero modes are about e^{−2π·60v}, which is negligible.
- **The result.** At s = 3, direct + T_B − F equals the signed modes to:
  - 3.1·10⁻²⁰ (q = 7);
  - 4.6·10⁻²⁰ (q = 11);
  - 5.9·10⁻²⁰ (q = 19).
- **So** the residuals in the note's table (5.4·10⁻⁹, 1.8·10⁻⁹ and 4.5·10⁻¹⁰) are exactly the b-truncation, and
  M_q = Σ_{b,n≥1} 4(−1)^{nb}π^s n^{s−½}(bv)^{½−s}K_{s−½}(2πnbv)/Γ(s) is right as written.

## X1a: keep cosh and sinh even, and both bounds become nearly exact

**The note's step loses a factor.** Writing cosh(νu) ≤ e^{νu} first and then integrating over [0, ∞) is lossy, and so is
the analogous step for sinh. Use evenness instead. The same two inequalities as before still apply: cosh u ≥ 1 + u²/2,
and a nonnegative integrand.

**The two bounds:**
- **For K:** ∫₀^∞ e^{−xu²/2} cosh(νu) du = ½∫_ℝ e^{−xu²/2+νu} du = √(π/(2x)) e^{ν²/(2x)}, exactly. Hence
  **K_ν(x) ≤ √(π/(2x)) e^{−x+ν²/(2x)}**, for real ν and x > 0.
- **For the derivative:** u sinh(νu) is even and ≥ 0 for ν ≥ 0, so ∫₀^∞ u sinh(νu) e^{−xu²/2} du = (ν/x)√(π/(2x)) e^{ν²/(2x)}.
  Hence **∂_νK_ν(x) ≤ (ν/x)√(π/(2x)) e^{−x+ν²/(2x)}**, for ν ≥ 0.

**At x = 2πv, q = 570** (bb_x1_design_check.out):

| ν | bb K bound / K | note's K bound / K | bb ∂K bound / ∂K | note's ∂K bound / ∂K |
|---|---|---|---|---|
| 0.3 | 1.0017 | 1.0293 | 1.0083 | 25.2 |
| 0.8 | 1.0017 | 1.0754 | 1.0083 | 10.7 |
| 1.5 | 1.0018 | 1.1395 | 1.0085 | 6.66 |
| 2.7 | 1.0020 | 1.2472 | 1.0088 | 4.60 |

bb reproduced the note's K-bound ratios (1.029–1.247) exactly. The note's derivative bound is valid but carries a
spurious 1/x term, from not using evenness. That term dominates for small ν.

**Recommendation.** Adopt both of bb's forms in X1-abs. Each is a one-line proof, and both are monotone decreasing in x,
which is needed for uniformity at v₋: d/dx[−x + ν²/(2x) − ½ log x] < 0. Neither changes the conclusion: degree 20 is
admissible and degree 24 is not. They tighten the B′ part by about 10.

## Low notes

- **X1b: uniformity of the s-derivative's log factor.** In d/ds of each mode, the factor log π + log n − log(bv) − ψ(s)
  is monotone in v, but its ABSOLUTE value can grow with v. Bound it by its maximum over BOTH endpoints v₋ and v₊, not at
  v₋, and multiply by the mode bound at v₋. The note's "uniformly in v on the band" is right in intent; make the endpoint
  rule explicit.
- **X1c: reproducibility.**
  - The ratios the note cites (1.029–1.247, at ν = 0.3, …) are not computed by x1_modes.py. Its check 2 tests bb's
    earlier, looser √(2π/x) bound, at ν = 0.5, ….
  - Put the cited numbers into the pinned script, updated to X1a if adopted, or cite bb's output.
  - The script's docstring still describes the √(2π/x) bound.

## Rosser–Schoenfeld 1962

Not working around Project Euclid's bot protection is right. The user fetching the PDF into cmp2/refs/ is the right
route.

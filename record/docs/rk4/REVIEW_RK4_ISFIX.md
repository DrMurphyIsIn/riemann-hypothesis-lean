# REVIEW_RK4_ISFIX: bb's check of the I_s fix (m0_lib.py 0e6b808f) and test_m0_lib_quadrature.py (0ac934e4)

2026-11-07. **AI review by bb, NOT an operator read-back.** conjecture1_proved = False.

**Objects.**
- m0_lib.py **0e6b808f**. The pre-edit copy m0_lib_4eda1eaa.py is verified. The diff is confined to I_s: cosh in place of sinh,
  plus the docstring ✓.
- test_m0_lib_quadrature.py **0ac934e4**, read in full.

## Verdict: the fix is right and the test PASSES. Close two gaps before V1 is re-run

**bb's own run.** bb copied the library and the test into its scratch directory, ran them with venv314 and no bytecode, and wrote nothing
in the team tree.
- **Fixed library: FAILS 0, rc 0.** I_s has rel ≤ 3.1e−14 at all 7 points (including L = 0.61 and s < 0); pole0 has rel ≤ 6.3e−14;
  the M_a grid, norm2 and C_φ all pass.
- **Pre-edit library: FAILS 18.** The lead reported 11. The difference is the 7 oddness checks, which fail silently, since the old
  form is EVEN in s, so I_{−s} = +I_s. Print them.
- **The test is discriminating.** Every closed form is compared with a midpoint quadrature of its DEFINING integral, not with
  another closed form, and the oddness check separates the odd and even windows exactly.

### Gaps

- **G-1 (blocking for the V1 re-run). A second copy of the wrong form sits in v1_float.py:10:**
  I(s, L, d) = −(2/s)(np.sinh(sL) − np.sinh(s(L − d))).
  - It feeds K's cert pole term (P[0]·(−2I(0.5)² + …)). v1_opt.py, v1_opt2.py, v1_screen.py, v1_fullcheck.py, v1_explore*.py import it.
  - The target and companion terms there use the CORRECT cos form (phihat). So V1's float search had an over-negative pole (cert
    too low) against a correct detection. That biases it towards finding "barriers".
  - Fix it, and either import I_s from m0_lib or add v1_float to the quadrature test.
- **G-2 (add to the test). Complex arguments are untested, and V1 and V3 use them.**
  - bb checked them by quadrature. V3's rev-2 spoil() form −(2/z)(cosh zL − cosh z(L − δ)) at z = η + iu has rel ≤ 8e−14 at
    (L, η, u) = (1, 0.4, 0.7), (3, 0.49, 0.3), (9.59, 0.486, 0.1695) ✓.
  - V1's and M-C's φ̂(w) = 2[cos wL − cos w(L − δ)]/(iw) at w = u − iη equals −I(η + iu) exactly. That is a sign convention, harmless
    because it enters squared.
  - **Nit:** V3's docstring "φ̂(u − iη′) = I(η′ + iu)" should read "= −I(η′ + iu)".
- **G-3 (the RULES coverage). The other closed forms in certificates also need tests.** bb checked them by quadrature, all passing:
  - m0_lib's H0-verbatim C0 and Cfun (even and odd windows): rel ≤ 5e−11 at η ∈ {0.3, 0.45, 0.5, 0.55}, L ∈ {1, 2, 3, 6}, three
    lags each;
  - the cosh-witness pole integral in m0_run.py:190 and m0_shift.py:14: rel ≤ 4e−11.
  - Add them to the test so the RULE holds by test, not by bb's one-off check.
  - N's sinh-window forms (n_c3.py:44, :47, :73; n_ctrl.py:70) are right by bb's derivation:
    C(u) = 4[sinh(η(2L − u))/(2η) − (2L − u)cosh(ηu)/2] and ‖φ‖² = 4(sinh 2x/(2η) − L). N should add its own quadrature test.

**After G-1 (and ideally G-2 and G-3):** the M-N re-run, M rev 3, V1 from scratch, then V3 rev 2, as planned.

AI review by bb, NOT an operator read-back. Nothing leaves the team without the user's word.

## Delta (2026-11-07): G-1 to G-3 applied. PASS, with one nit

- **G-1 ✓.** V1/v1_float.py e2ba4725 (pre-edit copy v1_float_d77f5025.py verified): the diff is the one line, sinh → cosh, with a
  comment.
- **Test ff08ec06** (pre-edit copy _0ac934e4 verified).
  - The diff adds the printed oddness checks, v1_float.I at real and complex z with the convention check φ̂(u − iη) = −I(η + iu)
    (G-2), and H0 C0/Cfun (even and odd) plus the cosh-witness pole by trapezoid (G-3).
  - **bb's rerun on copies** (m0_lib 0e6b808f, V1/v1_float e2ba4725, the test, venv314, no bytecode): **58 OK, FAILS 0, rc 0.**
    The output is identical to the team's test_m0_lib_quadrature.out 540a13c3.
- **Nit.** The pole-W check re-types the cosh-witness closed form inside the test. It does not call the code at m0_run.py:190–191 or
  m0_shift.py:14, so it tests the formula, not the shipped line. Factor that expression into an m0_lib function used by both
  scripts, and test the function, so a future edit to either script is caught.
- **Cleared:** the M-N re-run (race.json), M rev 3, V1 from scratch, and V3 rev 2.

AI review by bb, NOT an operator read-back.

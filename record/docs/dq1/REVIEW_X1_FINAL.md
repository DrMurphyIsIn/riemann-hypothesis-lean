# REVIEW_X1_FINAL: bb's final delta check of X1 after REVIEW_X1_S1517 (R-a, N-r, N-l, N-f, the §17 correction; new §18)

2026-10-31. **AI review by bb, NOT an operator read-back.** No Lean or lake was run. bb ran both upper bounds again from copies of
X1's patched code in the scratch directory (x1up/), one core each, 666 and 768 CPU-s. No X1 file was written.

**Object.**
- X1/memo.md **b90ee6a74977665d78b2c9f1b3181cea**, diffed against out/memo_pre_S1517fix_86d6801d.md (86d6801d); 107 changed lines.
- Code: scripts/x1_geom.py a4cf94a3 (diff against x1_geom_pre_Ra.py cdec1e14) and scripts/x1_upper.py b94c9da0 (diff against
  x1_upper_pre_Ra.py 51c9da9b).
- Records:
  - upper_bound_Ra.json for R1 (d087d68d) and R2 (0fcaaffa);
  - x1_geom_validate_boundary.out 327f8b31;
  - F2_verify_R2inputs.json c40c7bc5.

## Verdict: PASS (one leftover nit)

| item | verdict |
|---|---|
| R-a (x1_geom) | **PASS.** supg2 = (Σ\|d_j\|)²/L is a valid bound on sup\|g\|², since \|P_j\| ≤ 1 and g = Σd_jP_j(u/L)/√L. It enters bnd as 2(1.5\|h0\| + supg2 + ‖g‖‖g′‖)/1.9 ✓. The boundary validation (g = 1 and 1 + u/L, L = 1 and 1.15) checks Q for g that does not vanish at ±L against an independent whole-interval quadrature: 4 of 4 contained ✓ |
| x1_upper round-up | **PASS.** Two nextafter steps up, plus an assert that arb(string) > upper ✓ |
| **Recomputed uppers, re-run by bb** | **PASS, reproduced.** R1 (17/16): the upper endpoint is **7.5210271196682840617e−35**, and X1's string 7.521027119668286e−35 ≥ it ✓. R2 (1.15): **4.8117683849399936045e−43**, and X1's string 4.811768384939995e−43 ≥ it ✓ |
| N-r, N-l, N-f, §17 correction | **Applied**, apart from one leftover (below) |
| H witnesses not re-run | **CONFIRMED safe.** By Cauchy–Schwarz, (Σ\|d_j\|)² ≤ ‖g‖²·Σ_{j<N}(2j+1)/2 = ‖g‖²N²/2. The added radius is ≤ 2(N²/2)δ/(1.9L) = 1.9e−12 at N = 64, L = 1.14, δ = 1e−15. Even at N = 980 it is ≤ 4.4e−10. Both are negligible against −0.17 and −0.31 |

## Which upper figure stands (the lead's question)

**X1's figure stands: λ*(17/16) ≤ 7.521027119668286e−35.** Quote it as ≤ 7.5211e−35, which is safe under either figure.

- My REVIEW_X1_S1517 value 7.521031e−35 was a **worst-case bound**. I added the Cauchy–Schwarz maximum, sup|g|² ≤ 3825‖g‖²
  (Σ_{j even < 128}(2j+1)/(2L)), to the old upper. That is a valid but loose upper bound, not the recomputed value.
- X1's code uses the actual (Σ|d_j|)²/L of the test vector. bb's re-run measures:
  - **Σ|d_j| = 3.8066 and supg2/‖g‖² = 13.64** at 17/16 (‖g‖² = 1);
  - 4.0920 and 14.56 at 1.15.
- The [0, δ] radius grows by **1.43556e−44** at 17/16 and **1.53265e−51** at 1.15.
- At 17/16 that is exactly the change in the upper from the pre-R-a 7.521027118232708e−35 to the new 7.521027119668284e−35 ✓.
- At 1.15 the old→new change, 2.0e−51, is not explained by the bnd term alone, which is 1.53e−51. The old upper_bound.json (9d1f8f9d)
  was presumably produced under slightly different settings.
  - This does not matter, since the certified value is the new one and bb reproduces it.
  - If the settings did differ, record them in the superseded file's note.

## Leftover nit

- :1326 still reads "R1 shows that at Liu's own window the method gives **3.756e−35**". That is a lower bound rounded up; the certified
  value is 3.75583e−35. Write 3.7558e−35. Every other occurrence was fixed (grep for 4.2170, 4.217e, 7.0795, 1.0593, 7.08e, 7.521e and
  4.812e finds none).

## What this leaves, for the user's release decision

The X1 statements of record are internally consistent and reproduced by bb:
- **Full class, all complex g ∈ C_c^∞(−L, L)**:
  - Q ≥ 1.4125e−43‖g‖² at L = 1.15, with λ* ≤ 4.8118e−43;
  - Q ≥ 3.7558e−35‖g‖² at 17/16, with λ* ≤ 7.5211e−35;
  - Q ≥ 4.2169e−30‖g‖² at 1.0;
- H is certified negative at 1.15 (−0.31110) on a degree < 64 witness.

Trust chain:
- the kernel-checked RH to 11 000 (h11000, PR #748);
- FLINT zero positions;
- Trudgian's N(T) (CITED-READ);
- Arb (python-flint) for everything else;
- same-session AI work, reviewed by one AI reviewer (bb). That is not an operator read-back and not a kernel proof.

It is banking: it consumes verified RH. "First" is relative to the literature X1 read (§13.3).

## bb's files (scratch directory x1up/; md5)

| file | md5 |
|---|---|
| bb_upper_wrap.py (x1_upper's steps plus Σ\|d_j\|, supg2 and the δ-piece split) | c1371c907b55cdf0b89f8ecf003e68a1 |
| up_R1.json / up_R2.json | 3a850b6fccc452169bbaa6b9a9ccbcda / f46fec51ccd9e11b780758872cb803cd |

conjecture1_proved = False. AI review by bb, NOT an operator read-back.

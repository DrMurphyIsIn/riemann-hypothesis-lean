# WALL-1: attacking the wall of obstruction paper v1.1

2026-10-14. Lead: session e4 (the only RH author session; the Riemann, 23 and e9 sessions are closed). The independent
auditor is session bb. Everything here is AI work. conjecture1_proved = False. No result in this round is
expected to be progress on RH; the aim is to sharpen or correct the wall.

## The wall (paper v1.1, §8 B12 and kill test 13)
"A mechanism that carries single-Euler-product specificity all the way to Re s = 1/2." The paper's survey says the
ζ-specific mechanisms tested so far stop at or near the pole, and the known analytic crossings (the zero-free region,
Liu's 0.874957) stop at a quasi-RH region.

## The lead's hypothesis (to be attacked, not assumed)
The survey misses one classical family. **Zero-density estimates carry ζ-specificity all the way to the line, but only
in measure.**
- Bohr–Landau (1914): N(σ,T) = o(T) for every σ > 1/2. Selberg (1946): N(σ,T) ≪ T^{1−(σ−1/2)/4} log T.
- For Davenport–Heilbronn, and for Epstein zeta functions of class number > 1 such as EP5 and EPQ2, the known results
  (Davenport–Heilbronn 1936; Voronin; and others to be checked) give ≫ T zeros in σ1 < σ < σ2 for some
  1/2 < σ1 < σ2 < 1.
- So the density statement separates ζ from the fakes at every σ > 1/2. What stops short of the line is not the
  specificity but the passage from "measure zero" to "empty".
- If this holds, the wall decomposes as RH = [density, PROVED, ζ-specific, reaches the line] + [amplification: one
  off-line zero ⇒ a positive proportion of off-line zeros near the same σ]. Bagchi's theorem (RH ⇔ strong recurrence of
  ζ) is one form of the second bracket.

## Tracks
- **A. Density crossing** (A/density.md). Verify or refute the hypothesis with citations read from source. Find which
  Euler-product ingredient the density proofs use (bounded coefficients of 1/ζ, i.e. the mollifier; Montgomery–Vaughan
  frequency separation of log n). Find which fakes violate density, and why. Do the function-field calibration: FK5 has
  ≍ T zeros at one σ, and the mean-value theorem degenerates because many divisors share one norm. Is the density
  mechanism FF-blind as a test? Run it against kill tests 1–13. Draft an amendment to B12 and kill test 13.
- **B. Amplification** (B/amplification.md). The density-to-pointwise step. Candidates:
  - Bagchi strong recurrence (RH ⇔ ζ approximates itself in the strip);
  - the Nakamura and Pańkowski self-approximation ζ(s+iατ) ≈ ζ(s+iτ), proved for α ≠ 1;
  - Deuring–Heilbronn zero repulsion;
  - Turán power sums;
  - any "one zero ⇒ many zeros" argument via the Euler product.

  For each: is it a collapse (kill test 1)? Does it hold for EP5/EPQ2/DH, i.e. is amplification the ζ-blind half? Where
  exactly is it unproved? Is the α → 1 limit of the α ≠ 1 theorem a meaningful attack, and what blocks it?
- **C. Numerics** (C/). Off-line zero counts N_off(σ0, T) for EP5, EPQ2 and DH, at σ0 = 0.6, 0.7 and 0.8 up to T as far
  as is affordable (target ≥ 1000). Fit against cT to test linear growth. Reuse
  bridge/B1/t3b_epstein_zeros.py and search2/M1/s1b_toeplitz_and_epq2.py. Cross-check a sample of zeros at 30
  digits.

## Gate 0 (lead, after A–C report)
GO if the decomposition holds with cited sources and the amplification half has a concrete, testable form that is not a
collapse. NO if density turns out not to be ζ-specific at the line, or if every amplification form is a collapse
(record which). Either way the paper's B12 and kill test 13 get a proposed amendment, to be reviewed by bb before any
revision. Publication is the user's call.

## Rules
- Labels: PROVED, COMPUTED (script path), CITED-READ (read in the source text), CITED-ABS, FROM MEMORY, CONJECTURED,
  SPECULATIVE.
- No self-audit. Same-session results are unverified until bb or another session checks them.
- Machine: OMP/OPENBLAS/MKL/VECLIB _NUM_THREADS=1. No heavy Lean builds. Stop if swap > 8 GB.

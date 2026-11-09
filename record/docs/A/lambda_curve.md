# Λ_min(X) through the Polymath15 criterion at kernel-feasible heights (A0 dbn-scoper)

Date: 2026-10-07. All numbers are **numerical (floating)**: IEEE double plus mpmath. Nothing here is Arb-rigorous.
conjecture1_proved = False.

## Verdict

At every kernel-feasible height in the brief, the Polymath15 (P15) criterion cannot certify any Λ below the 9/32 = 0.28125
we already have. For X/2 ≤ 1e5 it cannot certify any Λ below 1/2, which is the classical de Bruijn bound.

The reason is hypothesis (ii), the canopy. Hypotheses (i) and (iii) are not the obstruction. With the canopy proved the
P15 way, Λ = 0.27 needs a barrier at X ≈ 7.5e8, which is X/2 ≈ 3.7e8. That is about 600 times beyond the 6.4e5 ladder.

**Gate A recommendation: NO-GO.** No point satisfies Λ ≤ 0.27 at X/2 ≤ 1e5. The best point at X/2 ≤ 1e5 is Λ = 0.5099,
at X/2 = 1e5.

## The table

The "pure" variant means the canopy (ii) is proved analytically for every x ≥ X, as P15 did it. The idealized column
repeats the search with the Thm 1.3 error terms set to zero.

| X/2 | X (barrier) | t0 | y0 | Λ_min (pure) | Λ_min if Thm 1.3 error were 0 | barrier rel. margin | ζ zeros 0<T≤X/2 |
|---|---|---|---|---|---|---|---|
| 55/16 | 6.875 | – | – | none ≤ 1/2 | none ≤ 1/2 | – | 0 |
| 1e2 | 200 | – | – | none ≤ 1/2 | none ≤ 1/2 | – | 29 |
| 1e3 | 2000 | – | – | none ≤ 1/2 | 0.938 | – | 649 |
| 1e4 | 19832 | 0.4977 | 0.60 | 0.6777 | 0.6709 | 0.960 | 10,142 |
| 1e5 | 199875 | 0.4707 | 0.28 | **0.5099** | 0.5087 | 0.940 | 138,069 |
| 6.4e5 | 1279865.5 | 0.4045 | 0.22 | **0.4287** | 0.4284 | 0.945 | ≈1,072,715 |

The same search at larger heights supplies the points for the heuristic fit:

| N | X = 4πN² | t0 | y0 | Λ_min (pure) |
|---|---|---|---|---|
| 1000 | 1.26e7 | 0.3446 | 0.15 | 0.3558 |
| 3000 | 1.13e8 | 0.2931 | 0.15 | 0.3044 |
| 10000 | 1.26e9 | 0.2566 | 0.10 | 0.2616 |
| 69098 (P15's own point) | 6.0e10 | 0.20 | 0.20 | 0.22 passes, with canopy margin 0.070; t0 = 0.19 fails |

The CSV is `lambda_curve.csv`. Its last row is the "fill" variant at X = 55/8, described below.

## Method

### Hypotheses, as the Lean island states them

The criterion is `DBNM4P15Defs`, consumed by `dbn_p15_criterion`.

- **(i)** H_0 has no zero with 0 ≤ x ≤ X and √(y0²+2t0) ≤ y ≤ 1. In ζ terms, there is no zero with
  σ ≥ (1+√(2Λ))/2 and 0 ≤ T ≤ X/2. This is P15 Prop 3.3(i). It is weaker than Thm 1.2(i) as printed in the paper, which
  needs σ ≥ (1+y0)/2. The lead's brief quoted the Thm 1.2 form; the Lean form is the one that matters, and it helps.
- **(ii)** H_{t0} has no zero with x ≥ X+√(1−y0²) and y0 ≤ y ≤ √(1−2t0). This is the canopy.
- **(iii)** The barrier. I used P15's enlarged box [X, X+1] × [y0, 1] × [0, t0].

### Canopy (ii): `scripts/canopy.py`, `scripts/envelope.py`

The canopy is an infinite region, so it needs a bound that does not depend on the phase T = Im s_*. This is P15 §9.4
claim (b) together with §9.3 claim (c).

- For each truncation N, x ranges over [x_N, x_{N+1}) with x_N = 4πN² − πt/4.
- On each such block I bound dist(E·f_t, (−∞,0]) from below. E is an Euler mollifier over the primes {2}, {2,3}, {2,3,5}
  or {2,3,5,7}, whichever is best for that N.
- The bound uses P15's improved triangle inequality, generalized to any prime set.
- From that bound I subtract the κ term Z and |E|max times the Thm 1.3 error bounds (eab-bound) and (ec-bound).
- The worst-case σ and |γ| are taken at x_N.

The canopy margin must be ≥ 1e-3 on both the lower edge (y = y0) and the upper edge (y = 1). It is checked for:

- every N from N(X) to N(X) + min(300, max(20, N/10));
- then N growing by a factor of 1.08 up to 2e6, stopping once the margin is ≥ 0.5 and has increased three samples in a row;
- then a plain triangle-inequality tail on a log grid up to N = 1e12.

Bisection on t0 runs for each y0 on a grid with step 0.05. Near the optima I refined y0 to step 0.01.

I evaluate each N on its own. P15 instead truncates the coefficients at N+ for a whole block [N−, N+]. That shortcut is
not termwise monotone, so I avoided it. `canopy.py` keeps a rigorous "fringe" version for blocks, but it is not needed
at these sizes.

### Barrier (iii): `scripts/barrier.py`

For X ≥ 200 the barrier uses the f_t approximant with the argument principle (P15 §9.5):

- 400 points per edge and 41 values of t;
- min |f_t| on the boundary, compared with the Thm 1.3 error bound at the worst t and y;
- a numerical derivative bound D_z (finite-difference slope × 1.5), contributing D_z·h/2;
- the winding number.

X is chosen within 100 below the target to maximize min |f| at a few probe points (P15 §9.1). For X = 6.875 the barrier
uses direct quadrature of H_t (`scripts/ht.py`, class DirectH).

### Validation

- **P15's F values reproduce.** With P15's truncation convention and the constant e^{0.02y} = 1.004 in the bound
  |γ|n^y ≤ c(n/N−)^y, I get F = 0.0266, 0.0473, 0.0933. P15 printed 0.0263, 0.0470, 0.093
  (`scripts/p15_replicate.py`). With the looser constant c = 1.03 that P15's text prints, F is about 0.006 lower
  (0.0202, 0.0408, 0.0867). So P15's printed numbers were evidently computed with e^{0.02y}.
  - The Λ search in `canopy.py` uses e^{0.02y}(x/4π)^{−y/2}, which is the Thm 1.3 (gamma-bound) itself. That bound is
    valid, so no Λ_min depends on this choice.
  - F is a lower bound on dist(E·f_t, (−∞,0]), and the criterion needs F − Z − |E|·err ≥ 1e-3. A larger c lowers F,
    so c = 1.03 is the conservative direction.
  0.0933. P15 printed 0.0263, 0.0470, 0.093 (`scripts/p15_replicate.py`).
- **P15's headline point passes.** My full canopy scan passes at P15's own Λ = 0.22 point (X ≈ 6e10, t0 = y0 = 0.2),
  with margin 0.070. It fails at t0 = 0.19.
- **The f_t code agrees with direct H_t.** I compared f_t against H_t/B_t from direct quadrature, at 195 digits with a
  second node set agreeing to 5e-31. At x ∈ {250, 1000} with t > 0, |H/B − f| is 0.07–0.13, below the Thm 1.3 bound of
  0.15–0.70 (`out/ht_crosscheck.log`).

## Heuristic fit, and why X must be large

My five pure points (N = 126 to 10000) fit

    Λ_min(X) ≈ a / log(X/4π) + b,   a = 5.06,  b = −0.012   (max residual 0.0016)

Equivalently, Λ ≈ 2.53/log N, since log(X/4π) = 2 log N. A pure c/log X fit gives c = 5.94, with a worse residual of
0.023. P15's §10 table fits c = 5.59.

| Target Λ | X needed (interpolated in 1/log X) | X/2 |
|---|---|---|
| 9/32 = 0.28125 | ≈ 3.9e8 | ≈ 1.9e8 |
| 0.27 | ≈ 7.5e8 | ≈ 3.7e8 |
| 0.25 | ≈ 3e9 (fit) | ≈ 1.5e9 |
| 0.22 | ≈ 4e10 (fit) | P15 used 6e10 |

### Mechanism

The canopy must hold for infinitely many x. A bound that cannot see the phase T is therefore needed, and that means a
triangle inequality on the Dirichlet polynomial Σ b_n^t n^{−s_*}.

Such a bound needs Re s_* = σ to exceed a fixed threshold σ_c. In practice σ_c ≈ 1.75 at y0 ≈ 0.2. The Euler mollifier
lowers σ_c a little but does not remove it. Since σ = (1+y)/2 + (t/2) log N, reaching the threshold forces
t0 ≳ (2σ_c − 1 − y0)/log N. At the optimum (N = 319) the binding term is the tail sum Y ≈ 0.68–0.76. The Thm 1.3 error
there is only 0.001–0.003, which is why the zero-error column barely moves.

### The deeper reason (P15 §10)

Suppose an RH-violating zero sits at height T with y ~ 1. Its neighbours push it toward the axis at a speed of about
log T, so it needs a time of about 1/log T to reach the axis.

Any proof of (ii) beyond X must exclude such zeros at time t0. So t0 ≳ c/log X is forced by what is unknown about ζ above
X/2, not by weak numerics. This matches the zero-error column: a perfect H_t evaluator gains less than 0.002.

## Cost of hypothesis (i) at each X

In the Lean form, (i) for a given Λ is the strip σ ∈ [(1+√(2Λ))/2, 1] for 0 ≤ T ≤ X/2.

- **For every Λ the canopy can certify at these heights (Λ ≥ 0.4287), (i) is free.** QRH (ζ ≠ 0 for σ > 7/8) covers it
  entirely, because √(2Λ) > 3/4 exactly when Λ > 9/32. For Λ ≥ 1/2 the strip is only the line σ = 1, which is classical.
  So (i) is never the bottleneck here.
- **For a hypothetical Λ = 0.27, (i) needs the thin strip σ ∈ [0.8674, 7/8].** QRH does not reach it.
  - The classical zero-free region σ ≥ 1 − 1/(5.56 log T) gives σ ≥ 0.98 at T = 1e5, so it is useless here.
  - The strip lies far from the critical line, so it can be certified by a |ζ| lower-bound mesh rather than by Turing-style
    zero counting.
  - The cost is linear in X/2: about (X/2)/h evaluations of ζ, with h ≈ 0.01–0.05.

  Zero counts up to X/2, for scale:

  | X/2 | ζ zeros with 0 < T ≤ X/2 |
  |---|---|
  | 55/16 | 0 |
  | 1e2 | 29 |
  | 1e3 | 649 |
  | 1e4 | 10,142 |
  | 1e5 | 138,069 |
  | 6.4e5 | ≈ 1.07e6 |
  | 3.7e8 (needed for Λ = 0.27) | ≈ 8e8 |

  The Arb discharge memo (ANDURIL) rates kernel verification at 1e9 as infeasible.
- **The paper's Thm 1.2 form would be far worse.** With y0 ≈ 0.1 it would need σ ≥ 0.55, which is essentially RH
  verification. The Lean island's Prop 3.3 form is a real advantage. It just does not matter, because (ii) binds first.

## The "fill" variant (hypothesis-free (i) at X = 55/8)

The canopy can be split into two parts:

- on a finite range [X, X_a], certify it by a phase-dependent mesh (argument principle on f_t or direct H_t);
- beyond X_a, use the analytic bound. That gives Λ = Λ_pure(X_a).

At X = 55/8, (i) is free (`dbn_p15ZeroFreeRect_of_le`), and the barrier is trivial: direct H_t gives relative margin 0.9988
with 2640 mesh points. The last CSV row records filling to X_a = 1.28e6, which gives Λ = 0.4287.

To reach 0.27, the fill must run to X_a ≈ 7.5e8 with N up to about 7700 terms per evaluation. At the barrier's step
h = 1/400 that is roughly 3e11 evaluations of f_t. This is P15-grid scale, so it is infeasible in the kernel. The fill
does not escape the c/log X law; it moves the cost from (i) to (ii).

## Does Thm 1.3 (M5) have to be built?

**Yes, for every row.** (ii) is an infinite x-range, and the only available proof of it is the analytic canopy bound,
which rests on Thm 1.3's effective error terms.

- The barrier alone could avoid Thm 1.3 at X ≲ 2000 by direct quadrature, which needs about 0.17·X digits.
- At X ≥ 2e4 the barrier needs Thm 1.3 as well. There its error is 0.03–0.06 against min |f| of 1.3–1.7.

## Rigor and caveats

- **Floating point only.** The canopy check for each N is a finite sum of explicit reals, so it is directly Arb-able.
  The tail N → ∞ relies on numerical monotonicity; P15 handles it with Lemma 9.1-style arguments.
- **The barrier's t-direction is sampled, not bounded.** The maximum boundary jump between consecutive t-samples is
  0.50–0.62, against min |f| of 1.27–1.53. A rigorous run needs a ∂_t bound or a finer t-grid. D_z is a finite-difference
  estimate.
- **The y0 grid is coarse at large heights.** Its step is 0.05 at N ≥ 1000; I refined it to 0.01 only at N ∈ {39, 126, 319}.
- **The bisection assumes the check is monotone in t0.** Every scanned case behaved that way. The reported optima were
  re-checked by the same scan.
- **Different methods might do better.** Better T-free bounds than P15's, such as other mollifiers or second-order
  triangle inequalities, could lower the constant a. The §10 heuristic says they cannot change the 1/log X shape without
  new information about ζ above X/2.

## Files and reproduction

All under `A`; the scripts run with `[local engine dir]/venv/bin/python` and `OMP_NUM_THREADS=1`.

- `scripts/canopy.py`: the canopy bound; running it prints the validation against P15.
- `scripts/envelope.py N1,N2,... out.json`: the Λ_pure search. Setting `P15_NOERR=1` gives the zero-error variant.
- `scripts/refine.py`: y0 refinement around the optima.
- `scripts/barrier.py thm13|direct X t0 y0`: the barrier check.
- `scripts/ht.py`: the f_t and direct H_t evaluators, plus the cross-check.
- `scripts/hyp_i_cost.py`: zero counts and strip thresholds for (i).
- `scripts/fit.py`: the heuristic fit.
- `scripts/p15_replicate.py`: reproduces P15's F values.
- `scripts/make_table.py`: builds the CSV.
- `out/`: raw JSON and logs.
- `dbn_upper_bound/`: the public P15 code, cloned for reference and not modified. `paper/`: the arXiv source.

# KWin2 past L = 1/2: decision, 2026-10-11

**Decision: no monolithic certificate at 2L <= 1.098.** Run a cheap probe of a structured certificate
first, at L = 1/2, where the existing certificate gives a known reference cost.

## Inputs
- e9's ONE_PRIME_WINDOW_2026-10-11.md (branch registry/liu-nodes 17ef7dcd7). Spline basis, 60 digits,
  n = 30 to 240, checked by an 80-digit rerun.
- [owner]-23's Weil ladder (gate0/weil_ladder.md).

## Numbers
| L | floor, n -> infinity | margin of w2 to the upper edge |
|---|---|---|
| 0.50 | 9.6e-7 | |
| 0.549 | 5.6e-8 | 1.6e-6 |

- At L = 0.549 the floor is 6 to 7 times below the 3.5e-7 that the L = 1/2 certificate needs. That
  certificate already costs 19 GB of memory and 50 CPU-minutes.
- The knife edge is entirely in one even-sector scalar. The pole term is rank one in each sector. With
  M = K - w2 Q (K is the archimedean part without poles), positivity is equivalent to two conditions:
  - M >= 0 on the hyperplane where the pole functional vanishes. The margins are 0.0011 (even) and
    0.044 (odd).
  - rho = 2 <p, M^{-1} p> <= -1 (even) and <= 1 (odd). The measured values are -1.000000057 and 0.99910.

## Why not build it now
- **No discriminating power.** The ladder shows that positivity rungs below L of about 1.86 cannot
  separate zeta from Davenport-Heilbronn. DH has no pole and no knife edge: lambda_min is about 0.22.
  Going from 2L <= 1 to 2L <= 1.098 adds 10% of window and no information about the zeros (PR #604).
- **High cost.** A monolithic LDL^T at a 5.6e-8 floor probably will not fit in memory on this Mac.

## What would change the decision
The structured certificate splits the problem into three parts:
1. LDL^T of M on the hyperplane, with a comfortable margin.
2. The tail condition.
3. One exact rational check of the Schur scalar.

If that split reproduces the L = 1/2 theorem at well under 19 GB, it is an emitter improvement worth
having. The L = 0.549 extension then becomes cheap enough to do.

**Probe:** re-emit L = 1/2 in the split form and compare peak memory against the existing certificate.
Not started.

conjecture1_proved = False.

## Addendum: final numbers and the binding cost

Source: e9's revised note, commit 941091f51. It uses the Legendre even/odd basis at 60 digits and matches
reconcile.py to every printed digit.

| L | floor |
|---|---|
| 0.50 | 9.37e-7 |
| 0.52 | 3.49e-7 |
| 0.54 | 1.07e-7 |
| 0.549 | 5.63e-8 |

- At L = 0.549 the floor is converged to about 1% in basis size.
- The c-interval at 0.549 is [0.9801775, 0.9802612]. The weight sqrt(2) log 2 = 0.980258 sits inside it,
  8.1e-5 above the lower edge and 3.1e-6 below the upper edge.
- The prime window at 0.549 is q in [2 - 4.9e-7, 2 + 2.2e-5].

**The binding cost is the minorant, not the head.** The Psi_0 minorant in KWin2_Par12.lean has a gap of
about 1.2e-7 at low frequency (checked in its header). That is about twice the whole floor at L = 0.549.
So any extension past about L = 0.53, split form or not, needs a tighter minorant first. The levers are
more series terms, more exact Lorentzians, and finer pieces near t = 0. The split-form probe at L = 1/2
should measure minorant cost and head cost separately.

The decision stands.

**Note on the series-term lever.** The KWin2_Par12 header says raising Nser to 1500 makes the kernel's
`Finset.range` sum too deep, and `decide` gets stuck. So the minorant cannot be tightened just by adding
terms. Two options:
- a closed-form or integral bound for the series tail past Nser;
- chunked partial sums, as in the earlier idx_complete fix for chunked ranges.

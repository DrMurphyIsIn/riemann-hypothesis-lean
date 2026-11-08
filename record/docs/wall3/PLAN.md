# WALL-3: attacking the wall mapped in paper v1.2 (§8)

2026-10-15. Lead: session e4. Independent auditor: bb. All AI work. conjecture1_proved = False.
- Success means a new precise, falsifiable statement, a surviving mechanism, or the missing calibration object.
- A proof of RH is not expected.
- Every report states plainly what it does and does not establish.

## The wall (paper v1.2, Zenodo 10.5281/zenodo.23382261, §8; wall2/gates/gate0.md)
- **The step.** Given the proved density theorems (N(σ,T) = o(T), with sufficient ingredients (R) + (F)), RH is the
  step from "density zero" to "empty".
- **Frontally (F1),** this is "one off-line zero forces ≥ T^{θ*+δ} zeros", which needs a LOWER bound on how often
  ζ's non-Euler remainder nearly coincides near a hypothetical zero, at probability about T^{−c}. Every tool examined
  in WALL-1/2 gives only UPPER bounds.
- **Ingredients.** ζ has a functional equation (FE), integrality, and ζ-strength (F) (θ = 0). The known fakes each
  lack some of these. NO known object isolates any one of them at ζ strength.
- **The missing calibration object.** No Beurling system with sub-square-root (F) (θ < 1/2; NOT ζ-strength, which means θ = 0), an Euler product and (R) is
  known to have an off-line zero beyond its natural line (1+θ)/2.
- **Calibration set.**
  - EP5, EPQ2, DH: fail (R).
  - DMV (θ > 1/2) and BZ (θ = 1/2, conjectured): lack the FE and integrality.
  - FK5 and the FF fakes: lack (F) and geometry.
  - Selberg zeta: real exceptional zeros; (R)/(F) unverified.
- **Kill tests:** paper v1.2 KT1–KT19 (KT16 folded into KT14). KT14 refutes only. KT19 is the support test.
- **Tools.** Harness wall2/H/ (README); Telperion arb_fakes on the unpushed branch wall2/telperion-fakes
  ([Arda checkout]; venv wall2/T/venv); T's TOOLS.md.

## Tracks
### Frontal: classical sources of LOWER bounds
- **R. Resonance method** (R/).
  - The resonance method (Soundararajan 2008; Aistleitner; Bondarenko–Seip; de la Bretèche–Tenenbaum) gives LOWER
    bounds on how often ζ is large, by positivity of a resonator: ∫|R(t)|² |ζ|² ≥ … .
  - Can a resonator be built that detects near-coincidence ζ(s+iτ) ≈ ζ(s) on a disc around a hypothetical ρ0, i.e.
    that lower-bounds the measure of the recurrence set E(T) of F1?
  - State the exact inequality it would give and compare it with F1's would-suffice threshold T^{θ*+δ}.
  - Then run it on EP5 (it should fire), DMV/BZ (it must fail if it uses FE/integrality) and DH.
  - Where does the resonance method's positivity come from, and is it fake-blind?
- **P. Turán power sums and integrality** (P/).
  - Turán's power-sum method gives LOWER bounds (min over ν of |Σ b_j z_j^ν|) and is the classical engine of Ω- and
    zero-density results.
  - WALL-1 B found it effective only near σ = 1. Re-examine it with integrality as the explicit extra input
    (Vinogradov–Korobov-type exponential-sum structure, which DMV lacks).
  - Is there a Turán-type lower bound near the line that uses n ∈ N essentially?
  - Calibrate on DMV/BZ (no integrality) and on Selberg zeta (no integrality, finitely many exceptional zeros).
- **E. The functional equation as a lower-bound source** (E/).
  - In the approximate functional equation the reflected term χ(s)·D(1−s) is not negligible near the line (it
    dominates on 20–46% of t; bb's X3 review).
  - Does pairing a hypothetical zero ρ0 with its FE partner 1−ρ̄0 force a structured coincidence, i.e. a LOWER bound
    on near-coincidences of the main/dual pair?
  - Test the would-be statement on DH and EP5: both have the FE and fail RH, so any FE-only mechanism must fail for
    them, and the track must say exactly what else it uses.
### The missing calibration object
- **B. A sub-square-root (θ < 1/2) Beurling fake, or a theorem that none exists** (B/). (Terminology fixed per bb: "ζ-strength" means θ = 0 only.)
  - Survey the literature on Beurling systems with N(x) = Ax + O(x^θ), θ < 1/2: Broucke–Debruyne–Vindas, Hilberdink,
    Zhang, Diamond–Zhang's book, Révész.
  - Is there a known construction with an off-line zero beyond (1+θ)/2?
  - Is there a theorem forbidding it, i.e. a "Beurling RH-analogue" from (F) at θ < 1/2 + (R)?
  - If neither exists, attempt a construction (perturbed log-primes / continuous Beurling systems, extending H's BZ,
    wall2/H/beurling.py), with all of (i)–(iv) checked and the x^0.7 lesson from bb's BZ recheck applied:
    compare against no-zero controls and go to large x.
  - Either outcome is a finding. A construction would refute any mechanism using EP + (R) + (F at θ < 1/2) + density;
    a theorem would be a genuine Beurling-RH result.
### Telperion
- **T. Telperion certification** (T/).
  - Certify the round's finite claims: resonance-method instances, Turán lower bounds on explicit finite sums, and
    track B's zero boxes for any new Beurling object.
  - Use arb_fakes, with the pole guard (`poles=`), and the existing emitters (hunt/probe/psd/sonc for finite
    inequalities).
  - Trust classes COMPUTED / ARB / KERNEL; anything from arb_fakes carries its unpushed-branch provenance.

## Gate 0 (lead)
For each track: GO (a new statement, a mechanism or the object) / NO (a named obstruction, which becomes a new kill
test) / OPEN (a specific next step). Every report goes to bb before anything is promoted. The paper, registry and
release are the user's call.

## Rules
- **Labels:** PROVED, COMPUTED (script path), ARB, KERNEL, CITED-READ, CITED-ABS, FROM MEMORY, CONJECTURED,
  SPECULATIVE. Read primary sources where claims matter; never present a second-hand citation as read.
- **Kill-test numbering:** new kill tests are numbered KT20 and up, and must not reuse any number. The lead assigns
  final numbers.
- **Machine:** OMP/OPENBLAS/MKL/VECLIB _NUM_THREADS=1; at most 2 heavy processes per track; stop if swap > 8 GB.
- **No Lean builds**, except track T's single-file checks via `ARDA_LEAN_SLOTS=1 leanlock`.
- **No git** except track T, on its own branch, with no push.
- No self-audit.

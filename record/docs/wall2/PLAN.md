# WALL-2: frontal and flanking assault on the located wall

2026-10-14. Lead: session e4 (the only RH author session). Independent auditor: bb. All AI work.
conjecture1_proved = False. The user asked for a full frontal and flanking assault. Success here means a NEW, precise,
falsifiable statement about the wall, or a candidate mechanism that survives the kill tests. A proof of RH is not
expected, and every report must say plainly what it does and does not establish.

## Where the wall is (WALL-1, reviewed by bb)
Inputs: wall1/A/density.md, wall1/B/amplification.md, and bb's reviews in [auditor's tree]/review_wall1_A/
and review_wall1_B/.

- **Density half: PROVED.** For ζ, N(σ,T) = o(T) at every σ > 1/2 (Carlson; Selberg N ≪ T^{1−(σ−1/2)/4} log T). The proof
  needs (R), coefficients of 1/F ≪ n^ε, and (F), regular frequencies log n (Broucke 2024 Thm 1.3). It needs no Euler
  product or functional equation as such.
- **Amplification half: ≡ RH.** The step "density zero ⇒ empty" is, given density, RH itself (Bagchi). Strong recurrence
  restates nonvanishing.
- **The wall** is therefore the step from density zero to EMPTY, i.e. pointwise to Re s = 1/2.

### The calibration polygon: each fake lacks a proper, nonempty subset of ζ's ingredients
(Corrected per bb. DMV lacks two (FE and integrality); FK5 lacks two ((F) and geometry). The test is unchanged: a
mechanism must fail for every fake that lacks something it uses.)
| object | Euler product / (R) | functional equation | integrality (frequencies log n, n ∈ N) | (F) separated freqs | geometry (FF Hodge) | RH |
|---|---|---|---|---|---|---|
| ζ | yes | yes | yes | yes | ? | ? |
| EP5, EPQ2 (Epstein, h = 2) | NO (fails (R)) | yes | yes | yes | n.a. | fails, ≫T off-line zeros |
| DH | NO | yes | yes | yes | n.a. | fails, ≫T |
| DMV Beurling systems (θ > 1/2) | yes | NO | NO | yes, but only at θ (ζ has θ = 0) | n.a. | violates the RH-analogue at its natural line (1+θ)/2; density holds for α > (1+θ)/2 only (bb, H review), NOT ζ-strength. Do not conflate with Broucke Thm 6.3's system. H's BZ is a genuine finitely-many object, with off-line zeros exactly {ρ, ρ̄}. Revised to β = 0.85: beyond its natural line in theory (the zero is a pole of 1/ζ_P and does not enter N); (F) at θ = 1/2 CONJECTURED, with seed-dependent finite-range evidence (N−Ax ≈ x^0.7 to 1e6, per bb). A calibration fake for the θ=1/2 class at best, NOT ζ-strength (F) |
| FK5 (F_5) | yes, positive integer a_d | yes | yes | NO (FF) | NO | fails |
| true curves over F_q | yes | yes | yes | NO | yes | holds (Weil) |

**Added calibration case (bb F2 review).** Selberg zeta functions have an Euler product over primitive geodesics, an FE,
and FINITELY MANY but possibly nonzero off-line zeros (the exceptional eigenvalues; removing them is Selberg's eigenvalue
conjecture). They lack integrality (geodesic lengths are not log n) and have order 2. Use them to calibrate any
"finitely many ⇒ none" step.

**Polygon test (new kill test KT14).** (bb: KT14 can only REFUTE mechanisms, never certify one.) A mechanism for the empty step must name which ingredients it uses. It must fail
for EVERY fake that lacks one of them.
- **CORRECTED (bb, H review):** DMV-type systems refute "Euler product + (R) + density" only with (F) read at θ > 1/2.
  **No Beurling system is known with ζ-strength (F) (θ < 1/2) and an off-line zero beyond its natural line.** That is
  exactly the calibration object KT14 needs, and its absence is itself a finding: KT14's DMV leg is NOT established at
  ζ strength. A mechanism using Euler product + (R) + ζ-strength (F) + density is not refuted by any known object.
- So the empty step must use the functional equation or integrality in an essential way ONLY IF a ζ-strength DMV-type
  fake exists. That is OPEN; until then this is a heuristic, not a kill. EP5 and DH show that FE + integrality alone is
  not enough.
- This adds to kill tests 1–13 of paper v1.1 §9, as amended by WALL-1.

## Tracks
### Frontal (direct on the empty step)
- **F1. Effective self-approximation** (F1/). Bagchi's mechanism made quantitative.
  - Split ζ near a hypothetical zero ρ0 into a frozen small-prime part (positive density of τ freezes τ log p for p ≤ P,
    by Kronecker) and a random large-prime tail.
  - Compute EXACTLY the inequality, a lower bound on how often the tail approximates the target tail near ρ0 at an
    effective height range, that would contradict Selberg's density bound. Write it as "it would suffice that ...".
  - Locate where it fails: does the target tail necessarily sit at probability ≍ exp(−c P^{...}), and is that below
    the density exponent?
  - Run KT14: DMV must defeat any version that uses only Euler product + density. Find exactly where FE/integrality
    would have to enter.
- **F2. The rung ladder** (F2/). Map the internal structure of the wall: intermediate statements strictly between
  density o(T) and RH. Candidates:
  - N(σ,T) ≪ T^{ε};
  - N(σ,T) = O(log T);
  - finitely many off-line zeros;
  - zero-free regions of de la Vallée Poussin/Vinogradov type;
  - density hypothesis and Lindelöf;
  - "no zeros with σ > 1/2 + δ for some δ" (quasi-RH).

  For each rung: known implications, what each fake and DMV satisfies, which ingredient first becomes necessary, and
  whether any rung is provable from FE + integrality + Euler product beyond what is known. Find the first rung DMV
  violates (FE/integrality must enter by then) and the first rung EP5 violates.

### Flanking (orthogonal formulations, with known powerful tools)
- **X1. Homogeneous dynamics** (X1/). The wall in dynamics language is "the base point of a uniquely ergodic Kronecker
  flow on T^∞ must be generic for a σ-dependent observable". Specific points have been proved generic before by
  arithmetic structure: Duke's theorem (CM points, via subconvexity); Einsiedler–Lindenstrauss–Michel–Venkatesh;
  Ratner-type rigidity.
  - Can ζ's base point be realised as a special orbit in a homogeneous space where such theorems apply?
  - KILL TEST: EP5 is the SL_2(Z) Eisenstein series at the CM point i√5, so any homogeneous mechanism must separate EP5
    from ζ.
- **X2. Infinite-polydisc function theory** (X2/). The Bohr lift sends Dirichlet series to H²(D^∞) (Hedenmalm–Lindqvist–
  Seip; Nikolski's cyclicity formulation of RH; Báez-Duarte; Nyman–Beurling).
  - For polynomials in finitely many variables, cyclicity ⇔ no zeros in the open polydisc (where known).
  - Is "density zero vs empty" a finite-n vs n = ∞ phenomenon here?
  - What do EP5 (no Euler product, so its lift doesn't factor), DMV and FF look like in this language?
  - Is there a cyclicity/zero-set theorem in D^∞ that uses multiplicative (product) structure?
- **X3. Unlikely intersections and o-minimality** (X3/). Can off-line zeros be framed as special or atypical points, so
  that Pila–Wilkie counting or Zilber–Pink-type finiteness gives "finitely many off-line zeros"? That would be a rung of
  the F2 ladder strictly between density and RH. Related: Schanuel-type transcendence of zeros, and definability of ζ
  restricted to strips (it is NOT definable in R_an; is it in R_an,exp? what is known?). Assess honestly; abandon early if
  it is pure analogy.

### Infrastructure
- **H. Fake harness** (H/). Build reusable, validated evaluators and data that the other tracks can call:
  - EP5, EPQ2 and DH (reuse wall1/B/fastL.py and wall1/C/core.py);
  - a NUMERICAL Beurling/DMV-type system with (R)+(F), an Euler product and an off-line zero. If the real DMV
    construction is infeasible, a documented toy with the same properties;
  - FK5 and true curves (reuse twoleg/B/common_ff.py);
  - Li coefficients λ_n for ζ, EP5, EPQ2 and DH. bb notes these have never been computed on the fakes; that is a cheap
    test of where ζ-specificity shows in Li.
  - Document the API in H/README.md.

### Telperion (added at the user's request: "use Telperion to its full extent")
- **T. Telperion certification** (T/; branch wall2/telperion-fakes in [Arda checkout], unpushed).
  - Arb-certified zero zoo: extend arb_dh to EP5/EPQ2, certify the named off-line zeros, and certify the EP5 off-line
    counts at t ≤ 200. This upgrades paper claim B1.
  - Arb Li coefficients on the fakes (li_coeff generalised).
  - The polygon fakes registered as negative controls (negative_control_harness): every RH-type emitter must refuse
    them.
  - Small kernel lemmas where cheap.
  - T/TOOLS.md: Telperion invocations for every track.
- **Every track** labels each number by trust class: COMPUTED (float), ARB (Arb sidecar) or KERNEL (Lean). Each uses
  Telperion's existing emitters where they fit:
  - F1: bagchi_recurrence and hunt;
  - F2: the kernel-checked rungs (dlVP ZFR, AllZeros_h100, QRH 7/8, Liu Λ, 0 ≤ Λ ≤ 9/32);
  - X2: baez_duarte, with fakes as negative controls;
  - X3: twofreq_offline and selfinversive_rigidity;
  - H: li_coeff and arb_dh as references.
- **Promotion path.** Draft registry nodes and grants only on the user's word. Comparator records follow the established
  missions flow.

## Gate 0 (lead, after all tracks report)
For each track, one of:
- GO: a new precise statement or surviving mechanism;
- NO: a named obstruction, which becomes a new kill test;
- OPEN: a specific next step.

All reports go to bb for review before anything is promoted. The paper (v1.2) and registry are the user's call.

## Rules
- Labels: PROVED, COMPUTED (script path), CITED-READ, CITED-ABS, FROM MEMORY, CONJECTURED, SPECULATIVE.
- Read primary sources where claims matter. Never present a second-hand citation as read.
- No self-audit. No Lean builds. Don't touch git repos.
- Set OMP_NUM_THREADS = OPENBLAS_NUM_THREADS = MKL_NUM_THREADS = VECLIB_MAXIMUM_THREADS = 1. Each track uses at most 2
  heavy processes. Stop if swap > 8 GB.
- WALL-1 track C (EP5/DH counts to T = 3000/10000) is still running in wall1/C/. Don't kill it.

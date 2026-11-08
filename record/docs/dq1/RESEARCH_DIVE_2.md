# DQ-1 research dive 2: orthogonal directions that escape the three-way reason (brief, 2026-10-31)

**Decision (the user, 2026-10-31):** "Do another round of orthogonal research directions for RH under the Dyson quasicrystal route."
Dive 1 (SYNTHESIS.md) closed all four of its directions. This brief is literature-first and generates ideas.
conjecture1_proved = False. Nothing here is progress on RH unless a gate says so.

## What dive 1 established (read SYNTHESIS.md and the four memos R1–R4 first)
Every quasicrystal, real-rootedness or positivity property tried so far is decided by one of three things, and none carries the
sign:
- **(a) Torus-wide.** A property of log-n-frequency objects on the Bohr torus is invariant under prime twists
  (Kronecker–Hurwitz; KT74 proposed).
- **(b) Archimedean-only.** Davenport–Heilbronn (DH) shares the Γ-factor.
- **(c) The t = 0 value.** That is RH itself. Lemma U says flow quantities are ζ-specific only through t = 0. Lemma L0 says strip
  contraction is never a sign source.

Plus "instant de-crystallisation": for t > 0, H_t is in no Gonçalves pair.

## FILTER: dive 1's F1–F9, plus
- **F10:** the candidate must say explicitly which of (a), (b) and (c) it escapes, and how.
  - A route escapes (a) only by using structure that prime twists destroy. Examples: the ADDITIVE structure of ℕ (n ↦ n+1, n²,
    lattices, modularity), or a second scale or conductor.
  - It escapes (b) only by using primes non-trivially.
  - It escapes (c) only by producing ζ's t = 0 statement from objects defined without RH. Examples: limits, transfers, spectral
    realisations.
- **F11, CORE "two scales":** Conrey–Iwaniec needs a second conductor, and ζ alone has one scale. A route claiming a second scale
  names it.
- **F12, prior coverage:** check the earlier rounds and say what is new relative to them:
  - FF-1 (function field, ff1);
  - WALL-6 Q2 (BRS, the Vedana strip; wall6/Q2/literature.md);
  - the G programme (Epstein ladder; memory project_g_programme_closed.md);
  - QC-1 (toric);
  - WALL-1 (DMV Beurling systems are multiplicative but lack additive ℕ).

## Directions (one agent each)
- **S1. Hurwitz/Laguerre–Pólya transfer.** Ξ ∈ LP ⇔ RH, and LP is closed under local uniform limits (Hurwitz). Is ζ, or Ξ, an LP-limit
  of functions whose RH is KNOWN? Candidates for the approximants:
  - zeta functions of curves over F_q (Weil);
  - Selberg zetas;
  - F₁ / Connes–Consani / Deninger "q → 1" constructions;
  - Hermite–Biehler families.

  The approximants must be defined without RH, and the construction must FAIL for DH (which is not in LP). Name exactly where DH
  breaks. Literature: F₁-zeta limits, Kim / Lee–Yang-type limits, the Pólya–Schur / Borcea–Brändén preservers, and any "ζ as a
  limit of curve zetas" result. Check FF-1 coverage.
- **S2. Additive-ℕ quasicrystals: modularity and the two heat flows.** Jacobi θ solves the ADDITIVE heat equation (modular parameter
  τ); de Bruijn's flow is a heat flow in log scale. Investigate:
  - the interplay of the two flows (Φ is built from θ; the paper's kernel layer is [local path]);
  - Radchenko–Viazovska Fourier interpolation;
  - Bondarenko–Radchenko–Seip interpolation with zeros of ζ (WALL-6 called BRS "blind": re-check that verdict at source);
  - Kulikov–Nazarov–Sodin Fourier uniqueness;
  - whether the additive (modular) structure, which prime twists destroy, carries any sign.

  Calibrate on Epstein zetas, which have FE, lack an Euler product and have off-line zeros (built-in fakes), and check the G
  programme's Epstein result.
- **S3. Cut-and-project and model sets: Dyson's classification, with number fields.** Meyer: harmonious sets ⇔ Pisot/Salem; model
  sets have pure-point diffraction with arithmetic structure. Ask:
  - is any zero/prime pair a model set, or a limit of model sets, of a number-field lattice (Dedekind/Hecke L, real quadratic
    fields)?
  - does a unit group or regulator give the "second scale" (F11)?

  Literature: Meyer, Baake–Grimm, Lagarias's "mathematical quasicrystals", Dyson's remarks, model sets for Dedekind zetas.
- **S4. Trace-formula quasicrystals: the modular surface.** The Selberg trace formula for SL₂(ℤ) is a genuine crystalline pair
  (lengths ↔ eigenvalues), with spectral self-adjointness, and its scattering determinant φ(s) = ξ(2s−1)/ξ(2s) carries ζ's zeros as
  resonances. Ask:
  - does any positivity or crystalline property of the modular-surface pair constrain the resonances, i.e. ζ's zeros?
  - Sarnak: class numbers via Selberg zeta; geodesic lengths = log of units.
  - Known obstruction: resonances are not constrained by self-adjointness. Find whether anything beyond it is known (Lax–Phillips,
    Pavlov–Faddeev, Uetake, Connes's adelic version).

  Calibrate: a non-arithmetic surface's scattering is the fake.

## Rules (as dive 1)
- **Sources:** read at source with the alphaXiv tools. Mark each claim CITED-READ (with page or section) or FROM MEMORY. Nothing
  FROM MEMORY may be load-bearing.
- **Computation:** small and local only (mpmath; under 2 cores; under 30 minutes). No Lean or lake, and no external code run.
- **Output:** dq1/S<k>/memo.md, containing:
  - a literature map;
  - 2–5 candidates, each with an exact statement, an F1–F12 score with the failing line named, which of (a), (b) and (c) it escapes,
    and an honest probability;
  - the top candidate and its cheapest falsifier;
  - what is not new.
- **Honesty:** never call anything progress on RH. Say plainly if a direction is dead.

## Amendment (the user, 2026-10-31): constructive stance
"Do not fall prey to the limiting belief that RH cannot be proven just because this is a notoriously hard problem to solve."
- Replaces the "honest probability" and "say plainly if dead" framing.
- Every obstruction gets a **Repair**: the concrete construction, structure or strengthened hypothesis that would get past it,
  and why the zoo fakes would fail it.
- Each memo ends with the most promising repair and its next concrete step.
- Unchanged: the labels, calibration, F1–F12 scoring, compute limits and bb gates. A direction with a plausible repair is OPEN.

## Amendment 2 (the user, 2026-10-31): attempt the way around; use Telperion
"if you find obstructions then the next step should always be to attempt a creative way around the obstruction. Also we should
utilize Telperion as much as possible where appropriate"
- **Obstruction → attempt, not just name.** For each obstruction:
  - write the workaround, then actually TRY it within budget: a derivation, a small computation, or a Telperion certificate;
  - record what happened. If the attempt itself hits a new obstruction, attempt a way around that one too, at least two levels
    deep where the budget allows.
- **Telperion, used wherever a step is certificate-shaped.**
  - Run it only from the detached main worktree `[Telperion checkout]` (main 49f930b), as
    `cd [Telperion checkout] && PYTHONPATH=src python3 -m telperion.cli <verb>`.
  - NEVER run it in [Telperion checkout], which is the live step-6 branch.
  - Allowed: the pure-Python verbs, which do exact triage and emit Lean text:
    - `prove` (a single goal `0 <= expr`: a kernel-checkable discharge, or FALSE with a rational counterexample);
    - `probe`, `hunt`, `relax`, `sharpen`, `margins`, `certify` (symbolic self-checks), `sonc`, `psd`;
    - the Arb winding-box zero counts (WindingBoxZeroEmitter / arb_winding), for certified zero counts of models and fakes.
  - RH-relevant shapes to look at: PolyaZerosEmitter, InterlacingEmitter, SturmPositiveEmitter, LehmerPairEmitter,
    BraggAmplitudeEmitter, SelfInversiveRigidityEmitter, BaezDuarteEmitter, RobinGrowthEmitter, ZeroSumMajorantEmitter,
    ZeroFreeRegionEmitter.
  - Use Telperion to settle finite or inequality sub-lemmas exactly, and to certify calibration facts on the fakes, instead of
    floating-point checks.
  - **Lean stays with the lead.** Any step that would run lean or lake goes to the lead, who builds it via leanlock and checks it
    with Comparator. This covers probe-negation, fingerprint, emit-and-build, and `verify` if it builds. If a verb starts to
    invoke lean or lake, stop it.
    - Write each candidate lemma that is ready to formalize as an exact Lean statement in the memo, under "Telperion statement
      layer".
  - No `island` or `mission` writes.
- Everything else in the rules is unchanged: the compute limits (under 2 cores, under 30 minutes per job), the labels, the
  calibration and the bb gates.

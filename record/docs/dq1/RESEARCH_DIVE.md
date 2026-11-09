# DQ-1 research dive: creative orthogonal approaches (brief, 2026-10-31)

**Decision (the user, 2026-10-31).** bb's plan review (REVIEW_PLAN_DQ1.md, md5 1edd7c26) proved a Kronecker–Hurwitz lemma: Λ(f_N)
is invariant under every prime twist, so it carries no RH information. That is LY-1's obstruction again.

The user chose to keep DQ-1 open and to conduct a deep research dive into creative orthogonal approaches. This dive is
literature-first and idea-generation. Every idea must pass the FILTER below on paper before anything is computed.
conjecture1_proved = False. This is not progress on RH unless a gate says so.

## The FILTER (every candidate is scored against every line, with the failing line named)
- **F1, Kronecker–Hurwitz / twist-invariance** (bb's lemma; LY-1 item 3; KT40).
  - Any real-rootedness, Lee–Yang or FQ property of a function whose frequencies are log n, or that lives on the Bohr torus, is
    invariant under prime twists and therefore carries no RH information.
  - A candidate must name exactly what breaks translation-invariance on the Bohr torus. Example: a nonlinear phase such as the
    Riemann–Siegel θ(t), or the archimedean place.
- **F2, F0 / KT38:** ζ is not a Fourier quasicrystal even under RH; the prime-side mass on [−R, R] is ~4e^{R/2}. Any FQ or
  crystalline framework applied to ζ names the hypothesis it uses, and checks it against F0.
- **F3, KT39 circularity:** a "FQ / Lee–Yang ⇒ real zeros" converse uses an input object defined without RH, and visibly breaks on
  DH's explicit formula.
- **F4, LY-1 heat:** heat on the Bohr torus is a Curie–Weiss coupling with no feature at Λ. Is heat being used only that way?
- **F5, QC-1:** truncations are not Lee–Yang before heat (Montgomery). The Euler-product step is RH-blind (it carries only Re s > 1).
- **F6, the CORE closure rule:** the candidate fails on each zoo fake (DH, EP5/EPQ2, TW, G, N8/ζ_A, BDR-deletion, PT2) at exactly the
  axiom that fake breaks. Twist control: L(s, χ₅).
- **F7, no collapse (KT1):** not RH restated; the sign is not established by passing through RH.
- **F8, Alternative Hypothesis:** no correlation-statistics-only input can exclude AH.
- **F9, E3 (closure-shape round, 10-11):** heat-flow diffraction was NEGATIVE (universal log-gas phonon damping). There is a Burgers
  identity ∂_t S = (u²/4)S − (u/4)(S*S) with no sign.

Source of truth for these lines: CORE.md, KT_INDEX.md, ly1/gates/gate0.md, wall6/gates/gate0.md, qc1/, dq1/REVIEW_PLAN_DQ1.md.
Read the relevant ones before scoring.

## Directions (one agent each)
- **R1. Chirped quasicrystals: the archimedean phase.** Hardy's Z(t) and its Riemann–Siegel approximation
  2Σ_{n≤√(t/2π)} n^{−1/2} cos(θ(t) − t log n) have a nonlinear phase θ(t). Does that phase defeat F1? Translates no longer
  approximate twists, and the number of terms grows with t.
  - Literature: crystalline or FQ theory for non-stationary exponential sums or polynomial phases; Gonek and Gonek–Hughes–Keating
    hybrid models; chirped or "time-frequency" quasicrystals; real-rootedness of Riemann–Siegel-type sums; any heat or de Bruijn
    flow adapted to a chirp.
  - Deliverable: candidates scored on F1–F9.
- **R2. Dyson's programme in the right class: crystalline measures with growth.** Survey 2015–2026 work on crystalline and Fourier
  quasicrystal measures: Meyer; Lev–Olevskii; Olevskii–Ulanovskii; Kurasov–Sarnak; Alon–Cohen–Vinzant; Favorov;
  Kolountzakis–Lev; Guinand's explicit-formula measures; Dyson's original remarks.
  - The question: is there a classification theorem that allows exponential spectral growth, the class ζ's explicit-formula pair
    lives in?
  - Also: what would it imply? Is it circular (F3)? Is ζ's pair the unique member with some property that DH lacks?
- **R3. Zero dynamics under the heat flow as a Dyson/Calogero system.** The zeros of H_t move under a Calogero-type ODE
  (Csordas–Smith–Varga; Rodgers–Tao).
  - Literature: integrability, Lax pairs, Dyson Brownian motion analogues, rigidity or uniqueness of the backward flow, and
    "quasicrystal at t > Λ" in a generalized sense (H_t has no explicit formula for t > 0).
  - The question: is there an invariant or monotone quantity along the flow that is ζ-specific (fails on DH's heat flow) and not
    F9's no-sign Burgers identity?
- **R4. Non-translation-invariant positivity: the archimedean place.** LY-1 found that the positivity must be non-translation-
  invariant on the Bohr torus.
  - Survey: Connes–Consani (prolate operator, semilocal trace formula, 2021–2026); Burnol; Sonin spaces; Weil positivity with heat
    regularization; de Branges spaces; any route where the archimedean factor enters non-trivially.
  - The question: which, if any, combines with the paper's de Bruijn strip-contraction machinery, and passes F1–F9 on paper?

## Rules for every agent
- **Literature:** read at source wherever possible (the alphaXiv tools are available). Mark each cited claim CITED-READ (read
  this session, with page or section) or FROM MEMORY. Nothing FROM MEMORY may be load-bearing.
- **Computation:** small and local only: Python/mpmath, under 2 CPU cores and under 30 minutes. The REC-1 sieve holds 8 cores. No
  Lean or lake, and no external code run (read only).
- **Output:** dq1/R<k>/memo.md, containing:
  - (i) a literature map with sources;
  - (ii) 2–5 concrete candidates, each with an exact statement, how it uses or relates to the de Bruijn strip-contraction machinery,
    a FILTER score per line with the failing line named, and an honest probability;
  - (iii) the single most promising candidate and the cheapest falsifier for it;
  - (iv) what is NOT new.
- **Honesty:** never call anything progress on RH. Say plainly if a direction is dead.

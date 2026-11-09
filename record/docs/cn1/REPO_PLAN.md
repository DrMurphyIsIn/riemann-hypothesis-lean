# CN-1 repository plan (lead, 2026-10-21; DRAFT for the user)

The user (2026-10-21): "We should plan on a new Github repository to house our work and solution as Tao's post lays out as part of
the challenge. As we did with Brualdi–Goldwasser this new repo should contain a vendored copy of Telperion."
Tao's post asks for submissions as blog comments or links to GitHub repositories.

## Name and owner (the user's choice)
- Proposed: `DrMurphyIsIn/class-number-one`. Alternatives: `tenth-discriminant`, `heegner-free-class-number-one`.
- **Visibility.** Create it PRIVATE now and work in it. Make it public only on the user's explicit go: after KT-CN1 v2 is met and
  after the user has contacted Tao, if that is the order the user wants. Arda's rule applies: nothing public without the user's word.

## Layout (mirrors [local path])
```
README.md            the story, in plain verbose prose (feedback: docs tell the story): the challenge, the six-step argument,
                     what is kernel-checked, the trust base (statement + Mathlib defs + kernels + 3 axioms), what is NOT claimed,
                     credits (N1), and how to reproduce
LICENSE              Apache-2.0 (the mathematics, Lean, generators, frozen certificates)
LICENSING.md         split model, copied from BG: everything outside telperion/ Apache-2.0 / CC-BY-4.0; telperion/ BSL 1.1
NOTICE.md            third-party: openai/math (Apache-2.0; the 7/8 quasi-RH, used as a lake dependency, not vendored);
                     Mathlib (Apache-2.0); credits for the mathematical route (Chowla–Selberg; Rabinowitsch; the thread's
                     contributors, checked at source)
CITATION.cff, .zenodo.json   (Zenodo only on the user's go)
CONTRIBUTING.md      mathematics CLA-free; engine contributions need telperion/CLA.md
formalization/       Lean project pinned to Lean v4.34.1 / Mathlib d13f23b, with openai/math as a pinned lake dependency
  ClassNumberOne/    one module per human step (PLAN §0a P2): Statement, Positivity (F1), Epstein (F2), ChowlaSelberg (F3),
                     Numerics (F4), Finite (F5), Main
  comparator/        the challenge file (Mathlib-only statement), config with nanoda on, a negative-control challenge
  AxiomGuard.lean    #print axioms gate: only propext, Classical.choice, Quot.sound
certificates/        Telperion generators: interval enclosures for ζ(7/4), ζ(3/4), ζ(7/8) and the Γ-ratio; split-prime
                     witnesses; frozen outputs and telperion.toml
computations/        Arb / mpmath checks (cs_threshold.py, arb_threshold.py), with stated precision and what they do not prove
notes/               the human-readable proof (the hour-long read, P2) and the provenance and audit record (bb's reviews,
                     summarised)
telperion/           vendored engine snapshot (BSL 1.1), synced from Arda origin/main at a pinned commit, with private-project
                     references scrubbed in comments only; no code changed, as for BG's vendoring note
.github/workflows/   lean.yml (build plus axiom guard), comparator.yml (nanoda on; the tampered challenge must be rejected),
                     certificates.yml (regenerate and diff the frozen outputs), telperion.yml (the engine tests)
```

## Open questions for the user
1. The repository name.
2. Create it now as private? It needs `gh repo create --private`; `gh` is logged in as DrMurphyIsIn with repo/workflow scopes.
3. The order of going public versus writing to Tao.
4. Mention of the BG precedent: only the arc, until Pant answers (PLAN P5).

## Notes
- **openai/math as a dependency, not vendored.** It is Apache-2.0 and about 556k lines; a pinned lake dependency keeps the repo
  small. Its local dependency patches (materialize.sh) need handling in CI. Check in F0 whether a plain lake dependency works.
- **The Telperion snapshot comes from Arda origin/main**, not from [Arda checkout] (another session's branch). Use `git archive` from a
  fresh fetch, and record the commit.
- **CI runners.** BG uses the self-hosted runner for heavy Lean. The OAI closure (about 3,000 modules) is heavy: plan a cache, and
  heavy jobs on the self-hosted runner.

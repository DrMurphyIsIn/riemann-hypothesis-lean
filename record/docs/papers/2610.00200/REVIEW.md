# Review: Cureton–Thorner, "A quasi-Riemann hypothesis for Dedekind zeta functions" (hexagon:2610.00200v1, 2026-10-12)

## Claim
- **Theorem 1.1.** For every number field K, zeta_K(s) ≠ 0 for Re s > 1 - 1/6000 (= 5999/6000).
- **Corollary 1.2.** The same holds for every finite-order Hecke L-function over K.
- **Lean.** Formalised with AxiomProver at github.com/AxiomMath/DedekindZetaZeroFree (Apache-2.0, created
  2026-10-12, Lean v4.35.0-rc3, Mathlib + TauCeti + a vendored class-field-theory library).
- **Comparator.** The repository ships a Comparator config with the standard three axioms, and the paper
  reports a successful Comparator run. We have NOT replayed it.

## Formal statement (Challenge/DedekindZetaChallenge.lean, verbatim)
    theorem main (K : Type) [Field K] [NumberField K] : ∃ f : ℂ → ℂ, DifferentiableOn ℂ f ({1}ᶜ : Set ℂ) ∧
      (∀ s, 1 < s.re → f s = NumberField.dedekindZeta K s) ∧
      ∀ s, (5999 : ℝ) / 6000 < s.re → s ≠ 1 → f s ≠ 0
This is existential because Mathlib's dedekindZeta is the L-series, meaningful for Re s > 1. Uniqueness of
continuation on C \ {1} makes it the honest statement. Using it with Mathlib's riemannZeta (K = Q) would need
a bridge lemma: uniqueness plus dedekindZeta Q = riemannZeta on Re s > 1.

## Method
- It follows OpenAI's primitive-root paper (hexagon ref [30]), whose cyclotomic Hecke result had
  1 - 10^-6.
- Cubic rank-two Kazhdan–Patterson metaplectic theta summation over F = K(mu_12), a quadratic large sieve,
  and Poisson summation give a reciprocal Hecke L-function. Abelian descent then gives arbitrary K.
- Saving: 7/15 - 933/2000 = 1/6000.
- The paper does NOT use OpenAI's refinements to 11/12 or 7/8 (extra prime averages, sextic
  character-dependent moments), because those don't extend easily to general fields.

## Relevance to our RH work
- **Lambda for zeta: no help.** For K = Q, 5999/6000 is far weaker than OpenAI's 7/8 and Liu's 0.874957. Our
  kernel-checked Lambda <= 9/32 and Lambda <= 0.2811856 are unaffected.
- **Dedekind/Hecke de Bruijn–Newman: marginal.** Through a Dedekind analogue of our dbn converter it would give
  Lambda_K <= 2(1/2 - 1/6000)^2 ≈ 0.49967, against the trivial 1/2. That is a gain of about 3.3e-4 (corrected
  2026-10-12; first draft said 0.49933 and 1.7e-4, an arithmetic slip caught by e9), and it
  first needs a dbn framework for xi_K (Gamma factors with r2 > 0). Not worth it on its own merits.
- **Weil positivity (HODGE-1), the Hodge-index question and the local Lefschetz lemma: none.** It is a
  zero-free half-plane far from the critical line, by the same theta-plus-large-sieve architecture whose
  limits our sextic ledger mapped. It carries no positivity content.
- **Lower bound (e9's note).** zeta_K lies in the Selberg class S^#, so our selberg_newman_sharp (PR #682) gives
  Lambda_K >= 0 for every K once zeta_K is instantiated in Lean.
- **Watcher gap (e9's note).** hexagonmath.org is not a watched source, which is why this paper was missed.
- **Sextic ledger: a consistent data point.** The cubic-only method costs exactly the refinements that took
  OpenAI from 11/12 to 7/8, and in the general-field setting it yields only a 1/6000 saving.
- **Infrastructure: modest value.**
  - A replay with our Comparator pipeline (nanoda + Lean kernel) would be an independent check, in the
    pattern of the OpenAI and Liu replays.
  - The repository formalises a cubic Kazhdan–Patterson metaplectic theory over number fields containing
    mu_12. That is a potentially reusable Lean library.
  - Cost: a new toolchain pin (v4.35.0-rc3), TauCeti, and a vendored CFT library. Expect a build of OpenAI
    size or larger.
  - The licence is Apache-2.0.

## Verdict
It does not move our RH work. It is a genuine generalisation (uniform over all number fields), but weaker for
zeta itself, and it has no positivity content. The only actionable use is an optional independent Comparator
replay. conjecture1_proved = False.

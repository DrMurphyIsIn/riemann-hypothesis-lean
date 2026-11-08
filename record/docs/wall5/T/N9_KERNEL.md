# N9 kernel check: the elementary summability core of Lemma N9.1

This is WALL-5 item 3 ("support Telperion"). All of it is AI work: the Lean was written by the telperion-lean-n9 agent (a separate subagent of the lead session e4, not wall3-T-telperion) for lead e4,
and the auditor is bb, reached through the lead. conjecture1_proved = False. This is not progress on
RH. It kernel-checks the trivial, elementary steps of Lemma N9.1 (wall5/LEAD_NOTES.md §N9 and bb's in-session
analysis), and nothing more.

## Where it lives and how it was checked

The file is `wall3/T/lean/N9Lemmas.lean`. It is about 210 lines, imports Mathlib, and ends with
`#print axioms` on every theorem.

One environment note matters here. The lead's brief said the `wall3/T/lean` project already had a built Mathlib. It
does not: its `lake-manifest.json` has `"packages": []`, there is no `.lake` directory, and FFFake.lean is core Lean
only. Rather than download Mathlib (disk is at 82%), I checked the file against an existing built Mathlib on the
**same toolchain** (leanprover/lean4:v4.32.0), the brualdi-goldwasser formalization project, by running `lake env
lean` from that directory. That command only typechecks a single file and writes no build artefacts, so nothing in
that project was modified. The exact invocation was:

```
cd [local path] && \
  ARDA_LEAN_SLOTS=1 leanlock lake env lean wall3/T/lean/N9Lemmas.lean
```

The log is `wall3/T/lean/n9_run2.log`. The run exited 0 with no errors and no warnings. A grep finds no
`sorry`, `admit` or `axiom` declaration in the file. The first run (n9_run1) had three proof errors, all in tactic
details (an rpow rewrite, a cast at ν = 0, and a match that didn't reduce). They were fixed without changing any
statement.

`#print axioms` reports exactly `[propext, Classical.choice, Quot.sound]` for all 16 theorems:
amgm_core, summable_rpow_comp, N91b, N91b_nat, N91c, N91c_nat, N91b_contra, N91c_contra, N91b_contra_nat,
N91c_contra_nat, norm_natCast_cpow_neg_le, lemma_a, lemma_a_nat, twCoeff_mul_one_sub_X, tw_local_coeffs,
tw_coeff_nonneg.

## How the statements are indexed

Most statements come in two forms. The general form is over an arbitrary index type ι with a map ν : ι → ℕ. Each
statement says which conditions it needs on ν: ν i ≥ 1, and ν injective wherever a p-series comparison is used. So
taking ι = primes with ν p = p, or ι = prime powers with ν(p,k) = p^k (which is injective), gives the version the
notes actually use, with prime powers included. A subset S ⊆ ℕ is ι = S with ν the inclusion. The `_nat` form is
the plain statement over all n : ℕ, including the n = 0 term, which is dealt with by shifting the index by one. The
weights are written as Mathlib real powers `(ν i : ℝ) ^ (−β)`.

## The statements, in plain English, mapped to N9

**amgm_core** (the engine behind N9.1(b)). Let a be positive weights on ι and e real. If Σ |e i|² a_i^(−2σ) and
Σ a_i^(2σ−2β) both converge, then Σ |e i| a_i^(−β) converges. The proof is the AM-GM bound
|e|a^(−β) = (|e|a^(−σ))·a^(σ−β) ≤ ½(|e|²a^(−2σ) + a^(2σ−2β)), followed by comparison. This is the termwise version
of the Cauchy–Schwarz step in N9.1(b), and it gives the same threshold.

**summable_rpow_comp.** If ν is injective and t > 1, then Σ ν(i)^(−t) converges. This follows from Mathlib's
`Real.summable_nat_rpow` restricted along ν.

**N91b / N91b_nat: N9.1(b), real weights.** Take e real and σ < β − 1/2, with ν injective and ν ≥ 1 in the general
form. If Σ |e|² ν^(−2σ) < ∞, then Σ |e| ν^(−β) < ∞.

**N91c / N91c_nat: N9.1(c), integer weights.** Take e integer-valued and 2σ ≤ β, with ν ≥ 1 in the general form
(injectivity is not needed). If Σ |e|² ν^(−2σ) < ∞, then Σ |e| ν^(−β) < ∞. The proof uses |e| ≤ |e|² on ℤ and
ν^(−β) ≤ ν^(−2σ) for ν ≥ 1. The integer-valued hypothesis is the condition bb flagged: it needs e_{p^k} = m_p − 1 ∈ ℤ
for every k.

**N91b_contra (+ _nat): the packaging used in N9.1(b).** If Σ |e| ν^(−β') diverges for every β' < β0, then
Σ |e|² ν^(−2σ) diverges for every σ < β0 − 1/2. The proof picks β' = (σ + 1/2 + β0)/2.

**N91c_contra (+ _nat): the packaging used in N9.1(c).** For integer e: if Σ |e| ν^(−β') diverges for every
β' < β0, then Σ |e|² ν^(−2σ) diverges for every σ < β0/2. The proof picks β' = (2σ + β0)/2.

**norm_natCast_cpow_neg_le.** For every natural number n and complex s, ‖n^(−s)‖ ≤ n^(−Re s). This is an equality
for n ≥ 1. It is stated as an inequality only because of Lean's conventions for 0^x.

**lemma_a / lemma_a_nat: the trivial core of Lemma (a), i.e. track B's Lemma 1.** Take complex coefficients e on ι
and a fixed s ∈ ℂ. If Σ ‖e i‖ ν(i)^(−Re s) converges, then the series L(s) = Σ e i ν(i)^(−s) converges absolutely
(and so converges), and G(s) = exp(Σ' e i ν(i)^(−s)) ≠ 0. To get log G, take ι = prime powers, ν(p,k) = p^k and
coefficient e_{p^k}/k. Since |e/k| ≤ |e|, the hypothesis Σ|e|p^(−kβ) < ∞ implies the one used here (the theorem
takes the hypothesis on the coefficient actually used). Read this way, it says that an absolutely convergent
Euler-type perturbation cannot vanish at s.

**twCoeff_mul_one_sub_X** (optional item, generic). In any commutative ring, the power series with coefficients
1, 1 − a, 1 − a + b, 1 − a + b, … times (1 − X) equals 1 − aX + bX².

**tw_local_coeffs** (optional item, the TW local coefficients). For α ∈ ℂ, in ℂ⟦X⟧,
(1 − αX)(1 − ᾱX) = (1 − X) · Σ c_k X^k, with c_0 = 1, c_1 = 1 − 2 Re α, and c_k = |1 − α|² for every k ≥ 2. In
other words, these are the coefficients of (1 − αz)(1 − ᾱz)/(1 − z). **tw_coeff_nonneg** records that
|1 − α|² ≥ 0, so c_k ≥ 0 for k ≥ 2. This is the algebraic identity behind the counting fact S relies on. The count
itself (the 1170) is not formalized.

## What is NOT formalized

- **The analytic content of Lemma (a).** This covers holomorphy of G near ρ0, the factorization ζ_P = ζ·G, and the
  conclusion ζ_P(ρ0) ≠ 0 when ζ(ρ0) ≠ 0. lemma_a is pointwise in s: convergence at a single s, and exp ≠ 0. It says
  nothing about uniform convergence on a neighbourhood or about holomorphy.
- **The identification Λ_P = wΛ ⇒ log G = Σ e p^{−ks}/k**, and the Beurling setup generally.
- **The partial-summation / growth step in bb's repair:** that partial sums reach P^{β'−β''−o(1)} along a
  subsequence, and that V_P(σ) ≥ P^δ infinitely often. Only the qualitative divergence statements are checked.
- **The heuristic step, in any form:** V(σ) = ∞ (or V_P ≥ P^δ) ⇒ θ_2 ≥ σ. bb found the original form false and
  repaired it, but the repaired form is still heuristic. This also excludes the consequences β0 ≤ θ_2 + 1/2 (real)
  and β0 ≤ 2θ_2 (integer), the TW equality case, and the correlation issue between ζ and G.
- **The TWI alteration-probability estimate** E V(σ) ≍ Σ p^{β0−1−2σ}, and the literature claims.
- **The counting fact behind S's 1170.** Only the coefficient identity behind it is checked.

## Hypotheses relative to the brief

No statement was weakened. The ways the formal versions differ from the brief:

- The general-index (b) and its contrapositive assume ν is injective and ν ≥ 1. Both hold for primes and for prime
  powers.
- (c) assumes ν ≥ 1 only.
- The ℕ versions need no extra hypotheses.
- For (a), the brief's |e n| becomes ‖e n‖ with e complex, which is a generalization of the real case.

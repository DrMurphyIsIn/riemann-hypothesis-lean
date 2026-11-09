# LY-1: Lee-Yang on the prime torus, the scaling direction coupled to the primes (2026-10-13)

## Aim
Combine the Dyson quasicrystal angle with the missing-surface question. The operator thinks this may be the key, so we
chase it hard. Others' failures are evidence of difficulty, not impossibility. Ambition in the attempt, honesty in
the report. conjecture1_proved = False.

## The structure (team lead's derivation; agents must re-verify every line)
1. **Bohr lift.** A Dirichlet series Σ a_n n^{-s} lifts to F(z) = Σ a_n n^{-1/2} z^{α(n)}, one variable z_p per prime
   (α(n) = exponent vector of n). Put s = 1/2 + ix and z_p = p^{-ix}. Then |z_p| = p^{Im x}, so:
   - Im x < 0 ⇔ every |z_p| < 1 ⇔ Re s > 1/2 (the open polydisc);
   - Im x > 0 ⇔ the exterior;
   - the critical line ⇔ the torus.
   The line direction (log p)_p is all-positive.
2. **Lee-Yang / Alon-Cohen-Vinzant / Kurasov-Sarnak.** A polynomial with no zeros in D^n ∪ E^n (E the exterior of
   the closed disc), restricted to a positive-direction line x ↦ (e^{iℓ_j x}), has only real zeros. ACV: every
   real-rooted exponential polynomial arises this way.
3. **Functional equation = self-inversive reflection.** x ↦ x̄ ⇔ z ↦ 1/z̄. The archimedean factor enters as a phase:
   ζ_N(s) = A_N(s) + χ(s) A_N^*(s) (Gonek-Montgomery truncations, VERIFY the paper), with |χ(1/2+ix)| = 1 on the line.
   Off the line, |e^{-2iθ(x)}| ≈ (Re x / 2π)^{Im x}. So the archimedean place acts as one more torus coordinate, a
   "prime" of size about t/2π: a height-dependent coordinate coupled to all the primes.
4. **Correction (lead, 2026-10-13).** Universality does NOT give torus zeros off the line: wherever the multivariate
   Euler product converges it is non-vanishing. The obstacle is that ξ is not a function on the prime torus; its
   strip zeros arise only through continuation, which the archimedean factor supplies.
5. **Newman lineage.** The de Bruijn-Newman constant comes from Newman's Lee-Yang characterization (C. M. Newman 1976,
   "Fourier transforms with only real zeros"). The heat flow e^{tu²} on Φ is a ferromagnetic self-coupling, so our
   kernel-checked Λ ≤ 0.2811857 says "Lee-Yang at coupling 0.28". Knauf's number-theoretic spin chain is a proved
   ferromagnetic system with a ζ-ratio partition function (VERIFY).
6. **The regime caveat.** A truncation tracks ζ only near N ≈ √(t/2π) (approximate functional equation). Every
   finite-N finding must be tested in that regime; the N → ∞ limit is where RH lives.

## Phase 0: two agents in parallel, no Lean
- **A `ly-literature`.** Sourced map, with arXiv/DOI and theorem numbers, UNVERIFIED where not read in full. Cover:
  - Newman 1976 and the Lee-Yang class, including whether Newman posed "is Φ a Lee-Yang/ferromagnetic limit";
  - Knauf's spin chain, Contucci-Knauf, Fiala-Kleban-Özlük: what is proved about ferromagnetism and Lee-Yang/Fisher
    zeros versus RH;
  - Bost-Connes and Lee-Yang;
  - Alon-Cohen-Vinzant 2024, Kurasov-Sarnak 2020, Olevskii-Ulanovskii: any infinitely-many-frequency extension;
  - multivariate stability (Borcea-Brändén, Pólya-Schur) for infinitely many variables and stable Dirichlet series;
  - the Bohr lift and Hedenmalm-Lindqvist-Seip;
  - Gonek-Montgomery's approximations, their Hermite-Biehler mechanism and what they prove;
  - Lagarias's de Branges/Hermite-Biehler work on ξ;
  - the relation to our gate 5 (innerness) and the d-ladder.
  Output A/map.md: what is proved, what is open, and the exact untested questions.
- **B `ly-torus`.** Computation.
  - (i) For ζ's lift A_N(z) = Σ_{n≤N} n^{-1/2} z^{α(n)}, in π(N) variables, test the multivariate Hermite-Biehler /
    Lee-Yang inequality on the WHOLE polydisc, not only the line, including the archimedean coordinate as in (3).
    Find where it holds and where it first fails, versus N and the height window, especially N ≈ √(t/2π).
  - (ii) The same for Davenport-Heilbronn's lift (its coefficients lift but do not factor) and for random
    non-multiplicative controls. Does the Euler product's product structure make the difference?
  - (iii) The function-field control: one-variable P_C(u) with Schur-Cohn / Hermite-Biehler ⇔ RH, using e9's curves
    and fakes.
  - (iv) If time permits, the heat parameter: does adding the e^{tu²} coupling extend the inequality's validity, and
    is there a t-threshold tied to Λ?
  Output B/torus.md, scripts and outputs.

### Gate 0 (gates/gate0.md)
- **GO** if a torus-wide (or near-torus-wide) Lee-Yang / Hermite-Biehler property holds for ζ's lifts in the
  approximation regime and fails for DH and random controls, and the literature has not already settled it.
- **Otherwise**, record exactly where it breaks.

## Rules
- No Lean, no git. Write only under ly1/.
- Pin BLAS threads; use mpmath where needed.
- Label every claim PROVED / COMPUTED / CITED / CONJECTURED.
- A reformulation of RH is never progress.

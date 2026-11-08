# DQ-1: heat-flowed Dyson quasicrystals (PLAN v1, 2026-10-31)

Status: PLAN ONLY. Nothing runs until KT-DQ1 is reviewed by bb and approved by the user. Owner: lead. conjecture1_proved = False.
This round will not prove RH. Its realistic outputs are a computed object, a small theorem, and a reusable Lean extension, or a
recorded NO.

## 0. Why revisit, and why this object

The user asked (2026-10-31) to revisit the Dyson quasicrystal route using the concepts in the new paper (Λ_χ ≤ 9/32, Zenodo
10.5281/zenodo.23840082). That paper's machinery is:
- de Bruijn's strip-contraction theorem for a general class of even kernels (formalized: zeros in |Im z| ≤ D give Λ ≤ D²/2);
- the theta/Mellin bridge to Mathlib's completed L-function;
- Gauss's sign theorem, used for evenness of the kernel.

Three earlier rounds closed NO on quasicrystal ideas. Their obstructions stand and are not touched by that machinery:
- **WALL-6:** F0. ζ is not a Fourier quasicrystal (FQ) even under RH: the prime-side mass on [−R, R] is ~4e^{R/2} (KT38). The
  Lee–Yang/FQ converse is circular, or must break visibly on DH (KT39).
- **LY-1:** torus-wide positivity is invariant under prime twists z_p → e^{iθ}z_p, so it is not ζ-specific. Heat on the Bohr torus
  is a Curie–Weiss coupling with no feature at Λ.
- **QC-1:** truncations are not Lee–Yang (Montgomery: partial sums have zeros with Re s > 1). Euler products are Lee–Yang only on
  Re s = 0, and the product step is RH-blind.

Run directly against ζ, the paper's machinery would repeat LY-1. The one object none of those rounds studied:
- **Real-rooted exponential polynomials are exactly the positive FQs** (Kurasov–Sarnak; Olevskii–Ulanovskii; to be read at
  source).
- **Heat flow makes any finite even exponential sum real-rooted for large t.** For f(z) = Σ_k a_k cos(λ_k z), the de Bruijn flow
  gives f_t(z) = Σ_k a_k e^{tλ_k²} cos(λ_k z), and the top frequency dominates.
- **So each finite model f has its own de Bruijn–Newman constant Λ(f)** = inf{t : f_t real-rooted}. At t ≥ Λ(f), the zero set of
  f_t is a genuine positive FQ.

**The question.** For ζ-specific finite models f_N (built from n ≤ N or p ≤ y), how does Λ(f_N) behave as N → ∞? Does it relate
to Λ(ζ) ∈ [0, 0.2] in a way the zoo fakes do not share?

Expected answer: it does not. Λ(f_N) likely grows with N, driven by the Montgomery-type bad zeros of truncations, and DH-type
models behave the same. That is the early falsifier, H0, and it comes first.

## 1. Outputs aimed at

1. **The object, computed (H0):** certified Λ(f_N) for ζ's models and the zoo-fake models, with growth rates.
2. **A small theorem (H1):** the heat-flowed model at t ≥ Λ(f_N) is a positive FQ, with an explicit Gaussian-reweighted Bragg
   spectrum. Plus a precise statement of why the N → ∞ limit cannot be an FQ, from F0 (the reweighting does not change the growth
   class), or a counterexample to that.
3. **A reusable formal piece (H2):** de Bruijn's theorem extended in Lean from decaying kernels to finite point-mass kernels
   (exponential polynomials), with Λ(f) < ∞ for every finite even exponential sum with a nonzero top coefficient.
4. **A gate verdict** against KT-DQ1 and the CORE closure rule.

## 2. Tracks

### H0 (first; the falsifier). Certified Λ(f_N) for models and controls
- **Models** (all even in z, s = 1/2 + iz):
  - (a) f_N^ζ(z) = Σ_{n≤N} n^{−1/2} cos(z log n);
  - (b) prime-power version: Λ(n)-weighted, n ≤ N;
  - (c) LY-1's Euler model, with only its exponential-polynomial part (E_X on the line, symmetrised);
  - (d) QC-1's box models, restricted to the Kronecker line.
- **Controls:** the same constructions from
  - Davenport–Heilbronn's coefficients (FE, no Euler product);
  - EP5;
  - the G calibrator (single pole + Ramanujan);
  - L(s, χ₅), the twist control.
- **Method:** for each N on a ladder (10, 30, 100, 300, 1000, …):
  - certify the zeros of f_{N,t} in a box with Arb (argument principle plus a sign count on the real line);
  - bracket Λ(f_N) by bisection in t, with certified real-rootedness at the upper end and a certified non-real zero at the lower
    end, as in W1's cert_all.py.
- **Early falsifier (stop rule):** the round closes NO if either holds:
  - Λ(f_N^ζ) is unbounded and grows like the controls' (the same growth law within error);
  - the controls are indistinguishable from ζ at every N.
- **Controls first:** reproduce at least one known closed-form case, cos(z) + a·cos(2z), against its exact real-rootedness
  threshold.

### H1 (after H0, only if H0 does not stop). Theory
- **(a) Prove:** f_{N,t} real-rooted implies its zero measure is a positive FQ. Write its Fourier side explicitly: Bragg peaks at
  the frequency differences, with weights reweighted by e^{t(λ_j² + λ_k²)}. Read Kurasov–Sarnak and Olevskii–Ulanovskii at source.
- **(b) The limit:** does any normalisation of f_{N,Λ(f_N)} converge, and to what? Check against F0/KT38: the Gaussian factor
  e^{tu²} changes the weights but not the e^{R/2} growth of the prime side. Prove that, or find the escape. Any escape goes to
  KT39.
- **(c) ζ-specificity:** name the input that separates ζ's models from DH/EP5/G at the level of Λ(f_N), if H0 shows one.
  Otherwise record "not ζ-specific".

### H2 (independent; can run in parallel with H0). Formal
- Extend the dbn island's generic de Bruijn theorem (the paper's GenDeBruijn / DecayKernel layer) to finite point-mass kernels.
- Prove in Lean: Λ(f) < ∞ for every even exponential polynomial with a nonzero top coefficient, by Rouché-style dominance of the
  top frequency.
- Lean only via leanlock; no lake update; no shared packagesDir; Comparator-checked before any claim.

### S. Synthesis and gate (lead)
- Score DQ-1 against KT-DQ1 and the closure rule. Record the computed Λ(f_N) table, and the theorem(s), as outputs whatever the
  verdict.

## 3. KT-DQ1 v1 (DRAFT, for bb's review)

A candidate DQ-1 mechanism "passes" only if all of 0–8 hold. KT73 (KT-SYN) applies by reference.
0. **Statement:** the claim is stated exactly, with the model class, the limit taken, and what is inferred about ζ.
1. **Labels:** every step is PROVED or CITED-READ (read at source this round). Nothing rests on memory.
2. **Calibration (CORE closure rule):** run on each zoo fake (DH, EP5/EPQ2, TW, G, N8/ζ_A, BDR-deletion, PT2), it FAILS at exactly
   the axiom that fake breaks, with the step named. Run on L(s, χ₅), it behaves as ζ does (twist control).
3. **F0 / KT38:** any FQ or crystalline step applied to ζ, or to a limit of ζ's models, names the FQ hypothesis it uses and checks
   it against F0. A heat-reweighted version must show the growth class actually changes.
4. **KT39, no circular converse:** any "FQ / real-rooted ⇒ ζ's zeros real" step uses an input object defined without RH, and
   visibly breaks on DH's explicit formula.
5. **LY-1 consistency:**
   - the step is not invariant under prime twists, or explains why twist-invariance does not kill it;
   - heat flow is not used as a coupling whose only effect is Curie–Weiss.
6. **QC-1 consistency:** it does not rely on a truncation being Lee–Yang before heat (Montgomery), or on the Euler-product step
   carrying RH information.
7. **No collapse (KT1, KT39):** it is not RH restated. In particular, "Λ(f_N) → Λ(ζ) and Λ(ζ) ≤ 0" is RH, and does not count.
8. **Independent check and governance:** bb checks it independently. It is not called progress on RH, and nothing leaves the team
   without the user's word.

**Stop rule:** the round stops when H0 has its table (or the falsifier fires), H1(b) has a proof or a counterexample, and H2 is
done or blocked. It stops earlier at any claimed candidate, which goes to the user first.

## 4. Verification
- H0 numbers count only after the closed-form control passes, and every bracket is Arb-certified on both sides.
- bb re-runs H0's certificates with independent code.
- H1 statements are checked against the sources, read at source.
- H2 is Comparator-checked, with the standard three axioms.

## 5. Resources and constraints
- H0 runs at most 8 workers, with BLAS threads pinned to 1, Arb for every claim, and waiters polling DONE files (never pgrep).
- The REC-1 sieve currently holds 8 cores, so H0 shares the machine; it starts small.
- Lean only via `ARDA_LEAN_SLOTS=1 leanlock`.
- No pushes and no public posts.
- External code is read, never run.

# REVIEW_ELEM_KT6_W2: bb's KT-ELEM v1 item (6), part 2 (wave 2: E2, E3a, E3c, E4), 2026-10-22 07:42 EDT

This is an AI review by bb (the Riemann Auditor), under bb's own identity. It is NOT an operator read-back, and NOT the user's
read-back. conjecture1_proved = False; this is not RH work.

**Inputs.**
- **The interface is unchanged.** bb recomputed the md5s: Hypotheses 0c121288, Defs 576ea707, Glue 66f3d043, and the challenge
  c162eee6.
- **What bb read:** the four DONE files (E2, E3a, E3c, E4) in full, and the key statements and proofs named below, at their source.
- **The Lean** was compiled under leanlock in elem/lean, where every relevant .olean is newer than its source.
- **Evidence.** In [auditor's tree]/review_cn1/elem/wave2/, with md5s:

  | file | md5 |
  |---|---|
  | BBWave2Gate.lean | 1d9498e8 |
  | its output | eea33744 |
  | bb_wave2_audit.py | aa0fa26c |
  | its output | 97b681b0 |
  | the rendered audit script | d084d69a |
  | closure_wave2.txt (69,222 lines) | 5b120503 |

## Verdict: E2, E3a, E3c and E4 PASS. 7 of the 8 glue hypotheses are now proved, and everything delivered assembles. Only E3b (`DivisibilityBound`) is missing

## 1. Types: each theorem has EXACTLY its Hypotheses.lean type, and the delivered pieces assemble

**The type gates** (BBWave2Gate.lean, exit 0): `example : ELEM.SplitBound := ELEM.Count.splitBound`, and likewise for `AuxPrime`,
`Nonvanishing`, `SizeBound`, `Endpoint`, `LemmaTwoA` and `Sieve`. All seven elaborate.

**The conditional assembly**, kernel-checked by bb:

```lean
theorem bbConditional (h14 : ELEM.DivisibilityBound) : type_of% @CN1.classNumber_eq_one_iff.{0} :=
  @ELEM.classNumber_eq_one_iff_of_hyps ELEM.Primes.lemmaTwoA ELEM.Count.splitBound ELEM.Count.auxPrime
    ELEM.nonvanishing ELEM.Size.sizeBound h14 ELEM.Endpoint.endpoint ELEM.Sieve.sieve
```

- **It elaborates,** with axioms `[propext, Classical.choice, Quot.sound]`.
- **What it shows.** With every delivered track plugged in, the challenge statement follows from `DivisibilityBound` alone. E3b is
  the only piece left.

## 2. The closure audit, cache-independent: PASS

bb ran PR #764's reviewed tool (`telperion.closure_audit`, from 168f5d464) from its own script. It took the glue and the 10
delivered theorems as targets: the glue, lemmaTwoA/Theta/B, splitBound, auxPrime, nonvanishing, sizeBound, endpoint and sieve.
The full K-b deny-list was given as absent module prefixes: the seven Mathlib L-series and zeta modules, plus `OAI`,
`PrimeNumberTheoremAnd`, `RellichKondrachov`, `CN1.Epstein`, `CN1.ChowlaSelberg`, `CN1.Numerics` and `CN1.Assembly`.

- **Verdict PASS** (nonce-tagged, one verdict line).
- **The closure** has 69,222 constants, with recursors: Mathlib 60,915; Init 7,644; ELEM 362; Batteries 190; CN1 110; Aesop 1.
- **The closure's axioms are exactly [Classical.choice, Quot.sound, propext],** and they are CONSISTENT with the per-target
  `collectAxioms`.
- **ZERO constants from every deny-listed prefix,** and no `sorryAx`.
- **The constant name scan** (heegner, baker, stark, zagier, goldfeld, heilbronn, riemannzeta, zerofree, seven_eighths, siegel)
  finds 0 hits. bb left out "lfunction" because of E4's false positive; see §4.
- **The CN-1 constants in the closure** come only from CN1.Foundations.{Basic, Discr, Splitting} and
  CN1.Finite.{Params, Elementary, SplitPrime, Converse, Bridge}.
  - **CN1.Foundations.Character** (the Kronecker `DirichletCharacter`) is in the environment but contributes NOTHING to the
    closure. So KT (3)'s explicit allowance for DirichletCharacter constants is not even exercised.
  - **CN1.Finite.Witnesses** (CN-1's 190 witnesses) is unused too.

**A point for E6 and the write-up.**
- **The environment imports more than the closure uses.** The import graph contains Mathlib.NumberTheory.LSeries.RiemannZeta,
  RiemannZetaLogDeriv and the rest of Mathlib (8,530 modules), because the vendored CN-1 files `import Mathlib`. The tool's
  module-name scan lists those modules.
- **They contribute ZERO constants.** KT (3) is stated over constants of the closure, so it is satisfied.
- **But the claim must be worded accordingly.** It is "no L-function, zeta or zero-free constant in the proof's closure", not "no
  such module imported".
- If a cleaner story is wanted, the vendored CN-1 files' `import Mathlib` could be narrowed. That is optional and is not a KT
  item.

## 3. The four tracks, on the points the lead asked about

**E2: the lattice count, the Abel step and (8).**
- **(6) `card_split_le`.** #{split p ≤ t} ≤ π t/(2√q) + √t/√q, which is the companion's (6) with u = √q.
  - The lattice box takes rows b = i + 1 ≤ √(4t/q). Each row is an integer interval of real length `rowW` = √(4t − q b²), and the
    count uses length + 1 (`card_box_le`).
  - The rows sum to at most π t/√q + 2√t/√q, by `AntitoneOn.sum_le_integral` against ∫₀^{√(4t/q)} √(4t − q s²) ds = π·4t/(4√q) = π t/√q
    (`integral_sqrt_sub_mul_sq`, which is π A/(4√κ) with A = 4t and κ = q, through Mathlib's ∫√(1 − x²)).
  - So the π/4 route worked, and the 2¹⁷ fallback was not used.
- **The `rep` shortcut is used exactly as bb suggested.**
  - `exists_rep_pos` turns `AnalyticSetting.rep` into a representation with b ≥ 1. A negative b becomes (−a, −b); b = 0 would make
    p = a², impossible for a prime.
  - `two_mul_add_ne_zero` shows that 2a + b = 0 would force p = q·a², so q | p and p = q, which `IsSplit` excludes.
  - So (a, b) and (−a − b, b) are two distinct points in the box for each split p (`hfib`: fibre ≥ 2). No ideal theory is
    needed.
- **(7) `split_weight_le`.** For e ≤ a ≤ b it gives π/(4√q)·((log b)² − (log a)² + 2 log a) + 2(log a + 1)/(√q √a), which is the
  companion's interval-weight bound with Y = a and X = b. It holds for every real a ≥ e, a mild generalisation, and it drops the
  two nonpositive terms as the companion does.
- **(8) and Lemma 3** follow at Y = q/4, and at Y = q⁴, X = q⁵. Lemma 3 uses the source's constants 41/90 and 1/1000.

**E3a: the descent by R and the distinctness of the nodes.**
- **The descent is unnecessary as structured, and the proof is better for it.** `nonvanishing` reduces M mod R by `redHom :
  ℤ[ω] → 𝔽_R[ω]`, a FIELD because R is inert.
  - `map_redHom_M` shows the reduced matrix IS the abstract derivative matrix with w = x^R, using E0's `pow_char_eq_star`.
  - `derivMatrix_rows_linearIndependent` (char R, J ≤ R, R S ≤ n J, distinct nodes) gives independent rows over the field.
  - `exists_det_submatrix_ne_zero_of_map` then gives a nonzero minor of the reduced matrix, and so of M itself, because φ(det) =
    det(φ M).
  - No integer relation and no division by R is needed. This is equivalent to van Dijk's argument and shorter.
- **The nodes are distinct coordinatewise** (`redHom_node_injective`). The reduction of a + bω is (a mod R, b mod R), and the node
  coordinates run over 2A₀ + 1 ≤ R and 2B₀ + 1 ≤ R consecutive integers. Both follow from q ≥ 3 and R > q⁴. This needs less than
  the companion's 2T < R.
- **The minor.** f is produced injective, and the hypothesis asks only for a nonzero minor.
- **Premises.** `R ≤ q⁵` is unused, and so is all of `AnalyticSetting` except `large`. The theorem is the stated Prop, so this is
  not a weakening.

**E3c: the 6 log R/R Leibniz cost.**
- **The bound itself.** `norm_det_le_factorial_mul_prod` is the row-wise Leibniz bound over ℂ: ‖det A‖ ≤ (card n)! · ∏ᵢ bᵢ for
  ‖A i j‖ ≤ bᵢ. It is applied through an embedding `emb : ℤ[ω] → ℂ` with |emb z|² = N(z) (`norm_emb_sq`), so log Δ = 2 log‖emb
  D₀‖.
- **The constant.** `final_arith` is the bound's algebra written out. It takes:
  - log N! ≤ RS · log N, with log N ≤ 2 log R;
  - 2 Σ(r + s) ≤ RS(R + S);
  - J·48 ≤ R + 47;
  - log T = log 2 + ½ log R + ¼ log q.

  From these it derives exactly 9/16, 25/96, 25/24 and **6 log R/R**: 4 from N!, and 2 from the "+1" in J.
- **The node bound** comes from the norm form (|z|² ≤ (3/2)a² + (c + ½)b²), not from |ω| ≤ 3u/5, with the same T = 2√(R√q).
- **Δ = 0** is handled directly. Lean's log 0 = 0, and the right-hand side is positive.

**E4: the endpoint.**
- **Statement.** `endpoint` has the exact `Endpoint` type.
- **Monotonicity without derivatives.** It uses log t ≤ t − 1 at t = √q/181, with 181² = 32761 ≤ 2¹⁵ and 2 log 181 < 15 log 2.
- **Concavity** is replaced by an algebraic identity.
- **E ≤ 4/100** in place of 1/500. bb checked the final comparison: 121/18 + (25/24)(0.6931471808) + 1/25 = 7.4843 < (1783/2400)
  · 15 · 0.6931471803 = 7.7243, with 1783/2400 = 143/96 − 56/75. It closes with 0.24 to spare, consistent with E0's 7.84 against
  7.45 and with bb's own re-derivation.

## 4. Notes for E6 (non-blocking)

- **The name scan.** E4 is right that a plain substring "lfunction" matches Mathlib private names containing
  "SpecialFunctions". The KT (3) scan should match on name components, or strip `_private.<module>.0`, before deciding. bb's scan
  above omitted that one pattern; the module audit covers L-functions independently.
- **The environment versus the closure** (§2). State the result over the closure.
- **E3b remains.** `bbConditional` pins that it is the only missing hypothesis. E3b's review will check (14) against the
  Frobenius divisibility for every inert p ≤ R, p = 2 included, and against `LemmaTwoTheta` and `LemmaTwoB`.

## Record

- Wave 2 is SOUND:
  - E2's `splitBound` and `auxPrime`: the lattice count by the π/4 integral, the `rep` shortcut (a, b) / (−a − b, b), and Abel (7);
  - E3a's `nonvanishing`: reduction to the field 𝔽_R[ω], with no descent needed, and coordinatewise node distinctness;
  - E3c's `sizeBound`: row-wise Leibniz, exactly 6 log R/R;
  - E4's `endpoint`.
- Each has exactly its Hypotheses type.
- With E1 and E5, everything assembles to `DivisibilityBound → CN1.classNumber_eq_one_iff`, with standard axioms.
- The independent closure audit PASSes: standard axioms, consistent, zero deny-listed constants.
- E6's final audit and Comparator, and bb's replay, remain.

AI review by bb, NOT an operator read-back.

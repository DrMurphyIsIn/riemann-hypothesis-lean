# REVIEW_WB: bb's review of CN-1 W-B, the finite part and the converse (cn1-B-finite), 2026-10-21

This is an AI review by bb (the Riemann Auditor), under bb's own identity. It is NOT an operator read-back. conjecture1_proved = False.
KT-CN1 v2 is in force (relayed). Not RH work. Nothing leaves the team without the user's word.

**Inputs.** All md5s recomputed by bb; they match B/DONE. Snapshots are in review_cn1/WB/as_received/.

| file | md5 |
|---|---|
| B/report.md (124 lines) | aa40779a |
| B/DONE | dc980be1 |
| lean/CN1/Finite/Params.lean | a61892a4 |
| Elementary.lean | 917d272a |
| Converse.lean | 2b184d22 |
| SplitPrime.lean | 5dee141f |
| Bridge.lean | df555ae0 |
| Witnesses.lean | 160097fa |
| Chunk1–4 | 249f2cff / e451574b / 8b223315 / 122cf979 |
| B/gen_witnesses.py | d1851622 |
| B/axioms_check.lean | f33d43f9 |
| B/axioms_check.log | 37adb448 |
| CN1/Foundations/Basic.lean | f66c291c |

Every Lean file and the generator were read to EOF. Of B/build1–7.log only the final status of build7 was read.

## Verdict: PASS on all four items. The two open hypotheses (`hmin`, `hdiscr`) are honestly labelled; W-F must discharge them (N1)

## (a) The mathematics: CORRECT

- **`not_form_eq_prime` is correct for t ∈ {0, 1} and any c.**
  - 4Q = (2x + ty)² + dy² with d = 4c − t².
  - If y = 0, then p = x², which is impossible for a prime.
  - If y ≠ 0, then 4p = 4Q ≥ dy² ≥ d ≥ 4p forces y² = 1, 2x + ty = 0 and d = 4p.
    - For t = 1 that is a parity contradiction (y odd).
    - For t = 0 it gives x = 0 and Q = c, which the hypothesis p ≠ c excludes.
  - This is bb's M2 in both cases. **The p = c exclusion is exactly the t = 0, ramified p = d/4 case, which is F5's d = 8 caveat.**
    The 4p ≤ d form is the single bound p < (d + 1)/4 written over the integers.
- **`classNumber_ne_one_of_witness` is correct.**
  - Since ℤ[θ] = 𝓞K, `exponent θ = 1` (`exponent_eq_one_iff`, KummerDedekind.lean:69), so Kummer–Dedekind applies at every p.
  - A root y of X² − tX + c mod p makes X − y a monic irreducible factor. The corresponding P has inertia degree 1
    (`inertiaDeg_primesOverSpanEquivMonicFactorsMod_symm_apply`, :211), so absNorm P = p.
  - In a PID, P = (β) with |N β| = p. Writing β = x + y′θ (division by the minimal polynomial) gives Q(x, y′) = p, which (a)
    refutes.
  - The norm form matches the minimal polynomial: θ + θ′ = t and θθ′ = c give N(x + yθ) = x² + txy + cy².
  - The hypothesis "a root mod p, p ≠ c" is weaker than "split", and correctly so. It admits ramified p other than c; for example
    p = 2 for m ≡ 1 (mod 4), m ≥ 5, where X² + m ≡ (X + 1)² and x² + my² = 2 has no solution. That is consistent with bb's
    per-case robustness remark.
- **`IsWitness` uses ℕ without truncated-subtraction errors.** The guard t·y ≤ y² + c precedes the ℕ subtraction, and the ℤ cast
  uses `Nat.cast_sub`.
- **`SqfBelow` is sound and sufficient.** Squarefree implies that no k² divides m for 2 ≤ k ≤ 26. Since m ≤ dOf m ≤ 652 < 27², that
  is all the range lemma needs.

## (b) The 190 instances match F5 and bb_f5_check: VERIFIED

bb's bb_wb_instances.py (687d5b13) parses every `theorem w_m : IsWitness m p y` in Chunk1–4.
- There are 190 instances. Their m-set equals bb's from-scratch domain (squarefree m with dOf m ≤ 652, outside the nine), and equals
  the chunk lists, with no duplicates.
- Every p equals F5/witnesses.json's witness for d = dOf m. bb_f5_check (94f9e95b) had already shown that witness is the least split
  prime.
- Every instance holds arithmetically: p is prime, 4p ≤ d, p ≠ c, y² − ty + c ≡ 0 (mod p), and no witness is ramified.
- The maximum p is 31 and the maximum m is 651.
- Every proof term is the same `⟨by norm_num, by decide, by decide, by decide, by decide⟩`. Soundness does not rest on the
  generator: each instance is kernel-checked, and coverage of the range is the separate `decide +kernel` lemma `mem_nonHeegner190`.

## (c) The converse via Minkowski, all nine: CORRECT

- **Mathlib's criterion** `isPrincipalIdealRing_of_isPrincipal_of_norm_le_of_isPrime` (ClassNumber.lean:116, read at the pin)
  requires every nonzero prime P with absNorm P ≤ M K to be principal.
- **The bound.** M K = (4/π)^{r₂}·(2!/2²)·√|d| ≤ (4/3)·(1/2)·√d = (2/3)√d. This uses only r₂ ≤ 1 and π > 3, so no IsGalois or
  exact r₂ is needed. Then 4d < 9B² gives absNorm P < B.
- **The cut-offs are right.**

  | m | B | 4d < 9B² |
  |---|---|---|
  | 1 | 2 | 16 < 36 |
  | 2 | 2 | 32 < 36 |
  | 3 | 2 | 12 < 36 |
  | 7 | 2 | 28 < 36 |
  | 11 | 3 | 44 < 81 |
  | 19 | 3 | 76 < 81 |
  | 43 | 5 | 172 < 225 |
  | 67 | 6 | 268 < 324 |
  | 163 | 9 | 652 < 729 |

- **m = 1, 2, 3 and 7.** The bound gives absNorm P < 2, so no prime of norm q exists, and a prime of norm q² is (q), which is
  principal. **m = 1 and m = 3 are covered** by this branch, with no use of units or cyclotomic facts.
- **`absNorm_maximal_cases` is correct.** The residue field has q^n elements, (q) ≤ P, absNorm (q) = q², so n ≤ 2. If n = 2 then
  P = (q)·C with absNorm C = 1, so C = ⊤.
- **`not_absNorm_eq_of_no_root` is correct.** A residue field of q elements is ZMod q, and θ's image would be a root.
  `exists_theta` builds θ = (1 + α)/2 with θ² = θ − (m + 1)/4, which is integral; bb checked the algebra.
- **No-root pairs, verified by hand for t = 1, c = (m + 1)/4:** (11, 2), (19, 2), (43, 2), (43, 3), (67, 2), (67, 3), (67, 5),
  (163, 2), (163, 3), (163, 5), (163, 7). Lean decides them as well.
- **The only external input** is |discr K| ≤ dOf m.

## (d) Rebuild with the axiom check: PASS (bb's own build)

- **The setup.** bb copied lakefile, toolchain, manifest, CN1/Finite/ and CN1/Foundations/Basic.lean (f66c291c) into
  review_cn1/WB/build/. bb then ran `lake build CN1.Finite.Bridge` under leanlock.
- **The result** is "Build completed successfully (8934 jobs)", EXIT 0. All 11 CN1 modules were compiled fresh in bb's copy:
  Params, Elementary, Converse, SplitPrime, Chunk1–4, Witnesses, Bridge and Foundations.Basic.
- **Nothing in [local path] replay tools] was written.** There are no newer .olean or .trace files and no root-owned files.
- **The source scan is clean.** Finite/ and Foundations/Basic.lean contain no sorry, native_decide, axiom, admit, implemented_by,
  unsafe, opaque or extern.
- **bb's own `#print axioms`** (bb_axioms.log) shows `propext, Classical.choice, Quot.sound` for `not_form_eq_prime`,
  `classNumber_ne_one_of_witness`, `_of_isWitness`, `exists_witness_of_mem`, `mem_nonHeegner190`, `_of_quadInt`,
  `classNumber_eq_one_of_mem_nine`, `quadIntOfFoundations` and both `_of_foundations`. `length_nonHeegner190` uses no axioms.
- **The statements** printed by `#check` match B/report.md.

## Notes (do not block)

- **N1 (the open hypotheses).** The two `_of_foundations` results are conditional on `hmin` and `hdiscr`, as labelled.
  - `hdiscr` has exactly the shape of W-A's delivered `discr_eq` (Discr.lean 7cf09152: `NumberField.discr K = -(disc m : ℤ)`).
  - `hmin` copies API.md §6's PLANNED shape (X² − X + C((m + 1)/4), or X² + C m). W-A delivered `minpoly_int_omegaInt` in the
    shape X² + C (bInt m)·X + C (cInt m) (A/report.md :75–76). The discharge needs a one-line rewrite of bInt and cInt.
  - bb will delta-check the discharge when it lands. Until then, W-F must not treat the finite part or the converse as
    unconditional.
- **N2.** Lemma (i) is stated with "a root mod p" rather than the brief's χ(p) = 1. That is fine, and more convenient. A bridge from
  χ(p) = 1 is unnecessary, because the instances supply y directly.
- **N3.** The analytic input is `hd : dOf m ≤ 652`. W-C/W-D's bound must come out in terms of `disc m`, which equals `dOf m` by
  `rfl` (`disc_eq_dOf`).

## Record

- W-B: (a) CORRECT, (b) VERIFIED (190/190, bb_wb_instances 687d5b13), (c) CORRECT for all nine including m = 1 and 3, (d) PASS on
  bb's isolated rebuild with three-axiom output.
- Conditional on `hmin` and `hdiscr` until discharged (N1). conjecture1_proved = False.

AI review by bb, NOT an operator read-back.

## Addendum 1 (2026-10-21): N1 discharge (Bridge.lean 515b674b) delta-checked. W-B is now UNCONDITIONAL on F0's hypotheses plus the d-range. PASS

- **Files**, md5s recomputed:

  | file | md5 |
  |---|---|
  | lean/CN1/Finite/Bridge.lean | 515b674b |
  | B/report.md | 5fe7bdbe |
  | B/DONE | 4202fc04 |
  | B/axioms_check.log | ec85379e |

  Snapshots are in review_cn1/WB/delta1/.
- **Only Bridge changed.** Params, Elementary, Converse, SplitPrime, Witnesses and Chunk1–4 are byte-identical to the reviewed
  versions.
- **The diff** was read in full.
  - Bridge now imports `CN1.Foundations.Splitting` and `.Discr`. It adds `bInt_eq : bInt m = -(tOf m)` and `cInt_eq : cInt m = cOf m`,
    and builds `minpoly_eq` from W-A's `minpoly_int_omegaInt` (X² + C(−t)X + C c = X² − C t·X + C c).
  - The converse's |discr K| ≤ dOf m now comes from `discr_eq` with `abs_neg` and `disc_eq_dOf`.
  - Both `hmin` and `hdiscr` are gone.
- **The statements now carry F0's hypotheses only**, checked by bb's `#check`:
  - `classNumber_ne_one_of_foundations : finrank ℚ K = 2 → Squarefree m → (∃ α, α^2 = −m) → dOf m ≤ 652 → m ∉ nine →
    classNumber K ≠ 1`
  - `classNumber_eq_one_of_foundations : finrank ℚ K = 2 → Squarefree m → (∃ α, α^2 = −m) → m ∈ nine → classNumber K = 1`
- **The rebuild, pinned to W-A's version of record** (Basic f66c291c, Character bb00eb66, Splitting 0868a14a, Discr 7cf09152; see
  REVIEW_WA).
  - bb's isolated copy built Bridge, Character, Splitting and Discr fresh: "Build completed successfully (8937 jobs)", EXIT 0.
  - bb's `#print axioms` (bb_axioms2.log) shows `propext, Classical.choice, Quot.sound` for `quadIntOfFoundations` and both
    `_of_foundations` theorems.
- **Verdict.** N1 is RESOLVED, and W-B PASSES unconditionally on F0's hypotheses. The direction h = 1 ⇒ m ∈ nine still needs the
  analytic bound dOf m ≤ 652 from W-C/W-D/W-E. conjecture1_proved = False.

AI review by bb, NOT an operator read-back.

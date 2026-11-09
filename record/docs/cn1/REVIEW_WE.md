# REVIEW_WE: bb's review of CN-1 W-E, the Epstein identity (cn1-E-epstein), 2026-10-21

This is an AI review by bb (the Riemann Auditor), under bb's own identity. It is NOT an operator read-back. conjecture1_proved = False.
KT-CN1 v2 is in force (relayed). Not RH work. Nothing leaves the team without the user's word.

**Inputs.** md5s recomputed by bb.

| file | md5 | lines |
|---|---|---|
| lean/CN1/Epstein/IdealCount.lean | a120c18e | 204 |
| PrimePower.lean | e7b3ef9b | 188 |
| Factorization.lean | ae623f57 | 104 |
| Lattice.lean | 91672624 | 313 |
| Epstein.lean | afc4f7f0 | 58 |
| Bridge.lean | e81b0b2c | 77 |
| Ep/DONE | 1cf8f540 | |
| Ep/API.md | ef372b16 | |
| Ep/report.md | d79ca780 | |
| Ep/build_final.log | b317b5ac | |
| Ep/axioms_check.log | 41cb0665 | |

- The dependencies are the versions bb reviewed: Foundations Basic f66c291c, Character bb00eb66, Splitting 0868a14a, Discr 7cf09152
  and Ramified a0afd754, and W-C's Form.lean 84e9f935.
- All six Lean files and the report were read to EOF. Snapshots are in review_cn1/WE/as_received/.

## Verdict: PASS on (a), (b), (c) and (d). epstein_identity_Z is exactly disc_le_652_of_CS's hZ

## (a) Ideal-count multiplicativity and the prime-power counts: CORRECT

- **Multiplicativity (IdealCount).** For coprime a, b ≠ 0, `normMulEquiv` maps I ↦ (I + (a), I + (b)), with inverse
  (J, J′) ↦ JJ′.
  - **The product returns I.** (I + (a))(I + (b)) = I, by `sup_span_mul_sup_span_eq`, because ab = N(I) ∈ I (`absNorm_mem`) and
    (a) + (b) = (1).
  - **The norms are a and b.** N(I + (a)) divides ab and a^{[K:ℚ]}, so it divides a by coprimality. Likewise N(I + (b)) divides
    b. The two norms multiply to N(I) = ab, so `Nat.eq_of_dvd_of_dvd_of_mul_eq_mul` gives N(I + (a)) = a and N(I + (b)) = b.
  - **The inverse.** JJ′ + (a) = J, since a ∈ J and J′ + (a) ⊇ (b) + (a) = (1).
  - **The coefficient is Mathlib's own.** `idealCount K` uses `Nat.card {I // absNorm I = n}`, which is `dedekindZeta`'s coefficient.
    The n = 0 discrepancy is harmless under `LSeries_congr`.
- **Prime powers (PrimePower).**
  - Every normalized prime factor of I with N(I) = p^k contains p^k, hence p, so it lies over (p) by maximality of (p).
  - **One prime P over p, N(P) = p^f.** The ideals of norm p^k are P^{k/f} if f | k, and there are none otherwise.
  - **Two primes P₁ ≠ P₂ of norm p.** The ideals are exactly P₁^i P₂^{k−i}, so there are k + 1. Injectivity reads off
    count_{P₁}; surjectivity uses `prod_multiset_count` over {P₁, P₂}.
- **The three cases (Factorization, via W-A).** In each case the count equals Σ_{j≤k} χ(p)^j, which is (ζ ⋆ χ)(p^k) by
  `zetaMul_apply_prime_pow`.

  | case | χ(p) | ideal count | Σ_{j≤k} χ(p)^j |
  |---|---|---|---|
  | split | 1 | k + 1 | k + 1 |
  | inert | −1 | [2 \| k] (f = 2) | `neg_one_geom_sum` |
  | ramified | 0 | 1 (f = 1, `ramified_of_dvd_disc`) | 0⁰ = 1 |

  - Multiplicativity on both sides (`eq_iff_eq_on_prime_powers`) gives a_K = ζ ⋆ χ.
  - `LSeries_mul'` with both summabilities, `LSeries_zeta_eq_riemannZeta` and `LFunction_eq_LSeries` then give
    ζ_K = ζ·L(s, χ) on Re s > 1.
  - This holds for every squarefree m, with no h = 1 needed.

## (b) The 2-to-1 regrouping, and the use of h = 1: CORRECT

- **h = 1 is genuinely used.** `dedekindZeta_eq_half_latticeSum` turns h1 into `IsPrincipalIdealRing (𝓞 K)` via
  `classNumber_eq_one_iff`, and `unitsProdEquiv` needs that instance: `Submodule.IsPrincipal.generator` exists only under it.
  Without h = 1, the fibre {z ≠ 0 : |N z| = n} counts only the principal ideals of norm n, and the identity fails. bb's numerics
  below show it failing for h > 1.
- **The bijection.** For n ≠ 0, `unitsProdEquiv` is (𝓞K)ˣ × {I : N(I) = n} ≃ {z ≠ 0 : |N(z)| = n}, via (u, I) ↦ u·gen(I), with
  inverse z ↦ (unitOf z, (z)).
  - The left inverse rests on span{u·gen I} = I.
  - The right inverse rests on `unitOf_spec`.
  - `generator_congr` handles the Prop-valued `IsPrincipal`.
- **The units.** `card_units_eq_two` uses W-A's units theorem, which is where m ∉ {1, 3} enters. It also needs 1 ≠ −1, from 2 ≠ 0 in
  𝓞K. So each fibre has 2·a_K(n) elements.
- **The regrouping.**
  - The sum is reindexed along ℤ² ≃ 𝓞K (`intPairEquiv`, W-A's ℤ[ω] basis, and N(x + yω) = Q(x, y)).
  - The z = 0 term, 0^{−s} = 0 (s ≠ 0), is dropped.
  - The rest is summed fibrewise along z ↦ |N(z)| (`HasSum.tsum_fiberwise`, on an absolutely summable family by
    `summable_principalForm_cpow`). Q is nonnegative, so N(z) = |N(z)|.
  - The n = 0 fibre is empty.
  - So Σ′Q^{−s} = 2ζ_K(s).
- **COMPUTED, a normalization check** (bb_we_check.py 43489240, mpmath at s = 2). L(2, χ) came from `mpmath.dirichlet` with the
  period-d Kronecker character; ½Z_d(2) came from Chowla–Selberg, with the main term plus the 2^{s+3/2} Bessel remainder.

  | fields | ratio ζ(2)L(2, χ) / ½Z_d(2) |
  |---|---|
  | the seven h = 1, w = 2 fields (d = 7, 8, 11, 19, 43, 67, 163) | 1, to 15 digits |
  | d = 3 (w = 6) | 1/3, i.e. 2/w |
  | d = 4 (w = 4) | 1/2, i.e. 2/w |
  | d = 15, 20, 23 (h = 2, 2, 3) | 1.589, 1.483, 1.893 |

  So both hypotheses, h = 1 and m ∉ {1, 3}, are exactly what the identity needs, and the ½ is right.

## (c) The Z bridge: CORRECT

- **`principalForm_cast_eq_Q`.** For m ≡ 3 (mod 4): disc = m is odd, bq = 1 and cq = (m + 1)/4. Otherwise: disc = 4m, bq = 0 and
  cq = 4m/4 = m. In both cases W-A's `principalForm m` equals W-C's `CS.Q (disc m)`.
- **`latticeSum_eq_Z`** goes termwise through `Complex.ofReal_intCast`.
- **`epstein_identity_Z`** reads `riemannZeta s * LFunction (kroneckerChar m) s = (1/2) * CS.Z (disc m) s` for Re s > 1. That is
  exactly `disc_le_652_of_CS`'s hZ with d = disc m and L = LFunction (kroneckerChar m).
- **The side lemmas** are also right: `isDisc_disc` and `three_le_disc` (m ≠ 0). `[NeZero (disc m)]` comes from m ≠ 0
  (`disc_ne_zero`).

## (d) Rebuild with the axiom check: PASS (bb's own build)

- **The setup.** bb's isolated copy, review_cn1/WE/build/, holds the six Epstein sources (by md5) plus the five Foundations files
  and W-C's Form.lean from bb's reviewed snapshots. bb ran `lake build CN1.Epstein.Bridge` under leanlock.
- **The result** is "Build completed successfully (8934 jobs)", EXIT 0. All 11 CN1 modules were compiled fresh in bb's copy:
  IdealCount, PrimePower, Factorization, Lattice, Epstein, Bridge, Foundations Basic/Character/Splitting/Ramified, and
  ChowlaSelberg.Form.
- **The source scan is clean:** no sorry, native_decide, axiom, admit, implemented_by, unsafe, opaque or extern. No OAI module is
  imported.
- **bb's `#print axioms`** (WE/build/bb_axioms.log) shows `propext, Classical.choice, Quot.sound` on 18 of 18 theorems, the same
  list as Ep/axioms_check.lean.
- **The statements** printed by `#check` match the report verbatim: `dedekindZeta_eq_riemannZeta_mul_LFunction`,
  `dedekindZeta_eq_half_latticeSum`, `epstein_identity_Z` and `card_absNorm_eq_prime_pow`. `#print idealCount` shows Mathlib's
  `Nat.card {I // absNorm I = n}` coefficient.

## Notes (do not block)

- **N1 (assembly).** W-F's chain for m ∉ nine with h = 1:
  - W-E's `epstein_identity_Z` (m ∉ {1, 3}, automatic for m ∉ nine) feeds `disc_le_652_of_CS`, which gives disc m ≤ 652 when
    disc m ≥ 7. That is automatic, since disc m ≥ 7 for m ∉ {1, 3} with m squarefree: m = 2 gives 8, and m ≡ 3 (mod 4) with m ≥ 7
    gives m.
  - The other inputs: hL from `differentiable_LFunction` with W-A's `kroneckerChar_ne_one`, and hLim/hLre from F1.
  - W-B's `classNumber_ne_one_of_foundations` then contradicts h = 1.
- **N2.** W-E does not continue past Re s = 1. W-C's `CS_seven_eighths_zeta_mul` does that, as designed.

## Record

- W-E: (a) CORRECT in all three splitting cases; (b) CORRECT, with h = 1 used through `IsPrincipalIdealRing` and the units ±1; (c)
  CORRECT, matching hZ exactly; (d) PASS on bb's isolated rebuild (18/18 three axioms).
- COMPUTED normalization check: 12/12 as expected.
- conjecture1_proved = False.

AI review by bb, NOT an operator read-back.

## Addendum 1 (2026-10-21): Bridge.lean e81b0b2c → 03810be7 (after bb's review, during F-assembly's run) delta-checked. PASS

- **Files**, md5s recomputed: lean/CN1/Epstein/Bridge.lean 03810be7 and Ep/DONE 4d09dd5b. The other five Epstein modules are
  byte-identical to bb's snapshot. Snapshots are in review_cn1/WE/delta1/.
- **The diff** against bb's e81b0b2c snapshot is one inserted block:
  - a docstring;
  - `theorem epstein_hZ … : ∀ s, 1 < s.re → ζ s · L(s, χ) = (1/2) · CS.Z (disc m) s := fun _ hs => epstein_identity_Z hα hK hm hm1
    hm3 h1 hs`;
  - one `include hα hK hm in` line, which keeps the following pre-existing theorem's variables included.

  `isDisc_disc` and `three_le_disc` pre-existed and are only mentioned in the new docstring. The change is purely additive: a
  re-quantified wrapper. `CN1.Main` uses `epstein_identity_Z`, not `epstein_hZ`.
- **The rebuild.** In bb's isolated copy, Bridge was rebuilt: "Build completed successfully (8934 jobs)", EXIT 0. `#print axioms` is
  standard for `epstein_hZ`, `epstein_identity_Z` and `dedekindZeta_eq_half_Z`, and `#check` matches the statement above.
- **The hand-off check** (Ep/handoff_check.lean f18dced1, read) feeds `epstein_hZ` into `CS_seven_eighths_zeta_mul`. Its log shows
  the three axioms.
- **A documentary note.** Ep/axioms_check.lean (f6c2d95b) gained a `#print axioms CN1.Epstein.epstein_hZ` line, but
  Ep/axioms_check.log (41cb0665) was not regenerated; it still shows the old 18 entries. bb's own run covers the new theorem.
- **Provenance.** The change landed while F-assembly's first real Comparator run on CN1.Main was in progress. The lead froze all
  tracks and is re-running from a recorded source manifest. bb's KT item 5 replay will be pinned to that manifest.
- **Verdict.** W-E at Bridge 03810be7 PASSES. conjecture1_proved = False.

AI review by bb, NOT an operator read-back.

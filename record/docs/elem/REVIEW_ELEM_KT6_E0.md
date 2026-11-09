# REVIEW_ELEM_KT6_E0: bb's KT-ELEM v1 item (6), part 1 (the E0 interface, the glue, E1 and E5), 2026-10-22 07:19 EDT

This is an AI review by bb (the Riemann Auditor), under bb's own identity. It is NOT an operator read-back, and NOT the user's
read-back. conjecture1_proved = False; this is not RH work.

**Inputs.** All md5s were recomputed by bb and match the lead's message:
- **E0:** lakefile f684e18f, the challenge c162eee6, Defs 576ea707, Hypotheses 0c121288, Frobenius ee50e377, Glue 66f3d043,
  E0/HYPOTHESES.md 87712ee6.
- **The vendored CN1/Foundations and CN1/Finite** (15 files): each is byte-identical to [local path]
  at 5238145. The challenge file is byte-identical to tenth-discriminant's.
- **What bb read in full:** Defs, Hypotheses, Frobenius and Glue; HYPOTHESES.md's design notes; E1/DONE, E5/DONE and the head of
  E3a/PROBE.md.
- **The source** for comparison: companion proof.tex at 64694aae (sha256 53b62592…), the companion's §2–§5 lines for Lemma 2,
  (6)–(9), the §4 matrix, (11), (12)–(14) and (15)–(17).
- **The Lean checks** ran under leanlock in elem/lean, where the oleans are newer than their sources. Evidence is in
  [auditor's tree]/review_cn1/elem/:

  | file | md5 |
  |---|---|
  | BBStatementGate.lean | e9a194e5 |
  | its output | 707b4c06 |
  | BBE1E5.lean | d94bf930 |
  | its output | 8406f622 |
  | the control outputs | b92d7477 and 32f8506d |
  | ctl_exits.txt | 78c8abf0 |

## Verdict: (a) PASS, (b) PASS, (c) PASS, (d) E1 and E5 PASS. Wave 2 is building against a faithful interface

## (a) Statement diff: the glue's conclusion IS the challenge statement

- **The theorem.** `ELEM.classNumber_eq_one_iff_of_hyps` takes the eight track propositions as leading explicit arguments. Its
  remaining binders and conclusion are the challenge's, token for token: `(K : Type*) [Field K] [NumberField K] (hK :
  Module.finrank ℚ K = 2) (m : ℕ) (hm : Squarefree m) (hsq : ∃ α : K, α ^ 2 = -(m : K)) : classNumber K = 1 ↔ m ∈ ({1, 2, 3, 7,
  11, 19, 43, 67, 163} : Finset ℕ)`, where `classNumber` is `NumberField.classNumber` under the same `open`.
- **Kernel-checked by bb** (BBStatementGate.lean, exit 0):
  - `example (h… : ELEM.…) : type_of% @CN1.classNumber_eq_one_iff.{0} := @ELEM.classNumber_eq_one_iff_of_hyps h…` elaborates,
    against the challenge constant's own type;
  - so does the challenge statement re-typed verbatim, applied to the glue.
- **Axioms.** `#print axioms` gives `[propext, Classical.choice, Quot.sound]` for the glue and for `frobenius_dvd`, `A_eq_decomp`,
  `analyticSetting_of_classNumber_eq_one` and `classNumber_ne_one_of_lt`.
  - These are cache-based. There is no re-declaring module in this environment, but K-a's closure walk (E6) remains the gate.
  - The source has no `sorry`, `admit`, `native_decide` or `axiom`.
- **For the final assembly.** It must be a theorem NAMED `CN1.classNumber_eq_one_iff`, with exactly this statement, because
  Comparator compares by name and by Expr equality. Instantiating the glue with the track theorems is a one-liner.

## (b) The eight hypotheses state the source's steps faithfully, and each is TRUE as stated

bb compared each `def … : Prop` with the companion's display, and checked that it is provable from the premises given and
sufficient for its consumer.

| statement | source | bb |
|---|---|---|
| `LemmaTwoA` | Lemma 2: log m − 7/3 < A(m) < log m + 3/2, m ≥ 2 | exact. PROVED by E1. |
| `SplitBound` | (8): S₊(X) ≤ (4/(5u))(log X)² + 4(L+1)/q for X ≥ q/4 | exact. `Splus` filters `¬IsInert ∧ p ≠ q`, the source's "split". **Sufficiency of `rep`:** E2 needs two representations with b > 0 per split prime. From one, a² + ab + cb² = p, the pairs (a, b) and (−a − b, b) both have b > 0. They are distinct unless b = −2a, which would force p = a²q, so p = q. So `rep` suffices, and no ideal theory is needed in E2. |
| `AuxPrime` | Lemma 3: an inert R with q⁴ < R ≤ q⁵ | exact. |
| `Nonvanishing` | §4.1: some N-square minor ≠ 0 | TRUE, by van Dijk's argument with the source's parameters. The nodes are distinct mod R because 2T < R. An integer relation can be made non-divisible by the rational prime R, so no PID is needed. Arbitrary `f` is harmless: a nonzero minor forces `f` injective. |
| `SizeBound` | (11), with 6 log R/R in place of 4 log R/R | TRUE. This is the declared Leibniz cost: row-wise N! ⋅ ∏ row-max gives log Δ ≤ 2N log N + …, an extra (log N)/R ≤ 2 log R/R over Hadamard's √N. bb re-derived the 9/16, 25/96 and 25/24 coefficients and the entry bound T^{r+s}(R/T)^J. It holds for every nonzero minor. |
| `DivisibilityBound` | (14): log Δ/(R²S) ≥ I − I/(2S) − 79/18 | exact (≤ in place of the source's >, which is weaker and fine). It holds for every column choice, because the unitriangular row transform and the p^h divisibility are column-independent: ∂_z of (z^p − w) is divisible by p. It covers p = 2 (Frobenius.lean is uniform in p), and p = R with a valid negative bound. |
| `Endpoint` | (15)–(17), as pure reals | TRUE. bb re-derived the chain from exactly these hypotheses: I ≤ A < log R + 3/2 (Sp ≥ 0, log q/q > 0); I/(2S) ≤ 13(log R + 3/2)/(2R); hence G(log R) < 121/18 + (25/24) log 2 + E, with E = (5L+4)/q + ((25/2) log R + 39/4)/R < 1/500. Concavity on (4L, 5L] and G(4L) = (143/96)L − (64/5)L²/u then give 143/96 < 846/575, a contradiction. HYPOTHESES.md's G(4L) = 7.84 against 7.45 at 2¹⁵ agrees with bb (7.844 against 7.453). |
| `Sieve` | §6 / ELEM_SCOPE 3 | exact. k = 1..4095 gives the 4,095 candidates; (q+1)/4 = c; the root form is y² + (p−1)y + c. |

**`AnalyticSetting`** (proved by the glue, not assumed) matches the source's §1:
- q ≥ 2¹⁵;
- q is prime, by a least prime factor of size at most √q < q/4, which ramifies (`not_isInert_of_dvd_q`);
- q ≡ 3 (mod 8), by 2;
- the primes with 4p < q are inert (CN-1's witness, with p < c);
- the non-inert primes are norms, by Kummer–Dedekind in the PID.

**Nothing about K leaks into the hypotheses.** The tracks see only ℤ[ω] = `QuadraticAlgebra ℤ (−c) 1`.

**No hypothesis is too strong, too weak or unprovable.** There is no reason to stop wave 2.

## (c) K-d: one `lt_or_ge` over `dOf m`. PASS

- **The case split.** `classNumber_eq_one_iff_of_hyps` (Glue.lean:337) does a single `rcases lt_or_ge (dOf m) 32768`. The finite
  side takes `dOf m < 32768`. The analytic side takes `32768 ≤ dOf m` and turns it into `AnalyticSetting (dOf m)`, then `dOf m = m`
  once m ≡ 3 (mod 4).
- **The finite side** splits on m mod 4 and m mod 8:
  - m ≢ 3 (mod 4), where m ≥ 3 because m ∉ {0, 1, 2}: witness 2, ramified;
  - m ≡ 7 (mod 8), where m ≥ 15 because m ≠ 7: witness 2, split;
  - m ≡ 3 (mod 8), where m ≥ 11: the sieve at k = m/8 < 4096. A survivor is in the nine; otherwise there is a witness p with 4p ≤
    dOf m and p < c.
- **The converse** uses CN-1's `classNumber_eq_one_of_foundations` (the Minkowski side, as K-c records).

## (d) E1 and E5: PASS

**E1.**
- `ELEM.Primes.lemmaTwoA`, `lemmaTwoTheta` and `lemmaTwoB` have exactly the types `ELEM.LemmaTwoA`, `LemmaTwoTheta` and `LemmaTwoB`
  (bb's `example`s, exit 0), with the standard three axioms.
- The declared route deviations change no constant: B by discrete telescoping (0.6281 < 2/3); m log m − m ≤ log m! from the
  exponential series, not Stirling; Legendre through `sub_one_mul_padicValNat_factorial`.
- As a result, Stirling and Wallis are not in E1's closure. That only shrinks the K-c caveat for E1.

**E5.**
- `ELEM.Sieve.sieve : ELEM.Sieve` holds, with the standard three axioms.
- bb RE-RAN both negative controls. Control_No31_Chunk7 (K-e, the witness side under the TRUE claim) exits 1 with "(kernel)
  application type mismatch". Control_167_Chunk0 (the claim side) also exits 1.
- E5's diagnostics pin the failures at exactly k = 4040 (q = 32323) and k = 20 (q = 163).
- E5's counts equal bb's bb_sieve.py.

## Notes (non-blocking)

- **Duplicate finite-side proofs.** E5 also offers `classNumber_ne_one_of_dOf_lt` and `exists_isWitness_of_dOf_lt`
  (Sieve/Bridge.lean, Range.lean), but the glue uses its own `classNumber_ne_one_of_lt`. Only what the final theorem uses
  enters its closure. Before the KT (3) audit and the final read, drop the unused duplicate or mark it unused, so that the
  reviewed surface is the used one.
- **packagesDir** is [local path] replay tools]/.lake/packages, shared with the KT-5 replay. The lakefile requires only Mathlib d13f23b, with
  no OAI. bb's replay (KT 6) will state the shared-tree caveat, as KT-5 did.

## Record

- (a) The glue's conclusion is the challenge statement, kernel-checked against `type_of% @CN1.classNumber_eq_one_iff`, with
  standard axioms.
- (b) All eight hypotheses are faithful to the companion and TRUE as stated. `rep` suffices for E2, and the 6 log R/R Leibniz
  constant still closes the endpoint.
- (c) There is one `lt_or_ge` over `dOf m`.
- (d) E1 and E5 deliver the exact statements, with standard axioms, and both E5 controls fail as required.
- Wave 2 can proceed. bb's next KT-6 checkpoint is the wave 2 deliverables, then the K-a/K-b closure audit and the replay.

AI review by bb, NOT an operator read-back.

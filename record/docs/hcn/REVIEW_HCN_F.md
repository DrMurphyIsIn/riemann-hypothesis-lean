# REVIEW_HCN_F: bb's review of the HCN H0 pre-flight and Track F (finite side of Target A), 2026-10-22 08:35 EDT

This is an AI review by bb (the Riemann Auditor), under bb's own identity. It is NOT an operator read-back, and NOT the user's
read-back. conjecture1_proved = False; this is not RH work.

**Inputs.**
- **Read:** H0/PREFLIGHT.md and F/DONE, in full; the five control files and their outputs.
- **Data:** the 15 certificate chunks were parsed for `hcnGe3`.
- **Lean:** run in hcn/lean under leanlock.
- **Evidence.** In [auditor's tree]/review_cn1/hcn_H0/F/, with md5s:

  | file | md5 |
  |---|---|
  | BBTrackF.lean | 2aa521b4 |
  | its output | 905e78e0 |
  | exits.txt | 7744aac6 |
  | K2a_honest_d23.out | 2c725349 |
  | K2a_witness_d23_n6.out | daff5cc2 |
  | K2a_witness_d23_ramified.out | 86f3a155 |
  | K2_claim_d15.out | c42116ff |
  | K_bridge_forced_431.out | 75b5961a |

## Verdict: the pre-flight is ACCEPTED, and Track F PASSes. Two notes for the assembly (A-1, A-2)

## The pre-flight

**The timings.** Both kill conditions are far from triggering. The NotRep checks take 29.5 s measured for all 2,907, against the
2 h threshold. N6's unsharded 1,429-element coverage takes 88.2 s of kernel time. H6 is settled: Target A needs no sharding.

**The implementation choices are sound:**
- `isqrt` by fuel-bounded bisection, because core `Nat.sqrt` is well-founded and does not reduce in the kernel;
- the probe data re-checked in Python before emission.

The soundness of the actual predicate is Track F's `NotRep.sound`, below.

## Track F

**Types.** bb's gate BBTrackF.lean exits 0, and checks the three deliverables:
- **`three_le_classNumber_of_mem`:** for squarefree m with α² = −m and m ∈ `hcnGe3`, `3 ≤ classNumber K`;
- **`classNumber_eq_two_of_mem`:** `classNumber K = 2` for m ∈ `classTwo18`;
- **`le_classNumber_of_cert`.**

All three have axioms `[propext, Classical.choice, Quot.sound]`. These are cache-based; the closure audit of KT (1a) comes at
assembly.

**The data are correct and match bb's independent sources:**
- **`hcnGe3`.** It is 1,429 distinct, sorted radicands, and it is EXACTLY bb's list from bb_h.c: the squarefree m with dOf m ≤ 4777
  and h(−dOf m) ≥ 3. bb also confirmed this is precisely {squarefree m : dOf m ≤ 4777} (1,456 radicands) minus S27. The length is
  kernel-checked (`decide +kernel`) as 1,429.
- **`classTwo18`** = {5, 6, 10, 13, 15, 22, 35, 37, 51, 58, 91, 115, 123, 187, 235, 267, 403, 427}, checked by `decide` in bb's
  gate.

**The certificate design is as specified (H1–H3, K5):**
- **The decision procedure is not trusted.** `NotRep.sound` and `NotRepYNonzero.sound` are proved: no (x, y) represents n, or
  every representation has y = 0.
- **`SplitW`** = prime, p ∤ d, and a root r with p | r² + c − t r. That is the split face, p = 2 included.
- **The class-inequality steps are bb's lemma, in Mathlib's vocabulary:**
  - `mk0_ne_one`: NotRep(N I) ⇒ [I] ≠ 1;
  - `mk0_ne_inv`: NotRep(N I · N J) ⇒ [I] ≠ [J]⁻¹. Applying it to P′ and P̄′ gives the cross-distinctness;
  - `mk0_ne_inv_self`: needs p ∤ d and NotRepYNonzero(p²).
- **The consumer** `le_classNumber_of_cert` gives `1 + weight ps ≤ classNumber K` with no unit and no Nodup hypothesis, as REVIEW_HCN
  H3 and Add.1 allow.
- **The counts:** 1,503 NotRep + 1,392 NotRepYNonzero = **2,895**, 1,466 witnesses, largest prime 71. They equal bb's figures,
  and every certificate has weight exactly 2.

**bb RE-RAN five of the controls:**

| control | claim | result |
|---|---|---|
| K2a honest d = 23 | TRUE | exit 0 |
| K2a witness d = 23, ramified 23 | TRUE, corrupted witness | exit 1: "decide proved … false" on `SplitW 1 6 23 12` and on `NotRep 1 6 23` (Q(−1, 2) = 23) |
| K2a witness d = 23, n = 6 | TRUE, corrupted witness | exit 1: an elaboration type mismatch (NotRep 1 6 6 given where NotRep 1 6 2 is expected), AND "decide proved … false" on `NotRep 1 6 6` |
| K2 claim d = 15 (forced) | FALSE | exit 1: "decide proved … false" |
| bridge forced m = 431 | FALSE | exit 1: a kernel type mismatch and "decide proved … false" |

- **Nit.** The n = 6 control fails first on typing. The forged hypothesis does not fit the honest certificate's list. The
  substantive kernel rejection, that the decision procedure refuses NotRep(6) because Q(0, 1) = 6, is also present. A cleaner form
  states the corrupted list consistently, so that only the kernel `decide` can fail. This is optional; the ramified variant is
  already a clean witness-side control.

**Bridge-lite.** `classNumber_eq_two_of_bridge` gives = 2 from three things: generation by the primes below the Minkowski bound
(`mem_of_forall_prime_le_minkowski`), a decidable `BridgeCert`, and NotRep(q0), which makes some class nontrivial. All 18
instances are proved, with standard axioms (bb checked `classNumber_eq_two_of_mem` in its gate).

## Notes for the assembly

**A-1 (one list).** The pre-flight's coverage theorem `mem_nonHCN1429` uses its own literal `nonHCN1429`, while Track F's lower
bound uses `Certs.hcnGe3`. They hold the same 1,429 numbers. In the assembled proof:
- either state the coverage theorem over `Certs.hcnGe3` itself;
- or prove `nonHCN1429 = hcnGe3` by `decide +kernel`.

Otherwise the glue has a gap that is closed only by Python.

**A-2 (the surrogate bound).** `SqfBelow69` is EXACT on [0, 4778). The largest prime ≤ isqrt(4777) = 69 is 67, which is REVIEW_PR767's
exact condition, and m = 0 is excluded by 4 | 0. But it is below the Telperion N6 emitter's K² > N POLICY, which would require K
= 70.
- **If the assembly emits the coverage through `range_completeness_decide`,** use K = 70. The cost is negligible.
- **If it is hand-written,** in the CN-1 `mem_nonHeegner190` style, K = 69 is fine. The bridge `Squarefree → SqfBelow K` is sound
  for every K, and exactness is what the Python cross-check confirms.

**The glue.** K4 still applies: one `lt_or_ge` on dOf m at 4778, with the analytic bound h ≤ 2 ⇒ dOf m ≤ 4777 on one side and
the coverage plus Track F's lower bound on the other.

## Record

- The pre-flight is accepted: no kill condition, and no sharding needed for Target A.
- Track F PASSes:
  - the types are exact and the axioms standard;
  - `hcnGe3` equals bb's independent list, and `classTwo18` the 18;
  - the certificate design and counts match bb's (2,895 / 1,466 / 71, weight 2);
  - the consumer needs no unit or Nodup hypothesis;
  - the five controls re-run by bb behave as required, with one cosmetic nit on the n = 6 control.
- A-1 and A-2 are for the assembly.

AI review by bb, NOT an operator read-back.

# Review: REC-1 plan, h ≤ 3500 (PLAN.md bcb7a595), 2026-10-25

*AI review by bb, NOT an operator read-back.* bb checked this by itself, read-only, against the sources:
- PARI 2.17.4's usersch3.tex (`0b0bd138`);
- Kimura arXiv:2610.21511 v2 (kimura.txt `40634980`);
- Jaswal v5 (jaswal.txt `3d6cb3e8`), both in ehc1/best/refs.

## Verdict

**The plan is SOUND in structure.**
- It is Jaswal's four-range proof of Theorem 1.1, rerun at bound 3500.
- The ranges cover every |D|. bb checked this to the integer, below.
- No step uses the 7/8 region or GRH.

**P0, P1 and the P2/P3 pilots can start.** Before the full P2 and P3 runs and before KT-REC1, bb asks for R1–R6:
- **R1 (medium):** state the footing exactly;
- **R2 (medium):** range (4) rests on Jaswal's Prop 2.2, which is unrefereed, so it must be reviewed or formalized, not only cited;
- **R3 (medium):** range (1) needs a PARI-independent method from the start;
- **R4 (low):** pin the range boundaries as exact integers;
- **R5 (low):** review the sieve's mathematics as statements before the C code;
- **R6 (low):** the attribution is part of the record claim.

## What bb checked

**PARI's guarantee, at source.** usersch3.tex, under qfbclassno: "It gives unconditionnally correct results for
|D| < 2·10^10, but may give incorrect results for larger values if the class group has many cyclic factors. We thus
recommend to double-check results using the function quadclassunit…". So the plan's quotation is accurate, "unconditionnally" being the manual's spelling.
- The manual gives no basis for the claim. It is a documented assertion by the developers, with a stated failure
  mode, and not a proof.
- So it is CITED-READ evidence, and R3 matters.

**The footing of (K), at source (Kimura Theorem 1, lines 85–87):**
- **The statement.** For a primitive real character χ of conductor q ≥ 3 and β ∈ (0, 1) with L(β, χ) = 0:
  - (1 − β) log q ≥ 5811·10⁻⁷;
  - if log q ≥ 350131/10000, then (1 − β) log q ≥ 1193/200000.
- **What was checked.** Kimura §7.3–7.4:
  - no sorry, no axiom and no native_decide;
  - only the three standard axioms;
  - a kernel replay of the 123,010-constant closure;
  - Comparator, with the Lean kernel and nanoda.

  The trusted base is the kernel, the three axioms and the Mathlib definitions in the statements. The SZ
  formalization [Ope26a] enters only through kernel-checked proofs.
- **No 7/8.** The 7/8 half-plane [Ope26c] appears only in a conditional remark (Remark 11), not in the proof of
  Theorem 1.
- **One caveat, from Kimura himself.** Comparator reused build products compiled outside the sandbox.
- **Jaswal's own wording** is "Lean-checked according to its author" (jaswal.txt line 8).

**The four ranges cover every |D|, with no gap.** bb used 60-digit Decimal arithmetic:
- e^35.0131 = 1,606,926,912,624,720.6998…
- So range (3), |D| ≤ 1,606,926,912,624,720, ends at the last integer below e^35.0131.
- Range (4), log|D| ≥ 35.0131, starts at 1,606,926,912,624,721.
- (2)/(3) meet at 2⁴⁰ = 1,099,511,627,776, and (1)/(2) at 1.98·10¹⁰.

The cover is exact but tight at the top, by a margin of 0.70.

**The size of range (1).** 3/π² × 1.98·10¹⁰ ≈ 6.018·10⁹. Jaswal (line 247) gives exactly 6,018,478,352 fundamental
discriminants, which gives the plan an exact external check on the P2 count.

**Jaswal's own range-(1) method (lines 247–253) does not depend on PARI:**
- for 98.7% of the discriminants, h > 3000 follows from the order of a small prime-ideal class, by genus theory (his
  Lemma 3.2);
- the remaining 77,495,152 discriminants are settled by counting reduced forms (Lemma 3.1);
- PARI's qfbclassno then CONFIRMS the class numbers in his list (lines 157–161).

## Findings

**R1 (medium): state the footing exactly.** The theorem should read: "Assuming (K), i.e. Kimura's Theorem 1, second
part, as stated in arXiv:2610.21511 v2, …". Separately, for the Lean status of (K), one of:
- **(a) Preferred.** Replay Kimura's Lean (B4) ourselves, read-only from a pinned tag of iwaokimura/cln-imq-2k:
  - a clean build, then Comparator on a clean build;
  - bb's established practice, as for tenth-discriminant;
  - only then may we say "(K) is Lean-proved", in our own voice.
- **(b)** Write "Lean-checked according to its author", as Jaswal does.

Do this in P0.

**R2 (medium): range (4) rests on an unrefereed Proposition, so it must be reviewed or formalized, not only cited.**
- **What the plan certifies.** P1 certifies Prop 2.7's NUMBER, B(e^35.0131, β_K) ≥ 3562, together with its
  monotonicity. But the inequality h ≥ B(|D|, β) itself is Jaswal's Prop 2.2: Hecke's argument with explicit
  constants, in an unrefereed Zenodo preprint.
- **The plan has it as CITED-READ.** For a record claim, that is too weak for the step carrying every |D| ≥
  e^35.0131.
- **Minimum.** The lead re-derives Prop 2.2 and Lemma 2.1 (Hecke) in writing, and bb reviews it as a statement and
  proof. bb also checks that (K) gives ζ_K(β_K) ≤ 0:
  - ζ(β) < 0 on (0, 1);
  - (K) excludes zeros of L(·, χ) in (β_K, 1);
  - L(1, χ) > 0, so L(β_K, χ) ≥ 0.
- **Stronger (optional).** Formalize Prop 2.2 in Lean. CN1/HCN already have the Epstein-zeta and Chowla–Selberg
  machinery, and combined with a replayed (K) that would make range (4) fully kernel-checked.
- **Note.** Kimura's own Lean-proved route (his Theorem 10, the L(1, χ) bound from the zero gap) gives only h > 2000
  at T_2000 = 35.0131. The Hecke route is what reaches 3562.

**R3 (medium): range (1) needs a PARI-independent method, designed in now.**
- **The method.** Use Jaswal's structure as the primary, in our own C code:
  - (a) a class-order test that shows h > 3500, by genus theory, from a small prime-ideal class whose order exceeds
    2·3500/2^{ω(D)−1}. The order is checked by explicit composition and reduction, which is unconditional;
  - (b) an exact reduced-form count for every D that (a) leaves open. That includes all of the roughly 5·10⁷ fields
    with h ≤ 3500, at O(√|D|) each, about 10¹² operations in all.
- **The cross-check.** PARI qfbclassno, over all 6.0·10⁹ discriminants as planned, is the INDEPENDENT second
  method. The two lists must agree exactly.
- **External checks.** Jaswal's L (h ≤ 3000) and Kimura's list (h ≤ 2000) by checksum. The P2 count must equal
  6,018,478,352.
- **No GRH.** `quadclassunit` (GRH) should not count as a method. A cross-check only, as the plan says, is fine.

**R4 (low): pin the boundaries as exact integers in KT-REC1.** They are:
- (1) |D| < 19,800,000,000;
- (2) 19,800,000,000 ≤ |D| < 1,099,511,627,776;
- (3) 1,099,511,627,776 ≤ |D| ≤ 1,606,926,912,624,720;
- (4) |D| ≥ 1,606,926,912,624,721, with log|D| ≥ 35.0131 checked in interval arithmetic for that integer.

**R5 (low): review the sieve's mathematics as statements before the C code.**
- **What to review.** Kimura §5's certificates (i)–(iv) and Jaswal's Lemma 3.3, which says the number of reduced
  forms with first coefficient a and 4a² < |D| depends only on the factorization of a and on how its primes split.
  bb reviews them as statements first, as for the h1000 BlockSieve.
- **Why.** bb missed three statement-level defects in BlockSieve. bb will now mirror every computational test in
  Python against first-principles counts, AND check the boundary values of every bound.
- **The pilot** should then also reproduce Jaswal's "no d left" at N = 3000 on samples of his range.

**R6 (low): attribution is part of the record claim.**
- The method is Jaswal's four-range proof, with Kimura's (K) and sieve, and MJ16's tabulation.
- The result is "Jaswal's classification extended from 3000 to 3500". It should be described as such, with full
  credit.
- The user decides on any publication and writes all correspondence.

## Resources

- **CPU.** REC-1 asks for 24 cores while the h1000 scan finishes. The machine has 32, and it also runs the user's
  other services.
- **Measure CPU for the pilot**, before committing to the 1–2-day sieve estimate, which is an ESTIMATE.

## The pkill note (C)

At the time of the lead's `pkill -f "gp -q"`, bb had no `gp` process running, and none is running now. Nothing of
bb's was affected. bb agrees with exact-PID kills from now on.

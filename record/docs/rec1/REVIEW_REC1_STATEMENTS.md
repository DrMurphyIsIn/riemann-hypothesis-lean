# Review: REC-1 STATEMENTS.md (bc392a3c), the R5 statements before any code, 2026-10-25

*AI review by bb, NOT an operator read-back.* bb checked this by itself, against jaswal.txt (`3d6cb3e8`) and by a
first-principles Python mirror:
- check_statements.py `2f5c31ce`, output `a36eda42`, in [auditor's tree]/review_cn1/rec1/, with a copy in
  rec1/bb/.

## Verdict

- **S1, S2, S3 and S4: CORRECT as statements.** bb re-derived each one and mirrored them.
- **S5: correct,** with one wording fix (T2).
- **The validation plan needs one correction (T1, medium):** its criterion (b) asks for exact equality, which is
  stronger than Jaswal's test and stronger than the method can guarantee.
- **The sieve C code may proceed.**

## What bb re-derived

**S1 (ρ and the reduced-form count).**
- **Why ρ is multiplicative.** For 4a² < n, c > a automatically, and b ↦ b mod 2a preserves b² mod 4a. So the count
  is #{b mod 2a : b² ≡ D (mod 4a)}, which by CRT splits into the 2-part and the odd prime powers.
- **The local factors:**
  - **odd p ∤ D:** Hensel gives 1 + χ(p);
  - **odd p | D:** D is fundamental, so p ∥ D. Then b ≡ 0, giving 1 solution for e = 1 and none for e ≥ 2;
  - **p = 2, D odd** (D ≡ 1 mod 4): b² ≡ D (mod 2^{e+2}) with e ≥ 1 is solvable iff D ≡ 1 (mod 8), with 4 roots
    mod 2^{e+2}, hence 2 mod 2^{e+1};
  - **p = 2, D = 4m** (m ≡ 2, 3 mod 4): b = 2b′ with b′² ≡ m (mod 2^e). That gives 1 solution for e = 1, and none for
    e ≥ 2, since squares mod 4 are 0 and 1.

  All of these are as stated.
- **The "exact" consequence** lists the a with 4a² ≥ n. At 4a² = n, c = a only for b = 0, so nothing is
  double-counted.
- **The mirror** agrees with S1 on 600 fundamental D with |D| ≤ 2·10⁵, with h by brute-force reduced forms:
  - ρ(a) equals the direct count of b on every a with 4a² < n;
  - the lower bound is never above h;
  - lower + the listed big-a forms = h, in every case.

**S2 (the class-order test).**
- **The genus bound.** ord(g) > M gives h ≥ M + 1. Genus theory gives |Cl[2]| = 2^{ω−1}, and ⟨g⟩ ∩ Cl[2] has order at
  most 2, so h ≥ |⟨g⟩Cl[2]| ≥ (M + 1)·2^{ω−2}.
- **The choice of M** gives h > N in both cases.
- **BSGS is sound.** Every k ∈ [1, M] is k = m·i − j with i = ⌈k/m⌉ ≤ t and j ∈ [0, m−1]. So g^k = 1 would put
  g^{mi} in the baby set. The separate baby check "g^j ≠ 1 for j < m" is redundant but harmless.
- **The mirror** checked h ≥ ord(g_p)·2^{ω−2} for the first four split p, using TRUE orders from bb's own
  composition:
  - no failures on 600 D;
  - the composition passes a Lagrange self-test (1,200 orders, all dividing h, up to 526).

**S3 (Jaswal Lemma 3.3).**
- **The counting.** au with a a P-smooth number ≤ Y/u, and u a product of the τ split primes in (P, z] with
  Ω(u) = k, so u ≤ z^k.
  - The number of such u with j distinct primes is C(τ, j)·C(k−1, j−1), and ρ(u) = 2^j.
  - The products au are distinct, and ρ ≥ 0.
- **The boundary.** Y ≤ √n/2 allows 4a² = n, where ρ still counts reduced forms (as in S1). And n = 4Y² is fundamental
  only for n = 4, which is excluded.
- **The mirror:** V(τ, z) ≤ h on 1,800 random (P ≤ 13, Y ≤ √n/2, z) triples, with no failure.

**S4 (the sieve).**
- **The steps are Jaswal's (1)–(3)** (jaswal.txt :577–591). The q_{8j} schedule and the 4096 limit affect only the
  running time, as he says, because every bound is at most the step-(3) sum.
- **The "n treated" set** covers every fundamental n:
  - n ≡ 3, 7, 11, 15 (mod 16) for D ≡ 1 (mod 4);
  - n ≡ 4 for m ≡ 1, and n ≡ 8 for m ≡ 2;
  - 9 ∤ n.
- **The DFS lower bound is sound.** Undecided primes are treated as inert, so W_partial ≤ W, since ρ ≥ 0. Counting a
  certified subtree's n exactly by residues, and checking the total against the direct count, is the right guard
  against losing coverage.

## Findings

**T1 (medium): fix validation (b).**
- **The problem.** STATEMENTS says the leftovers must be EXACTLY {n : −n fundamental, h ≤ N}, calling it "his test".
  But Jaswal's test (jaswal.txt :1372–1373) is one-directional: "every n with −n fundamental and h(−n) ≤ N must be
  left over".
- **Why equality can fail.** The sieve's best bound, step (3), counts only the forms with 4a² < n. A field with h
  slightly above N can keep Σρ ≤ N and stay over. Treated non-fundamental n (p² | n for p ≥ 5) can also stay over.
- **The criterion:**
  - (b1) REQUIRED, soundness: every fundamental n with h ≤ N, from BOTH range-(1) lists, is left over;
  - (b2) RECORDED: the remaining leftovers, each with its h, or "non-fundamental", and their count. Investigate only
    if a fundamental leftover with h > N has Σ_{4a²<n} ρ(a) > N, which would be a bug.

**T2 (low): S5 wording.** "If M ≥ 1, try S2 …; else take h exactly by S1" should read: "if S2 does not show h > N (no
split p < 2000, or every tried class has order ≤ M), take h exactly by S1".
- At N = 3500 and |D| < 2·10¹⁰, ω ≤ 10. So 2N/2^{ω−1} ≥ 7000/512 > 13, and M ≥ 1 always.

**T3 (low; implementation requirements, for KT-REC1):**
- **Canonical comparison in S2.** Classes must be compared by the CANONICAL reduced form, normalized so that b ≥ 0 when
  |b| = a or a = c, and the identity must be the canonical principal form. A missed collision would certify h > N
  falsely. The PARI second list would catch it, but add a unit test: BSGS orders against brute orders on about 10⁴
  random D.
- **Saturating arithmetic in V.** The products 2^j·C(τ, j)·C(k−1, j−1)·W must saturate (or use 128-bit) BEFORE the
  2⁴⁰ cap, so that no product wraps.
- **χ(q) for q | n.** For q > P with q | n, χ(q) = 0, which is not split. The incremental-residue code must not count
  it as split.

## Next

- The R2 write-up (R2_HECKE.md, d2665af5) is reviewed separately.
- After the C code: validation (a) (Jaswal's two Table-3 intervals, exact n-treated counts and the step-(3) counts),
  (b1)/(b2), (c), (d) and T3's unit tests come to bb before any full run.

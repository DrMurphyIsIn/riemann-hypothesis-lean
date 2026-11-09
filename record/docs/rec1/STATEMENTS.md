# REC-1: the statements our two programs implement (lead, 2026-10-25; for bb R5, BEFORE any code)

Notation. n = |D|, where D < 0 is a fundamental discriminant: the odd part of n is squarefree, and n ≡ 3 (mod 4),
n ≡ 4 (mod 16) or n ≡ 8 (mod 16). χ = χ_D. N is the bound; REC-1 uses N = 3500. Every statement below is CITED-READ
at the line given, and is re-proved where noted.

## S1. The reduced-form count (Jaswal Lemma 3.1, jaswal.txt:420-447; Watkins (2); Kimura Lemma 12)

- **The count.** h(D) is the number of reduced forms (a, b, c): |b| ≤ a ≤ c, with b ≥ 0 if |b| = a or a = c, and
  b² − 4ac = D. Every reduced form has 3a² ≤ n.
- **Fixed a.** For a given a, the forms are (a, b, (b² + n)/4a) with b ∈ (−a, a], b² ≡ D (mod 4a), c ≥ a, and b ≥ 0
  if c = a.
- **If 4a² < n.** Then c > a automatically, and the number of such b is ρ(a) = ∏ over p^e ∥ a of a local factor:
  - for odd p ∤ D, 1 + χ(p);
  - for odd p | D, 1 if e = 1 and 0 if e ≥ 2;
  - for p = 2 with D odd: 2 if D ≡ 1 (mod 8), that is n ≡ 7 (mod 8), and 0 otherwise;
  - for p = 2 with D even: 1 if e = 1 and 0 if e ≥ 2.
- **Consequences:**
  - (lower) h(D) ≥ Σ_{4a² < n} ρ(a);
  - (exact) h(D) = Σ_{4a² < n} ρ(a) + #{reduced forms with 4a² ≥ n}, where the second set is counted by listing b
    for each a with n/4 ≤ a² ≤ n/3.

I re-prove the local factors (Hensel and CRT, as in his proof) in the code comments. They are also the `mu` of our
vendored Sieve/Mu.lean with split exponent weight 2 and ramified exponent ≤ 1: the same function.

## S2. The class-order test (Jaswal Lemma 3.2, :449-468)

- **The bound.** If g ∈ Cl(D) has g^k ≠ 1 for 1 ≤ k ≤ M, then h ≥ M + 1. If ω(D) ≥ 2, then h ≥ (M + 1)·2^{ω−2}.
  - The reason is genus theory: |Cl[2]| = 2^{ω−1}, and ⟨g⟩ ∩ Cl[2] has order at most 2.
- **Choice of M.** M = N if ω = 1, and M = ⌊2N / 2^{ω−1}⌋ otherwise; then h > N.
- **How it is verified:** baby-step giant-step with m = ⌈√M⌉ and t = ⌈M/m⌉.
  - Check that g^j ≠ 1 for 1 ≤ j < m, and that g^{mi} ∉ {g⁰, …, g^{m−1}} for 1 ≤ i ≤ t.
  - Classes are compared by their reduced (a, b).
- **The classes tried.** g = g_p, the class of (p, b_p, (b_p² + n)/4p), for the first four primes p < 2000 with
  χ(p) = 1. Here b_p² ≡ D (mod 4p), and b_p = 1 for p = 2.
- **Arithmetic.** Composition is NUDUPL/NUCOMP or Cohen 5.4.7, followed by reduction (Cohen 5.4.2).

## S3. The class-level bound (Jaswal Lemma 3.3, :537-560; it extends Kimura §5 test (iii))

- **Setting.** D < −4 is fundamental, 1 ≤ Y ≤ √n/2, and P is a prime. W(x) is the sum of ρ(a) over 1 ≤ a ≤ x with
  all prime factors ≤ P. Let z > P, and let T be τ primes in (P, z] with χ(q) = 1.
- **The bound.** h(D) ≥ V(τ, z) = W(Y) + Σ_{k≥1} W(Y/z^k) Σ_{j=1}^{k} 2^j C(τ, j) C(k−1, j−1).
- **Properties used:**
  - V(0, z) = W(Y);
  - V is nondecreasing in τ;
  - W depends only on the splitting types of the p ≤ P, hence only on n mod Q = 16·9·∏_{5≤p≤P} p.

## S4. The sieve procedure for range (3) (Jaswal §3.2, :561-591, and Appendix A.6, Table 3)

- **The intervals.** Jaswal's Table 3 intervals, the same eleven, covering [2⁴⁰, 1,606,926,912,624,720], with his P
  (19, 23 or 29) and Y = ⌊√⌊A/4⌋⌋.
- **The n treated.** Every n in the interval with n mod 16 ∈ {3, 7, 11, 15, 4, 8} and 9 ∤ n. That is a superset of the
  fundamental ones; certifying a non-fundamental n is harmless.
- **The steps:**
  - **(1)** Per class mod Q: if W(Y) > N, the whole class is certified.
  - **(2)** Per n: for each j ≥ 1 with q_{8j} < 4096, τ_j counts the split primes among the first 8j primes > P. If
    V(τ_j, q_{8j}) > N for some j, n is certified. As Jaswal does, a threshold table "least τ ≤ min(8j, 254) with
    V(τ, q_{8j}) > N" is precomputed per (pattern, j), and V's sums are capped at 2⁴⁰.
  - **(3)** Per n: Σ_{4a² < n} ρ(a), stopping once it exceeds N.
  - **Left over:** any n left is written out. The sieve must leave none, and KT-REC1 requires that; else a leftover is
    settled by S1 exact.
- **Implementation (ours; it shares no code with his).**
  - **Class enumeration.** Step (1) runs as a DFS over the primes 2, 3, 5, …, P, branching on residues.
    - At each node it computes a LOWER bound W_partial, with only the decided primes allowed and the undecided ones
      treated as inert. It is a lower bound because ρ ≥ 0 and adding primes only adds terms.
    - If W_partial(Y) > N, the whole subtree is certified without enumerating its classes, and its n are counted
      exactly by residue arithmetic.
    - Only the leaves left undecided are iterated per n, along n ≡ r (mod Q) through the interval. χ(q) for q > P is
      tracked by incremental residues, with no division per n.
  - **Count check.** Per interval, #n treated (summed over certified subtrees and leaves) must EQUAL the direct count
    #{n ∈ I : n mod 16 ∈ S, 9 ∤ n}, as in Jaswal.

## S5. The range-(1) procedure (Jaswal §3.1, :475-505) at N = 3500, for every n < 19,800,000,000

- **Per fundamental D:**
  - compute ω(D), and set M = N if ω = 1, ⌊2N/2^{ω−1}⌋ otherwise;
  - if M ≥ 1, try S2 with the first four split primes p < 2000;
  - else take h exactly by S1 (exact) and record (n, h) when h ≤ N.
- **Cost:**
  - **S1 exact.** a ≤ √(n/3) < 81,240, so a smallest-prime-factor table to 81,240 and χ(p) for the about 8,000 primes
    p ≤ 81,240 per D give ρ(a) multiplicatively. That is about 0.5 ms per D (ESTIMATE).
  - **Overall.** About 5·10⁷ D need it, about 7 core-h; the S2 tests cost about 10 core-h.
- **Second method.** PARI qfbclassno over every fundamental D, already RUNNING (p2/run_list.py d1d7fc20, 14
  workers). The two lists must be identical. Also:
  - the fundamental count must be 6,018,478,352 (Jaswal :247);
  - the h ≤ 3000 sublist must match Jaswal's L by SHA-256;
  - the h ≤ 2000 sublist must match Kimura's list.

## Validation before any full run

- **(a) Range (3), N = 3000.** On [2⁴⁰, 2⁴¹) and [2⁴¹, 2⁴²) with his P and Y, the number of n reaching step (3)
  should equal his Table 3 column: 94,581 and 764. That holds if we follow his step (2) schedule exactly. A mismatch
  is investigated, not waved through. The number of n treated (366,503,875,925 and 733,007,751,850) must match
  exactly.
- **(b) Below 2·10¹⁰.** On intervals with N ∈ {30, 100, 1000, 3000}, the leftovers of S4's steps (1)–(3) must be
  EXACTLY {n : −n fundamental, h ≤ N}. These come from both of our range-(1) lists. This is his test.
- **(c) Two implementations of the bit and residue logic.** The class DFS against a brute per-n W evaluation on
  random n, and step (2) incremental residues against direct Kronecker symbols.
- **(d) Cross-runs of Jaswal's and Kimura's own programs** (Zenodo 23546913; cln-imq-2k v1.4), where their bound is a
  parameter.

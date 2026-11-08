# QC-1 track Q2: the toric combinatorics of P_{x,y}, exact

Date 2026-10-17, **revision 2** (applies bb's REVIEW_Q2.md, md5 b1bbb9b6, B1–B4 and W1–W4; pre-edit copy out/toric_pre_rev2.md,
md5 215a2befffad3b24d507d0b28e8b6cea; scored against KT-QC1 v2 = PLAN.md Addendum 1, in particular QK10 at :198–200). Agent qc1-Q2. Brief: qc1/PLAN.md (md5 e8e37c1247a0bc44c28a3f863d18b742), track "Q2 (the toric
combinatorics, exact)". Read: PLAN.md to EOF; CORE.md v2026-10-15.11; ff1/gates/gate0.md; KT-FF1 v2 =
ff1/PLAN.md Addenda 5–6 (:170–288); [auditor's tree]/bs_template/BS_TEMPLATE_2026-10-12.md (with Correction :82–89 and
the FF-1 addendum); ff1/E/lemma_z.md rev 3. AI work, not reviewed. **conjecture1_proved = False. Nothing here is
progress on RH.** Labels: PROVED / COMPUTED (out/*.py → *.log, *.json, *.txt; exact integer arithmetic for every count) /
CITED-READ (page text or page images in out/sources/) / CITED-SECOND / CITED-ABS / FROM MEMORY / CONJECTURED.

## 0. One-screen answer

1. **Counts (COMPUTED, exact, brute-force checked to x = 2·10⁶).** #(P_{x,y} ∩ Z^n) = Ψ(x, y) and #(mP ∩ Z^n) = Ψ(x^m, y) by
   unique factorisation (PROVED, trivial). Interior of P (all k_p ≥ 1, strict inequality) = y-smooth n < x divisible by the
   primorial P(y) = Π_{p≤y} p, i.e. Ψ(⌊(x−1)/P(y)⌋, y) (PROVED). Tables in §2 for x = 10^k, y = c·log x, c ∈ {1/2, 1, 2}.
   At c = 1/2 the interior count grows (24 → 5,775,144 for k = 3 → 24); at c = 1 it **oscillates** (9, 19, 28, 30, 28, 131, 106,
   73, 39, 221, 895, 530, 270, 1184, 4254, 2331, 1068, 418) because it equals Ψ(e^{log x − θ(log x)}-ish, log x); at c = 2 it is
   **0 at every k ≥ 2**. The Newton-polytope interior (Khovanskii's genus, §6) is smaller than the interior of P by 1–10 points
   in every case computed (c = 1/2, k ≤ 14; LP + qhull agree).
2. **Growth law (CITED-READ, then PROVED from it).** de Bruijn 1966 as stated in Hildebrand–Tenenbaum 1993, Theorem 1.4 (page
   image out/sources/ht_p-09.png): uniformly for x ≥ y ≥ 2, log Ψ(x,y) = Z{1 + O(1/log y + 1/log₂x)}, Z = (log x/log y)·
   log(1 + y/log x) + (y/log y)·log(1 + log x/y). Hence for y = c·log x: log Ψ = κ(c)·(log x/log log x)(1 + O(1/log log x)),
   **κ(c) = (1+c) log(1+c) − c log c**; de Bruijn's constant for Ψ(x, log x) is **κ(1) = 2 log 2 = log 4 = 1.3863…** (also Erdős,
   CITED-SECOND via Moree §4.4). For the interior at c < 1, log #int = **H(c)·log x/log log x·(1+o(1))**, H(c) = −c log c −
   (1−c) log(1−c) (binary entropy in nats; H(1/2) = log 2), PROVED from Theorem 1.4 plus the prime number theorem θ(y) ~ y
   (an elementary proof exists; the PNT is used, not the zeros). A naive FIT to the exact counts gives 1.36 (c = 1/2) and 1.74
   (c = 1) in these units at x ≤ 10^24, far from κ: the O(1/log y) term is 20–25% there (column log Ψ/Z ≈ 1.18–1.25). The
   theorem fixes the limit; the fit does not.
3. **Window verdict (for the COUNT; the genus question is item 6).** c < 1: the interior count is unbounded, e^{o(log x)}, and
   ≫ log log log x — inside the corrected window (BS_TEMPLATE :84–85), above the polylog band g ≤ log²x/(16π) that Schoenfeld makes
   sufficient (BS_TEMPLATE :41–42), and PROVED without the zeros. c = 1: no growth law; 0 ≤ #int < e^{log x − θ(log x)}; it is
   e^{o(log x)} by the PNT; lim sup #int = ∞ AND #int = 0 for infinitely many x, both from Littlewood's Ω± for θ(y) − y, whose proof
   uses the zeros — so unboundedness is true along a subsequence but **not proved without the zeros** (B2). c > 1: #int = 0 once
   θ(c log x) > log(x − 1); for c = 2 that is every x ≥ 245 (θ(y) > y/2 for y ≥ 11; exact to 10⁷, FROM MEMORY beyond); for general
   c > 1 the threshold depends on c and grows as c → 1⁺ (B3). The lead's row "about Ψ(x^{1−c}, c log x) = e^{Θ(log x/log log x)}" is right for c < 1 (constant H(c))
   and wrong for c ≥ 1.
4. **Toric RR / Ehrhart (READ + PROVED).** P_{x,y} is an irrational simplex (facet normal (log p)_p, Q-linearly independent by
   unique factorisation): no rational fan, hence **no toric variety and no Riemann–Roch has P as its polytope**; Ehrhart's theorem
   does not apply and m ↦ Ψ(x^m, y) is not a polynomial (COMPUTED: (n+1)-st differences ≠ 0). The lattice polytope Q_{x,y} =
   conv(P ∩ Z^n) does carry toric RR, h⁰(X_Q, O(mD_Q)) = L_Q(m) (Ehrhart polynomial; COMPUTED differences vanish), but
   **L_Q(m) < Ψ(x^m, y) for every m ≥ 2 computed** (e.g. 138 vs 142, 2043 vs 2053). The design's "dilation by m counts y-smooth
   integers ≤ x^m" holds for the polytope with no RR and fails for the polytope with one. What replaces Ehrhart: Buchstab's exact
   recursion; for fixed y the volume asymptotic only in Ennola's range y ≤ (log x)^{1/2} (HT Thm 1.5, READ); at y ≍ log x the
   dimension π(y) grows with the scale, the volume is not even the right order (table), and the count is the saddle-point /
   Rankin regime of Theorem 1.4 and HT Theorem 1.6.
5. **Khovanskii (CITED-READ, out/sources/1978-Faa-1-english.pdf).** For X ⊂ (C∖0)^n a nondegenerate hypersurface f = 0 with
   full-dimensional Newton polyhedron Δ and X̄ its closure in a sufficiently complete projective toric compactification: X̄ is
   connected, h^{p,0}(X̄) = 0 for 0 < p < n−1, and the **geometric genus p(X̄) = h^{n−1,0}(X̄) = B⁺(Δ)**, the number of integral
   points interior to Δ; every holomorphic (n−1)-form is a Poincaré residue P·dz/(f·z₁⋯z_n) with Δ(P) strictly inside Δ (§2
   Assertion; "discovered by Hodge"). Also his Theorem 2: E(X) = (−1)^{n−1} n!·V(Δ) (Kouchnirenko). **Verdict on the invariant:**
   B⁺(Δ) is the arithmetic/geometric genus (the RR constant term and h⁰(K_X̄)); for n = 2 it is also b₁/2, the number of Frobenius
   eigenvalue pairs, which is what Weil/BS's "2g" is. For n ≥ 3 the middle cohomology has dimension of order n!·V(Δ) ≈ x^{c−o(1)}
   here (COMPUTED: log(n! vol P)/log x = 0.55–0.63 at c = 1/2, 0.72–0.97 at c = 1), i.e. **e^{Θ(log x)}, outside the window**; the
   interior-point genus is the h^{n−1,0} corner of it. The genus that fits the window numerically is the wrong invariant for a
   BS-type eigenvalue bound. Also, the RR that counts y-smooth integers lives on the n-dimensional ambient X_Q (genus 0), the genus
   on the (n−1)-dimensional hypersurface; on the hypersurface the dimension count is L_Q(m) − L_Q(m−1), a polynomial of degree n−1
   in m, not BS's linear deg D + 1 − g.
6. **KT-FF1 v2 items 4, 5a, 5b (on paper, §7).** Item 4 PASS (every parameter exhibited and defined without the zeros; the growth
   proofs are Rankin/Stirling + elementary PNT). Item 5a: PASS as a toric RR on X_{Q_{x,y}} with the degree m free; **FAIL for the
   arithmetic reading** the design needs (the degree-m count is L_Q(m), not Ψ(x^m, y); the RR is on the ambient variety, not on the
   genus-carrying hypersurface; Ψ(x^m, y) is the lattice count of a different polytope Q_{x^m,y}, degree tied to scale — FF-1's
   missing piece (i) again). **Item 5b FAILS at every c under KT-QC1 v2 QK10** (PLAN :198–200: the genus must be the one in M's own
   Riemann–Roch / Stepanov dimension count, on the polytope M actually uses): the RR of 5a lives on the ambient X_Q, genus 0; on the
   hypersurface the dimension count L_Q(m) − L_Q(m−1) has degree n−1 in m and no −g term; the Weil/BS-relevant invariant is the
   middle Betti number ≈ x^{c−o(1)}. What survives at c < 1 is a **count** l*(Q_{x,y}) = e^{(H(c)+o(1)) log x/log log x}, defined and
   bounded without the zeros — new on the record, but not a genus of M's RR and not a 5b pass. At c = 1 the FAIL is 5b's
   "proved without the zeros" clause (lim sup = ∞ and = 0 infinitely often, both via Littlewood); at c > 1 the count is identically
   0 beyond a c-dependent threshold (the genus-0 death, BS_TEMPLATE :36–38). Further (B1): Q_{x,y} is the Newton polytope of the
   naive y-smooth truncation; a Lee–Yang M has box support D(n_top) (Q4 density_product.md Prop 2 :145–159, PROVED there; bb's QL1,
   REVIEW_KTQC1 :42, unrefereed), so l*(Q_{x,y}) is the genus of a hypersurface whose polynomial is not Lee–Yang, i.e. not M's
   polytope either. Recommendation to the lead: the toric model supplies a window-sized number but no window-sized genus in the
   sense item 5 needs.

## 1. Setting, and the three "interiors"

L := log x, y = c·L, n := π(y), primes p₁ < … < p_n ≤ y. P = P_{x,y} = {k ∈ R^n_{≥0} : Σ k_p log p ≤ L}, a simplex with vertices 0
and (L/log p)·e_p. Facts (PROVED, elementary):

- **(F1) Lattice points = smooth integers.** k ↦ n(k) = Π p^{k_p} is a bijection P ∩ Z^n → {n ≤ x : P⁺(n) ≤ y}, so #(P ∩ Z^n) =
  Ψ(x, y) (unique factorisation: injective; the inequality is log n ≤ L). Dilation: mP = P_{x^m, y}, so #(mP ∩ Z^n) = Ψ(x^m, y).
- **(F2) Irrationality.** For n ≥ 2 the facet normal (log p)_{p≤y} has Q-linearly independent coordinates (Σ a_p log p = 0 with
  a_p ∈ Z gives Π p^{a_p} = 1, so all a_p = 0). P is not a rational polytope. Consequence: a level set Σ k_p log p = t contains at
  most one lattice point; the top facet of P contains exactly one iff x is y-smooth (as for x = 10^k, y ≥ 5), namely k(x).
- **(F3) Interior of P.** int P ∩ Z^n = {k : k_p ≥ 1 ∀p, Σ k_p log p < L} = {n < x : P(y) | n, P⁺(n) ≤ y}, so for integer x
  #(int P ∩ Z^n) = Ψ(⌊(x−1)/P(y)⌋, y) (0 if P(y) > x−1). Note log((x−1)/P(y)) = L − θ(y) + O(1/x), θ = Chebyshev's θ.
- **(F4) The Newton polytope.** Q = Q_{x,y} := conv(P ∩ Z^n) ⊊ P is a lattice polytope; it is the Newton polytope of every Laurent
  polynomial whose support is the full set P ∩ Z^n (e.g. the naive y-smooth Dirichlet polynomial Σ_{n≤x, P⁺(n)≤y} a_n z^{k(n)} with
  all a_n ≠ 0, which is Q1's first truncation). A sparser model (smoothed with vanishing coefficients) has a smaller Newton
  polytope and a smaller interior; a mollified model D·M has support S·S_M ⊇ S, hence a larger one (W1). A Lee–Yang model has box
  support D(n_top) (Q4 Prop 2; bb's QL1), a different polytope again (§7). int Q ∩ Z^n ⊆ int P ∩ Z^n, and the two differ (§2).
- **(F5) Which count is which genus.** #(int P ∩ Z^n) is the quantity the lead's table calls "about Ψ(x^{1−c}, c log x)"; it is
  the interior count of an irrational polytope, which no Ehrhart reciprocity and no toric variety sees (§5). #(int Q ∩ Z^n) =:
  l*(Q) is Khovanskii's B⁺(Q), the geometric genus of a nondegenerate hypersurface with Newton polytope Q (§6). The two differ by a
  small boundary layer (points of int P on the upper hull of Q).

## 2. Exact counts (COMPUTED; out/count_smooth.py → counts.json, counts.log; out/newton_interior.py → newton_interior.log;
out/brute_check.py: agreement with a largest-prime-factor sieve for all (x, y) tested up to x = 2·10⁶, including interiors)

Columns: Ψ(x,y) = #(P ∩ Z^n); Ψ(x², y), Ψ(x³, y) = #(2P ∩ Z^n), #(3P ∩ Z^n) (the degree-m counts at the SAME y); int P; int Q
(LP test against the maximal elements, cross-checked by qhull where both ran: 11/11 agree); L − θ(y) (sign decides whether int P
is empty); n!·vol(P) = Π_p (L/log p); log Ψ / Z (de Bruijn's Z, §3). "-" = not computed (cost budget 4·10⁷ points, or LP run
still in progress when this memo was cut; the log is the record).

**c = 1/2** (y = ½ log x)

| k | n = π(y) | Ψ(x,y) | Ψ(x²,y) | Ψ(x³,y) | int P | int Q | L − θ(y) | n! vol(P) | log Ψ / Z |
|---|---|---|---|---|---|---|---|---|---|
| 2 | 1 | 7 | 14 | 20 | 6 | - | +3.912 | 6.64 | - |
| 3 | 2 | 40 | 142 | 306 | 24 | 21 | +5.116 | 62.7 | 0.693 |
| 4 | 2 | 67 | 244 | 534 | 45 | 43 | +7.419 | 111 | 0.730 |
| 5 | 3 | 313 | 2053 | 6466 | 127 | 126 | +8.112 | 1.25e+03 | 0.915 |
| 6 | 3 | 507 | 3429 | 10917 | 241 | 236 | +10.414 | 2.15e+03 | 0.913 |
| 7 | 4 | 2155 | 25861 | 118271 | 557 | 553 | +10.771 | 2.83e+04 | 1.041 |
| 8 | 4 | 3427 | 42487 | 196597 | 1057 | 1047 | +13.074 | 4.83e+04 | 1.028 |
| 9 | 4 | 5194 | 66061 | 308575 | 1831 | 1825 | +15.376 | 7.73e+04 | 1.011 |
| 10 | 5 | 20193 | 449849 | 3004075 | 3641 | 3635 | +15.281 | 1.13e+06 | 1.102 |
| 11 | 5 | 30524 | 699826 | 4724166 | 6462 | 6458 | +17.583 | 1.82e+06 | 1.084 |
| 12 | 6 | 114831 | 4573071 | 43972415 | 11598 | 11592 | +17.321 | 3.03e+07 | 1.160 |
| 13 | 6 | 173077 | 7112760 | 69213627 | 21017 | 21011 | +19.624 | 4.9e+07 | 1.142 |
| 14 | 6 | 254065 | 10732089 | - | 36064 | 36060 | +21.926 | 7.65e+07 | 1.124 |
| 15 | 7 | 919814 | 67105737 | - | 59897 | - | +21.396 | 1.41e+09 | 1.186 |
| 16 | 7 | 1351182 | 101585715 | - | 105217 | - | +23.698 | 2.22e+09 | 1.169 |
| 17 | 8 | 4791093 | - | - | 161921 | - | +23.056 | 4.5e+10 | 1.224 |
| 18 | 8 | 7039193 | - | - | 290285 | - | +25.359 | 7.12e+10 | 1.208 |
| 19 | 8 | 10159603 | - | - | 499763 | - | +27.662 | 1.1e+11 | 1.192 |
| 20 | 9 | 35195450 | - | - | 730296 | - | +26.829 | 2.43e+12 | 1.240 |
| 21 | 9 | 50872227 | - | - | 1283833 | - | +29.131 | 3.77e+12 | 1.224 |
| 22 | 9 | 72464493 | - | - | 2181564 | - | +31.434 | 5.73e+12 | 1.209 |
| 23 | 9 | 101837746 | - | - | 3597309 | - | +33.736 | 8.54e+12 | 1.195 |
| 24 | 9 | 141340075 | - | - | 5775144 | - | +36.039 | 1.25e+13 | 1.180 |

**c = 1** (y = log x)

| k | n = π(y) | Ψ(x,y) | Ψ(x²,y) | Ψ(x³,y) | int P | int Q | L − θ(y) | n! vol(P) | log Ψ / Z |
|---|---|---|---|---|---|---|---|---|---|
| 2 | 2 | 20 | 67 | 142 | 9 | - | +2.813 | 27.8 | 0.717 |
| 3 | 3 | 86 | 507 | 1530 | 19 | - | +3.507 | 269 | 0.899 |
| 4 | 4 | 338 | 3427 | 14672 | 28 | - | +3.863 | 3.02e+03 | 1.013 |
| 5 | 5 | 1197 | 20193 | 120895 | 30 | - | +3.768 | 3.54e+04 | 1.085 |
| 6 | 6 | 4106 | 114831 | 958460 | 28 | - | +3.506 | 4.74e+05 | 1.141 |
| 7 | 6 | 8289 | 254065 | 2202871 | 131 | - | +5.808 | 1.2e+06 | 1.123 |
| 8 | 7 | 26809 | 1351182 | 16286197 | 106 | - | +5.278 | 1.73e+07 | 1.163 |
| 9 | 8 | 85411 | 7039193 | 117635672 | 73 | - | +4.636 | 2.78e+08 | 1.198 |
| 10 | 9 | 263529 | 35195450 | - | 39 | - | +3.803 | 4.74e+09 | 1.227 |
| 11 | 9 | 495412 | 72464493 | - | 221 | - | +6.105 | 1.12e+10 | 1.207 |
| 12 | 9 | 892644 | 141340075 | - | 895 | - | +8.408 | 2.45e+10 | 1.187 |
| 13 | 10 | 2654015 | - | - | 530 | - | +7.343 | 4.47e+11 | 1.212 |
| 14 | 11 | 7826886 | - | - | 270 | - | +6.212 | 8.81e+12 | 1.234 |
| 15 | 11 | 13723431 | - | - | 1184 | - | +8.514 | 1.88e+13 | 1.216 |
| 16 | 11 | 23398127 | - | - | 4254 | - | +10.817 | 3.83e+13 | 1.198 |
| 17 | 12 | 67649403 | - | - | 2331 | - | +9.509 | 8.08e+14 | 1.218 |
| 18 | 13 | 192550658 | - | - | 1068 | - | +8.098 | 1.79e+16 | 1.237 |
| 19 | 14 | 544770301 | - | - | 418 | - | +6.639 | 4.21e+17 | 1.253 |

**c = 2** (y = 2 log x)

| k | n = π(y) | Ψ(x,y) | Ψ(x²,y) | Ψ(x³,y) | int P | int Q | L − θ(y) | n! vol(P) | log Ψ / Z |
|---|---|---|---|---|---|---|---|---|---|
| 2 | 4 | 46 | 338 | 1273 | 0 | 0 | −0.742 | 189 | 0.967 |
| 3 | 6 | 242 | 4106 | 27365 | 0 | 0 | −3.402 | 7.41e+03 | 1.093 |
| 4 | 7 | 945 | 26809 | 250420 | 0 | 0 | −3.933 | 1.35e+05 | 1.135 |
| 5 | 9 | 4298 | 263529 | 4254753 | 0 | 0 | −7.710 | 9.26e+06 | 1.194 |
| 6 | 9 | 11654 | 892644 | 16038303 | 0 | 0 | −5.408 | 4.78e+07 | 1.178 |
| 7 | 11 | 48366 | 7826886 | 240719434 | 0 | 0 | −9.906 | 4.3e+09 | 1.217 |
| 8 | 11 | 118599 | 23398127 | - | 0 | 0 | −7.604 | 1.87e+10 | 1.198 |
| 9 | 13 | 467495 | 192550658 | - | 0 | 0 | −12.626 | 2.19e+12 | 1.229 |
| 10 | 14 | 1408465 | - | - | 0 | 0 | −14.084 | 5.26e+13 | 1.233 |
| 11 | 15 | 4161322 | - | - | 0 | 0 | −15.632 | 1.31e+15 | 1.237 |
| 12 | 16 | 12036382 | - | - | 0 | 0 | −17.299 | 3.37e+16 | 1.240 |
| 13 | 17 | 34188650 | - | - | 0 | 0 | −19.074 | 8.92e+17 | 1.242 |
| 14 | 18 | 96266332 | - | - | 0 | 0 | −20.883 | 2.46e+19 | 1.244 |
| 15 | 19 | 267160297 | - | - | 0 | 0 | −22.785 | 7.01e+20 | 1.246 |

(At c = 2, int Q = 0 follows from int Q ⊆ int P = ∅, no LP needed.) Remarks on the tables:

- **int P vs int Q.** The difference (3, 2, 1, 5, 4, 10, 6, 6, 4, 6, 6, 4 for k = 3..14 at c = 1/2) is the number of points of
  int P lying on the upper hull of Q. Examples (COMPUTED): at x = 10³, y = 3.45 the three are n = 768 = 2⁸·3, 864 = 2⁵·3³,
  972 = 2²·3⁵ (exponent vectors (8,1), (5,3), (2,5), all on the upper edge 2k₂ + 3k₃ = 19 of Q, whose upper hull is
  (9,0)–(8,1)–(2,5)–(0,6); they are inside P since 8 log 2 + log 3 = 6.64 < log 1000 = 6.91, etc.); at x = 10⁶,
  y = 6.91 the five are 843750, 911250, 937500, 983040, 984150. The genus l*(Q) is thus Ψ(⌊(x−1)/P(y)⌋, y) minus a boundary layer
  that stayed ≤ 10 in every computed case; the growth law of §3 applies to both (sandwich in §3).
- **The dilations.** Read the Ψ(x², y), Ψ(x³, y) columns as the lattice counts of 2P and 3P at fixed y; they are the Ehrhart-type
  data for P and are compared with the true Ehrhart polynomial of Q in §5.
- **The volume.** n!·vol(P) = Π_p (L/log p) runs from 10³ to 10^{13} (c = 1/2) and to 10^{21} (c = 2), against Ψ ≤ 5·10⁸: at
  y ≍ log x the volume is not the right order of the lattice count in either direction (vol(P) = n! vol/n! is far too small, the
  normalised volume far too large). log(n! vol P)/log x: 0.55–0.63 (c = 1/2), 0.72–0.97 (c = 1), 1.14–1.39 (c = 2), consistent
  with n! vol(P) = x^{c − o(1)} (PROVED: log Π_p (L/log p) = π(y)(log L − log log y) + O(π(y)/log y) = cL(1 − O(log log L/log L))).

## 3. The growth law: READ, then PROVED from the source

**Theorem (de Bruijn 1966; CITED-READ from Hildebrand–Tenenbaum, J. Théor. Nombres Bordeaux 5 (1993) 411–484, Theorem 1.4,
(1.15)–(1.16), page image out/sources/ht_p-09.png; "his result, in a slightly more precise form due to Tenenbaum (1990a, Theorem
III.5.2)".)** Uniformly for x ≥ y ≥ 2,

    log Ψ(x, y) = Z · {1 + O(1/log y + 1/log₂ x)},   Z = Z(x,y) = (log x/log y)·log(1 + y/log x) + (y/log y)·log(1 + log x/y).

HT: "The proof of this result is completely elementary. The upper bound is deduced from Rankin's inequality (1.3) with an optimal
choice of the parameter σ. The lower bound is based on the elementary inequality (1.17) Ψ(x,y) ≥ C(k+ℓ, ℓ) … together with a lower
bound for the right-hand side obtained by Stirling's formula" (ht_p-09.png; the k-tuple argument is the lattice-point picture
itself, ht_p-10.png). The same statement, with an extra removable 1/u in the error, is Moree's Theorem 5 (arXiv:1212.1579 §4.4,
CITED-READ, out/sources/debruijn_enchanter_1212.1579.txt :911–925), who also records Erdős [his ref. 42]: log Ψ(x, log x) ~
(log 4)·log x/log log x (CITED-SECOND). The primary source, de Bruijn, Indag. Math. 28 (1966) 239–247, was not fetched; the two
independent READ secondary statements agree.

**Corollary A (PROVED from the theorem).** For y = c·L, L = log x, c > 0 fixed: log y = log L + log c and

    Z = (L/log y)·[log(1+c) + c·log(1 + 1/c)] = κ(c)·L/(log L + log c),   κ(c) := (1+c) log(1+c) − c log c,

so log Ψ(x, c log x) = κ(c)·(log x/log log x)·(1 + O(1/log log x)). Values: κ(1/2) = (3/2)log(3/2) + (1/2)log 2 = 0.9548;
**κ(1) = 2 log 2 = log 4 = 1.386294** (de Bruijn's constant for Ψ(x, log x), as asked); κ(2) = 3 log 3 − 2 log 2 = 1.9095. In
words: Ψ(x, log x) = x^{(log 4 + o(1))/log log x}; it is x^{o(1)} and e^{Θ(log x/log log x)}.

**Corollary B (PROVED from the theorem + PNT).** For c < 1, #(int P ∩ Z^n) = Ψ(⌊(x−1)/P(y)⌋, y) with log((x−1)/P(y)) = L − θ(y)
+ O(1/x) = (1 − c + o(1))·L by θ(y) ~ y (the prime number theorem; elementary proofs exist, Erdős–Selberg 1949, FROM MEMORY/
standard — the zeros are not used). Apply the theorem at (x' , y) with log x' = (1−c+o(1))L, y = cL = (c/(1−c))(1+o(1)) log x':

    log #int P = Z(x', y)(1 + o(1)) = (L/log L)·[(1−c) log(1/(1−c)) + c log(1/c)]·(1+o(1)) = H(c)·(log x/log log x)·(1+o(1)),

H(c) := −c log c − (1−c) log(1−c); H(1/2) = log 2 = 0.6931, H(c) → 0 as c → 1. **The same law for l*(Q) is PROVED by a sandwich
(B4):** upper bound l*(Q) ≤ #int P (int Q ⊆ int P); lower bound: every k with all k_p ≥ 1 and n(k)·p_n ≤ x has k ± e_p ∈ P ∩ Z^n
for all p, so k is interior to the cross-polytope conv{k ± e_p} ⊆ Q; these are Ψ(⌊x/(P(y)·p_n)⌋, y) points, and log(x/(P(y)p_n)) =
L − θ(y) − log p_n = (1−c+o(1))L again, so the lower bound has the same exponent H(c). Hence
**l*(Q_{x, c log x}) = e^{(H(c)+o(1)) log x/log log x} for c < 1, PROVED** (given Theorem 1.4 and the PNT). Only the SIZE of the
boundary layer #int P − l*(Q) (≤ 10 in every case run) is COMPUTED, not proved. For c = 1 and c > 1 see §4.

**COMPUTED check and a caution about fitting (out/growth_fit.py → growth_fit.txt).** log Ψ / Z = 1.18–1.25 at the largest x in all
three columns, drifting down slowly: the relative error O(1/log y) is 20–25% at y ≤ 70, as the theorem allows. In the units
log x/log log x the exact counts give 1.36 (c = 1/2, k = 24), 1.74 (c = 1, k = 19), 1.99 (c = 2, k = 15), against κ = 0.955, 1.386,
1.910; for the interior at c = 1/2 the fitted exponent is 1.13 against H(1/2) = 0.693, the gap being mostly θ(y)/y = 0.70 at y =
27.6 (L − θ(y) = 36.0 instead of (1−c)L = 27.6). **A fit at reachable x would report the wrong constants by 40–60%**; the constants
are fixed by the theorem, not by the data. The order e^{Θ(log x/log log x)} is visible in the data; the constant is not.

## 4. The genus window, by c (BS_TEMPLATE :31–52 and its Correction :82–89, READ)

The template's window, as corrected: a BS-type bound |ψ(x) − x| ≤ (2g(x)+1)√x needs g unbounded (Littlewood: g = Ω(log log log x))
and g = e^{o(log x)} (then ψ − x ≪ x^{1/2+ε} for all ε, RH-equivalent); g ≤ log²x/(16π) is sufficient, not necessary.

| c | g(x) := l*(Q_{x, c log x}) (≈ #int P) | unbounded? | e^{o(log x)}? | beats Littlewood? | proved without zeros? |
|---|---|---|---|---|---|
| c < 1 | e^{(H(c)+o(1)) log x/log log x} | yes | yes | yes, by far (it is x^{o(1)} but super-polylog) | yes: Rankin + Stirling (de Bruijn) + elementary PNT |
| c = 1 | 0 ≤ g < e^{L − θ(L)}, L = log x; no growth law; oscillates (table) | **lim sup g = ∞, but g = 0 for infinitely many x**: g = 0 whenever θ(L) ≥ log(x−1), which happens for infinitely many x (Littlewood Ω₊ for θ(y) − y — CITED, uses the zeros); along another sequence g → ∞ (ψ − y = Ω₋(√y log₃y) gives L − θ(L) ≥ √L for infinitely many L, and Ψ(e^{√L}, L) ≥ √L/log 2). Not unbounded along the scales in the uniform sense; unbounded along a subsequence | yes (PNT: L − θ(L) = o(L)) | not uniformly: g = 0 infinitely often | e^{o(log x)}: yes (PNT). **Unboundedness: NOT proved without the zeros** — both the lim sup = ∞ and the g = 0 infinitely often come from Littlewood (B2). This clause is the 5b failure at c = 1 |
| c > 1 | 0 once θ(c log x) > log(x−1), i.e. θ(y) > y/c at y = c log x; true for all large y (PNT, or explicit Chebyshev bounds), with a **c-dependent threshold that grows as c → 1⁺** (B3). For c = 2: 0 for all x ≥ 245 | no | trivially | no: the genus-0 death (BS_TEMPLATE :36–38) | — |

Details for c > 1: int P = ∅ iff P(y) > x − 1 iff θ(cL) > log(x−1), i.e. (up to O(1/x)) θ(y) > y/c at y = cL. For fixed c > 1
this holds for all y ≥ y₀(c) by the PNT (or by Chebyshev's elementary lim inf θ(y)/y ≥ 0.92129 once c ≥ 1.09, E rev 3 §3.2), and
y₀(c) → ∞ as c → 1⁺ (θ(y) − y is negative throughout the computed range and y/c → y). The explicit statement below is for c = 2
only (B3). c = 2 (COMPUTED + one FROM-MEMORY citation): int P = ∅ iff θ(2L) > log(x−1). θ(y) − y/2 > 0 for
every real y ∈ [11, 10⁷] (exact: the minimum over each prime gap [p, p') is at the right end; the only failure in [9.2, 11) is
y ∈ [10.69, 11), where θ = log 210 = 5.347 < y/2; so one interior point, n = 210, exists for x ∈ [211, 245)). For y > 10⁷ any
explicit Chebyshev-type bound θ(y) > 0.9y suffices, e.g. Rosser–Schoenfeld 1962 (θ(y) > y(1 − 1/(2 log y)) for y ≥ 563; FROM
MEMORY, threshold not re-checked). On the grid x = 10^k, k ≥ 2, int P = ∅ exactly (table), and l*(Q) = 0: Q_{x, 2 log x} is a hollow
lattice polytope; a nondegenerate hypersurface with that Newton polytope has geometric genus 0 and no holomorphic top forms.

Details for c = 1: the interior count is a monotone function of the prime-counting error −(θ(L) − L) at the small scale L = log x
(it is Ψ(⌊(x−1)/e^{θ(L)}⌋, L)). It is defined without the zeros and its bound e^{o(log x)} needs only the PNT, so it is not circular
under KT-FF1 item 4's definition (which requires an RH-strength bound); but as a "genus" it is the ψ-error at scale log x in
disguise, and whether it is ever large is Littlewood's question at that scale. Recorded for the lead.

**The lead's design row (PLAN :24)** "for y ≈ c·log x about Ψ(x^{1−c}, c·log x) = e^{Θ(log x/log log x)} (de Bruijn, FROM MEMORY,
constant unchecked)": correct in order for c < 1, with the constant now fixed at H(c) (interior) and κ(c) (all lattice points);
false for c = 1 (no growth law; zero infinitely often) and c > 1 (zero). The lead's phrase "Ψ(x^{1−c}, …)" is exact only after
replacing x^{1−c} by x/P(c log x) = x^{1 − θ(c log x)/log x}, which matters numerically (§3).

## 5. Toric Riemann–Roch and Ehrhart theory for P_{x,y}: what holds, what fails, what replaces it

**5.1 No toric variety for P (PROVED from (F2) + a standard fact).** A toric variety is determined by a rational fan; the polytope
of a torus-invariant Cartier divisor on a complete toric variety is a rational polytope (lattice, after scaling), and its normal fan
is the variety's fan (standard: Fulton, Introduction to Toric Varieties §1.5/§3.4, FROM MEMORY). P's normal fan has the ray
−(log p)_p, irrational by (F2). So there is no toric variety X and divisor D with P as the polytope of (X, D), and no Riemann–Roch
whose h⁰ is Ψ(x, y) through that route. Ehrhart's theorem (polynomiality for lattice polytopes, quasi-polynomiality for rational
ones; Ehrhart 1962, McMullen 1978; FROM MEMORY/standard) does not apply to P.

**5.2 COMPUTED: m ↦ Ψ(x^m, y) is not a polynomial of degree n, and the lattice Newton polytope's Ehrhart polynomial undercounts
(out/ehrhart_vs_psi.py → .json, .log).** At fixed (x, y), with n = π(y):

| x | primes | n | Ψ(x^m, y), m = 1, 2, … | L_Q(m) = #(mQ ∩ Z^n) | (n+1)-st differences of Ψ(x^m,y) | of L_Q | n! vol(Q) |
|---|---|---|---|---|---|---|---|
| 10³ | 2, 3 | 2 | 40, 142, 306, 534, 824, 1178, 1593, 2071, 2611 | 40, 138, 295, 511, 786, 1120, 1513, 1965, 2476 | 2, −2, 2, −3, 2, −1 | 0, 0, 0, 0, 0, 0 | 59 |
| 10⁵ | 2, 3, 5 | 3 | 313, 2053, 6466, 14801, 28300, 48207, 75769, 112233 | 313, 2043, 6424, 14689, 28071, 47803, 75118, 111249 | −7, 2, 3, 0 | 0, 0, 0, 0 | 1233 |
| 10⁶ | 2, 3, 5 | 3 | 507, 3429, 10917, 25127, 48207, 82310, 129590 | 507, 3408, 10830, 24899, 47741, 81482, 128248 | −8, 5, 1 | 0, 0, 0 | 2126 |
| 10⁷ | 2, 3, 5, 7 | 4 | 2155, 25861, 118271, 354820, 839260, 1703636 | 2155, 25785, 117821, 353353, 835631, 1696065 | −24 | 0 | 28160 |

L_Q(m) is a polynomial in m (Ehrhart; its (n+1)-st differences vanish, as they must), and L_Q(m) = h⁰(X_Q, O(mD_Q)) with
h^{i>0} = 0 (toric Riemann–Roch for the ample divisor of a lattice polytope, Demazure vanishing; standard, FROM MEMORY: Fulton §5.3,
Cox–Little–Schenck Thm 9.2.3 / 9.3.5). It is a Riemann–Roch valid at every degree m at the fixed scale x. But mQ ⊊ Q_{x^m,y} ⊂ mP,
and **L_Q(m) < Ψ(x^m, y) for every m ≥ 2 in the table** (by 4, 11, 21, 76 at m = 2). The y-smooth count at x^m is the lattice count
of the DIFFERENT lattice polytope Q_{x^m, y}, i.e. h⁰ of a different toric variety: degree and scale are tied. The design's sentence
"dilation by m counts y-smooth integers ≤ x^m, so the degree m is free at fixed scale y" (PLAN :23) is true of P, which has no
Riemann–Roch, and false of Q, which has one.

**5.3 What replaces Ehrhart polynomiality (READ + PROVED).**
- Exact: Buchstab's identity Ψ(x, p_k) = Ψ(x, p_{k−1}) + Ψ(x/p_k, p_k), i.e. inclusion–exclusion along the coordinate directions
  of the simplex, valid for every real x (this is what count_smooth.py evaluates; PROVED, trivial).
- Fixed y, growing dilation (Ennola's regime; HT Theorem 1.5, (1.20)–(1.21), CITED-READ, ht_p-11.png): uniformly for 2 ≤ y ≤
  (log x)^{1/2}, Ψ(x, y) = (1/π(y)!)·Π_{p≤y}(log x/log p)·{1 + O(y²/(log x log y))} — the volume of the simplex (1.19), with HT's
  remark that the error is "estimated very precisely by elementary geometric methods as long as the number of variables (i.e.,
  π(y)) is not too large" (ht_p-10.png). The lower-order terms are not polynomial in log x: in two variables this is Hardy–
  Littlewood's lattice points of a right-angled triangle with irrational slope (1922; FROM MEMORY), where the error depends on the
  continued fraction of log 3/log 2, and in general the relevant Diophantine input is Baker's theorem on linear forms in logarithms
  (FROM MEMORY). The present memo did not compute these error terms; only the non-vanishing (n+1)-st differences above.
- y ≍ log x (the design's regime): the dimension π(y) grows with the scale, so no fixed-dimension Ehrhart statement applies even at
  leading order; the count is e^{Θ(log x/log log x)} with the volume of P off by exponential factors in both directions (§2). The
  theory here is Theorem 1.4 (log Ψ via Rankin/Stirling) and HT Theorem 1.6 (Hildebrand–Tenenbaum 1986, CITED-READ ht_p-11.png):
  Ψ(x,y) = x^α ζ(α,y)/(α√(2πφ₂(α,y)))·{1 + O(1/u + log y/y)} uniformly for x ≥ y ≥ 2, with ζ(s,y) = Π_{p≤y}(1 − p^{−s})^{−1} and α
  the saddle point of −φ₁(α, y) = Σ_{p≤y} log p/(p^α − 1) = log x — a saddle-point formula, "similar in nature to the explicit
  formula" in HT's words, in which α plays the role of the zeros. (For the design: this is the Rankin/saddle-point structure of a
  truncated Euler product; nothing in it is a Riemann–Roch.)

## 6. Khovanskii's genus formula (CITED-READ) and whether it is the right invariant

**6.1 The statements as read.** Khovanskii, "Newton polyhedra and the genus of complete intersections", Funct. Anal. Appl. 12
(1978) 38–46 (English translation, out/sources/1978-Faa-1-english.pdf/.txt; the author's own posting). Setting (:34–40, :119–120):
X ⊂ (C∖0)^n defined by a nondegenerate system f₁ = … = f_k = 0 with Newton polyhedra Δ₁, …, Δ_k; "sufficiently complete" projective
toric compactification M^n chosen (in his 1977 paper, out/sources/1977-Faa-4-english.pdf) so that the closure X̄ is smooth and
transverse to all orbits; B⁺(Δ) := "the number of integral points interior to Δ (in the topology of the smallest linear space
containing Δ)".
- **Theorem (§1, :212–220), hypotheses dim Δ_i = n for all i, nondegenerate system:** X̄ is connected (h^{0,0} = 1), has no
  holomorphic forms of intermediate degree (h^{p,0}(X̄) = 0 for 0 < p < n − k), and the geometric genus p(X̄) = h^{n−k,0}(X̄) equals
  Σ_{∅≠J⊆[k]} (−1)^{k−|J|} B⁺(Σ_{j∈J} Δ_j) (formula transcribed from Theobald et al., Prop. 4.5, out/sources/
  theobald_tropcombinatorics.txt :481–495, CITED-READ; the OCR of Khovanskii's own display is garbled).
- **Hypersurface (§2 Assertion, :235–250):** p(X̄) = B⁺(Δ), and every holomorphic (n−1)-form on X̄ is the Poincaré residue of
  P·(dz₁/z₁)∧…∧(dz_n/z_n)/f with P a Laurent polynomial whose Newton polyhedron lies strictly inside Δ. Remark (:251–254): the
  formula "was discovered by Hodge", whose arguments lacked resolution of singularities. Example (:255–269): a nondegenerate curve
  in (C∖0)² with 2-dimensional Newton polygon has genus = number of interior points (handles), and the boundary points are the
  points blown down from X̄ to X.
- **Theorem 2 (§3, :392–395):** E(X) = Π Δ_i(1 + Δ_i)^{−1} (formal, in mixed volumes); for a hypersurface E(X) = (−1)^{n−1} n!·V(Δ)
  (Kouchnirenko's formula); for a curve (k = n−1), E(X) = −n!·V(Δ₁, …, Δ_{n−1}, Δ₁+…+Δ_{n−1}).
- **Nondegeneracy** is taken from Kouchnirenko [1] in both papers (1977 :15; 1978 :34), not restated. FROM MEMORY (Kouchnirenko,
  Invent. Math. 32 (1976)): f is nondegenerate for Δ iff for every face Γ ≤ Δ (Δ itself included) the truncation f_Γ has no
  critical point on the torus, i.e. f_Γ, z₁∂f_Γ/∂z₁, …, z_n∂f_Γ/∂z_n have no common zero in (C∖0)^n. Generic coefficients are
  nondegenerate; a SPECIFIC polynomial (the y-smooth Dirichlet polynomial with a_n = n^{−1/2}, or a mollified one) must be checked
  face by face — a condition on Q1's models, not verified here. Faces of Q that are segments or higher with ≥ 3 lattice points
  impose genuine conditions.
- **Danilov–Khovanskii 1986 (CITED-READ, out/sources/1986-Izvestiya-5-english-s-Danilovym.txt).** :436–445: L*(Δ) := Laurent
  polynomials with support strictly inside Δ is identified with H⁰(P_Δ, Ω^n_{P_Δ}(Δ)) (the canonical sheaf twisted by Δ);
  Prop. 2.10 and :458–460: χ formula with l*(Δ) = dim L*(Δ) = number of interior integral points; §5 (:704 ff.): the Hodge–Deligne
  numbers e^{p,q} of a nondegenerate hypersurface Z in a torus, and Theorem 5.6 (:787–801) for prime (simple) Δ expressing them
  through the Φ-polynomials of the interiors of the faces (:651–656, "the Poincaré series of the interior of Δ"). So l*(Δ) = h^{n−1,0}
  is one corner of a Hodge diamond whose middle row is computed from Ehrhart-type data of all faces.

**6.2 Which genus, and is it the right one for a BS-type bound? (assessment, with the inputs labelled)**
- l*(Q) is the geometric genus p_g = h^{n−1,0}(Z̄) of a smooth compactification Z̄ of the (n−1)-dimensional hypersurface Z_f, and
  by Khovanskii's vanishing h^{p,0} = 0 (0 < p < n−1) also determines the arithmetic genus: χ(O_Z̄) = 1 + (−1)^{n−1} l*(Q) (PROVED
  from the READ theorem). It is also h⁰(K_Z̄) (adjunction K_Z̄ = (K_X + D)|_Z̄ and H⁰(X, K_X + D) = L*(Q), Danilov–Khovanskii 2.10
  READ). For a CURVE (n = 2) all of these coincide with g = b₁/2, the number of pairs of Frobenius eigenvalues, which is what
  Weil's |N − q − 1| ≤ 2g√q and BS's (2g+1)√q count. That is the only case in which "interior points" = "half the eigenvalue count".
- For n ≥ 3 the Frobenius-eigenvalue count of a nondegenerate toric hypersurface is the dimension of its middle (primitive)
  cohomology, of the order of n!·V(Δ) = |E(Z_f)| (Khovanskii Thm 2, READ; over F_q the matching statement is Adolphson–Sperber's
  degree n!·V(Δ) for the L-function of a nondegenerate exponential sum, FROM MEMORY, not consulted; the gate should quote the
  C-side statement, Khovanskii Thm 2 |E(X)| = n!·V(Δ), which is READ — W4). Here n!·V(Q) ≤ n!·V(P) =
  Π_p(L/log p) = x^{c − o(1)} (§2; COMPUTED 0.55–0.63 at c = 1/2 and 0.72–0.97 at c = 1 in log x units; n!·V(Q) = 59, 1233, 2126,
  28160 for the §5.2 cases, same order as n!·V(P) = 62.7, 1250, 2150, 28300). So the eigenvalue count is **e^{Θ(log x)}**, exponential
  in log x, outside the window (BS_TEMPLATE :84–89: "the real dividing line is subexponential versus exponential growth in L =
  log x"), while the interior-point genus is the h^{n−1,0} corner, x^{o(1)}. **The genus that fits the window numerically is the
  wrong invariant for a bound of Weil/BS type**; the right one does not fit. (The ratio genus/eigenvalues → 0 is the same phenomenon
  as g5-genus's "nullity/degree = 1/(2L) → 0" for ζ's own Weil form, BS_TEMPLATE :86–87, now seen on the toric side.)
- Second mismatch: in BS the Riemann–Roch dimension count and the genus live on the same curve. Here the RR that counts y-smooth
  integers is on the n-dimensional ambient X_Q (a rational variety: h^{p,0}(X_Q) = 0, "genus 0"), while the genus is on the
  hypersurface. Restricted to Z̄ (a section of O(D_Q)), 0 → O((m−1)D) → O(mD) → O_Z̄(mD) → 0 and Demazure vanishing give
  h⁰(Z̄, mD|_Z̄) = L_Q(m) − L_Q(m−1) for m ≥ 1 (PROVED, sketch), a polynomial of degree n − 1 in m. BS's dimension count (A §S6,
  gate0 :77–79) needs ℓ(D) ≥ deg D + 1 − g, linear in the degree with the genus as the correction, so that dim(R_ℓ ⊗ R_m) outgrows
  dim R_{ℓq+m}; with dimensions polynomial of degree n − 1 ≥ 2 that comparison changes character (Stepanov's method in higher
  dimension gives weaker exponents — assessment, FROM MEMORY), and the interior-point genus does not appear as the linear
  correction term at all except for n = 2.
- Third: Khovanskii is over C (Hodge theory). The design's object would have to be a hypersurface over a finite field or over Z;
  the genus formula transfers as a statement about Hodge numbers of the generic fibre, not about point counts.

## 7. KT-FF1 v2 items 4, 5a, 5b on the construction (on paper; Addendum 5 :224–234 as corrected by Addendum 6)

The construction M: at scale x, y = c·log x, the lattice polytope Q_{x,y} (or the irrational P_{x,y}), the toric variety X_Q with
ample D_Q, and a nondegenerate hypersurface Z_f ⊂ X_Q with Newton polytope Q (f = a primes-only truncation of ζ; Q1's object).

- **Item 4 (non-circular parameters): PASS.** Exhibited: dimension n = π(y); scale x; y = c log x; degree m; polytope data Q;
  "genus" g(x) = l*(Q_{x,y}) and #int P. All are defined from the primes ≤ y and x alone. The bounds M needs on them (g unbounded
  and e^{o(log x)} for c < 1) are proved by Rankin's inequality + Stirling (Theorem 1.4) and the elementary PNT: no zeros, no
  RH-strength prime-side input. Caveat recorded: at c = 1 the count is a function of θ(log x) − log x (§4), a prime-side quantity,
  but the bound needed is PNT-strength, so item 4's definition of "circular" is not met.
- **Item 5a (RR at every degree at fixed scale, degree not tied to x):** as a Riemann–Roch, **PASS** — h⁰(X_{Q_{x,y}}, O(mD)) =
  L_Q(m) for every m ≥ 0 at fixed x, higher cohomology zero. As the arithmetic statement the design makes of it ("the degree-m
  count is the y-smooth count at x^m"), **FAIL**: L_Q(m) ≠ Ψ(x^m, y) for m ≥ 2 (§5.2, COMPUTED), the polytope P that does give
  Ψ(x^m, y) has no Riemann–Roch (§5.1), and Ψ(x^m, y) is h⁰ on a different variety X_{Q_{x^m,y}} — degree tied to scale, which is
  FF-1's missing piece (i) (gate0 :91–93) in its original form. The RR that passes is on the ambient variety, whose genus is 0, not
  on the hypersurface carrying l*(Q); on the hypersurface the count is L_Q(m) − L_Q(m−1), degree n − 1 in m (§6.2).
- **Item 5b (genus unbounded and e^{o(log x)} along the scales, proved without the zeros), read under KT-QC1 v2 QK10 (PLAN
  :198–200: "The genus M uses must be the one in M's own Riemann–Roch / Stepanov dimension count, on a named curve or a stated
  higher-dimensional analogue, on the polytope M actually uses"): FAIL at every c.**
  - The polytope: Q_{x,y} is the Newton polytope of the naive y-smooth truncation, not of a Lee–Yang M. By Q4 Prop 2
    (density_product.md :145–159, PROVED there: the KS functional equation forces box support D(n_top), and the simplex admits no KS
    pair) and bb's QL1 (REVIEW_KTQC1 :42, unrefereed: a multivariate Lee–Yang polynomial has a centrally symmetric Newton polytope
    with a corner), a Lee–Yang M's polytope is a box, which is not P_{x,y} or Q_{x,y}. So l*(Q_{x,y}) is the genus of a hypersurface
    whose polynomial is not Lee–Yang; it is not "the polytope M actually uses" (B1).
  - The genus: M's RR of 5a is on the ambient X_Q, genus 0 (h^{p,0}(X_Q) = 0). On the hypersurface the dimension count is
    L_Q(m) − L_Q(m−1), a polynomial of degree n−1 in m with no linear −g correction (§6.2); l*(Q) enters only as h^{n−1,0} / the
    constant term χ(O_Z̄). The invariant a Weil/BS bound counts is the middle Betti number ≈ n!V(Q) = x^{c−o(1)} (§6.2), which is
    not e^{o(log x)}.
  - What is recorded instead, by c:
    - c < 1: the COUNT l*(Q_{x,y}) = e^{(H(c)+o(1)) log x/log log x} is unbounded and e^{o(log x)}, PROVED without the zeros (§3,
      Cor. B with the sandwich). It is a window-sized count defined without the zeros — new on the record (FF-1 B's survey, gate0
      :91–96, had none) — but it is not the genus of M's RR. **Not a 5b pass.**
    - c = 1: the count has lim sup = ∞ and is 0 for infinitely many x, both via Littlewood's Ω± (which uses the zeros): the 5b
      failure here is the clause "PROVED without the zeros" (B2), not "bounded".
    - c > 1: the count is identically 0 beyond a c-dependent threshold (x ≥ 245 for c = 2): the genus-0 death (gate0 :15–17;
      BS_TEMPLATE :36–38).
- Items 0–3, 6 are Q3's; nothing here supplies a ψ-conclusion, a Frobenius, or a positivity step. The positions filter (PLAN :45)
  is respected: everything in this memo is a count.

## 8. What is PROVED, COMPUTED, READ, FROM MEMORY; what this does not establish

- PROVED: (F1)–(F5); n!·vol(P) = x^{c−o(1)}; Corollaries A and B (from the READ theorem and the PNT); the l*(Q) sandwich; the
  c = 2 emptiness for 11 ≤ 2 log x ≤ 10⁷ (exact check) and the c = 1 characterisation int P = ∅ ⇔ θ(L) ≥ log(x−1); χ(O_Z̄) =
  1 + (−1)^{n−1} l*(Q) from Khovanskii's vanishing; h⁰(Z̄, mD) = L_Q(m) − L_Q(m−1) (sketch, standard vanishing).
- COMPUTED (exact integers; floats only for logs and qhull volumes): counts.json / counts.log (73 rows), brute_check.py (sieve
  agreement to 2·10⁶), newton_interior.log (int Q by LP against maximal elements, 11 cases cross-checked by qhull, all agree),
  ehrhart_vs_psi.json (dilations), growth_fit.txt, the θ(y) > y/2 scan.
- CITED-READ: Hildebrand–Tenenbaum 1993 Theorems 1.4, 1.5, 1.6 and the (1.17)–(1.19) discussion (page images ht_p-08..11.png);
  Moree arXiv:1212.1579 §4.4 (Theorem 5, Erdős's log 4); Khovanskii 1977, 1978 (§1 Theorem, §2 Assertion and Remark, Example,
  §3 Theorem 2; B⁺ definition); Danilov–Khovanskii 1986 (2.10, §4.3, §5, Thm 5.6); Theobald et al. Prop. 4.5 (transcription of
  Khovanskii's formula); BS_TEMPLATE, gate0, lemma_z rev 3, PLAN, CORE, KT-FF1 v2.
- CITED-SECOND: de Bruijn 1966 itself (via HT and Moree); Erdős's asymptotic (via Moree); Tenenbaum 1990a Thm III.5.2 (via HT).
- FROM MEMORY: toric varieties ↔ rational fans and toric RR/Demazure vanishing (Fulton; Cox–Little–Schenck); Ehrhart/McMullen;
  Kouchnirenko's nondegeneracy definition; Adolphson–Sperber; Hardy–Littlewood 1922; Baker; Rosser–Schoenfeld's explicit θ bound
  (used only for y > 10⁷ in the c = 2 claim); Erdős–Selberg elementary PNT; Littlewood's Ω± for θ.
- NOT established: any statement about zeros, positivity, Lee–Yang, or ζ; nondegeneracy of any specific truncation; the lower-order
  (Diophantine) terms of Ψ(x^m, y); l*(Q) beyond k = 14 at c = 1/2 (the LP run was still going; log is the record); the exact
  Rosser–Schoenfeld threshold. No Lean; no pushes; nothing edited outside qc1/Q2/.

## 9. Files and revision record

Revision 2 (2026-10-17) applies REVIEW_Q2.md (b1bbb9b6): B1 (5b FAILS at every c under QK10; the c < 1 law is a count only; the
box-support remark), B2 (c = 1 reason is the "without the zeros" clause), B3 (c > 1 threshold scoped; explicit only for c = 2), B4
(Corollary B relabelled PROVED by the sandwich, boundary-layer size COMPUTED), W1–W4. Pre-edit copy out/toric_pre_rev2.md
(215a2befffad3b24d507d0b28e8b6cea). No table entry, count or source reading changed.

qc1/Q2/toric.md (this memo, rev 2); out/toric_pre_rev2.md (rev 1); out/count_smooth.py → counts.json, counts.log; out/brute_check.py; out/newton_interior.py →
newton_interior.log (newton_interior.json written at the end of the run); out/ehrhart_vs_psi.py → ehrhart_vs_psi.json, .log;
out/growth_fit.py → growth_fit.txt; out/make_tables.py → tables.md; out/sources/: ht1993_numdam.pdf (+.txt, page images
ht_p-08..11.png), tenenbaum_survey_friables.pdf, debruijn_enchanter_1212.1579.pdf (+.txt), 1977-Faa-4-english.pdf,
1978-Faa-1-english.pdf, 1986-Izvestiya-5-english-s-Danilovym.pdf (+.txt), theobald_tropcombinatorics.pdf (+.txt). BLAS threads
pinned to 1 in every script (OMP/OPENBLAS/MKL/VECLIB_NUM_THREADS); the LP/qhull scripts ran under the Xcode python3 (numpy 1.23.5,
scipy 1.13.1) because the venv has no scipy; the counting scripts under the venv python 3.12.

# WALL-3 track P: Turán power sums and integrality

2026-10-14. Track P of WALL-3 (lead: session e4). AI work by one agent, same-session, **unreviewed**. Not progress on
RH. **conjecture1_proved = False.**

Labels: PROVED (argued here; elementary or classical-in-sketch, said which; same-session, so unverified), PROVED-SKETCH
(a heuristic optimisation, not a written proof), COMPUTED (script path), ARB (certified by track T; see "T certification applied"), CITED-READ (read in the
source text, file in `P/refs/` or an earlier track's `refs/`), CITED-SECOND (read only as quoted by another source that
was read; the quoting source is named), CITED-ABS (abstract or search snippet only), FROM MEMORY, CONJECTURED,
SPECULATIVE.

Script: `turan_powersums.py` → `out/turan_powersums.txt` (single-threaded, < 30 s; harness `wall2/H/`, read
only). Sources downloaded to `refs/`:

| file | what | how read |
|---|---|---|
| `vdpoorten1970.pdf` | van der Poorten, *Generalisations of Turán's main theorems on lower bounds for sums of powers*, Bull. Austral. Math. Soc. 2 (1970) 15–37 | pp. 15–19 read as page images (primary statements, history of constants) |
| `andersson_thesis.pdf` | J. Andersson, *Summation formulae and zeta functions* (thesis, Stockholm 2006), incl. "Disproof of some conjectures of P. Turán" and "Turán's problem 10 revisited" | intro pp. 23–25 and pp. 41–45 read; p. 45 read as page image |
| `0607238`, `0609271`, `0706.4131` | Andersson's arXiv power-sum papers | skimmed (Cassels / Problem 10 results), not used for the main argument |
| `1910.08209` | Ford, *Vinogradov's integral and bounds for the Riemann zeta function* (Proc. LMS 2002) | §1 and §5 (Lemma 5.1) read |
| `1910.08205` | Ford, *Zero-free regions for the Riemann zeta function* (v5, 2025) | §1 read |
| `2306.10680` | Bellotti, *Explicit bounds for the Riemann zeta function and a new zero free region* (2023) | abstract and §1 read |
| `2202.01837` | Révész, *Oscillation of the remainder term in the PNT of Beurling, "caused by a given ζ-zero"* (2022) | abstract and §1 read |
| `2407.12746` | Pintz–Révész, *New zero-density estimates for the Beurling ζ function* (2024) | §1–§5.1 read |
| `2207.00665`, `2511.09978`, `2209.01689` | Révész (Pintz's method, Beurling); "A round of Pintz"; Révész Carlson-type density | downloaded, not read beyond titles |

Not read, and never presented as read: Turán's book (*On a New Method of Analysis and its Applications*, Wiley 1984;
Hungarian 1953, German 1953), Montgomery's *Topics* Ch. 5 and Ch. 12, Kolesnik–Straus (1983), Sós–Turán (1955), Makai
(1959, 1964), Dancs, Uchiyama, Tijdeman / Leenman–Tijdeman, Halász–Turán (1969), Diamond–Montgomery–Vorhauer.

---

## 0. Summary

1. **Turán's theorems (§1).** Exact statements are taken from van der Poorten 1970, who quotes Turán's book (Satz VII,
   Satz IX) and the improvement history, and from Andersson's thesis (CITED-READ for these two; CITED-SECOND for Turán,
   Sós–Turán, Makai, Dancs, Uchiyama, Kolesnik–Straus). The loss factor e^{−cN} is what Turán's
   *theorem* guarantees, not a proven minimum for every sum. For weighted sums Makai showed 4e is best possible. For pure
   sums (b_j = 1) Andersson showed that no e^{−o(N)} bound holds, but the optimal rate is open (his Problem (9)). His
   disproof of Turán's two DH-implying conjectures shows that *general* power-sum inequalities cannot give DH (CITED-READ
   in Andersson).
2. **Where integrality enters (§2).** In Vinogradov–Korobov–Ford, the decisive integrality mechanism (integer shift-invariance) enters through the bound
   S(N,t) = max|Σ_{N<n≤R}(n+u)^{−it}| ≤ 9.463 N^{1−1/(133.66λ²)}, λ = log t/log N (Ford Thm 2, CITED-READ). Its proof shifts
   n → n + ab with integers a, b, Taylor-expands t·log(1 + ab/z) into a polynomial in the integer ab, and counts integer
   solutions of Vinogradov's system (Ford §1; first display of the *proof* of Lemma 5.1, reused in (6.1)). Integrality
   also enters in routine lattice facts: Lemma 6.1 (counting ‖αmn‖ over integers n), Lemma 6.2 (Weyl differencing) and
   §7 (7.1) (Euler–Maclaurin with {w}). From there:
   growth |ζ(σ+it)| ≤ A t^{B(1−σ)^{3/2}} log^{2/3} t (B = 4.45 Ford, 4.43795 Bellotti) → zero-free
   1 − β ≥ 0.05507 B^{−2/3}/((log t)^{2/3}(log log t)^{1/3}) (Ford, CITED-READ).
   - The 2/3 is the fixed point of "reach δ such that log max|ζ| on a disc of radius δ is O(1)": B δ^{3/2} log t ≍ 1.
     This reproduces Ford's B^{−2/3} dependence (PROVED-SKETCH, §2.3).
   - Toward σ = 1/2 the input itself fails: Ford's bound is *worse than convexity* for 1 − σ > 1/(4B²) = 0.0126, and at
     N = t^{1/2} the *uniform VK form* saves only N^{−0.00187}, 267× short of Lindelöf's N^{−1/2} (COMPUTED arithmetic).
     That compares the VK form only. Other integrality-based bounds (exponent pairs, decoupling: Bourgain's
     μ(1/2) ≤ 13/84, FROM MEMORY) save about N^{−0.19}, roughly 2.6× short in the exponent, and do beat convexity across
     the strip. They are still growth inputs, so KT21 covers them.
3. **The attempt (§3).** I built the chain "hypothetical zero ρ0 → Turán lower bound for the local power sum
   G_ν(s1) = Σ_ρ (s1−ρ)^{−ν} at s1 = 1 + κ + iγ0 → contradiction with an integrality upper bound". It fails for two
   reasons, both structural:
   - **(a) Self-normalisation (PROVED, trivial).** Turán's lower bound is a multiple, below 1, of the *nearest zero's own
     term* |s1 − ρ0|^{−ν}. It is consistent with ρ0 alone and says nothing about any other zero. So it can never turn
     one zero into many.
   - **(b) Explicit-formula duality (PROVED, elementary).** G_ν(s1) *is* the weighted prime sum
     Σ Λ(n)(log n)^{ν−1}n^{−s1}/(ν−1)! plus explicit archimedean terms. The only zero-blind upper bound on it is positivity
     (Λ ≥ 0): |D_ν(s1)| ≤ D_ν(σ1) ≈ (σ1−1)^{−ν}. Since |s1−ρ0| > σ1 − 1 for every β0 < 1, positivity alone can never
     beat Turán's lower bound. Multi-point positivity (3–4–1, Fejér) gains a factor below 2. Integrality improves things
     only through growth bounds, which enter via Jensen (fewer zeros in the disc, a smaller loss) and Borel–Carathéodory.
   - **(c) Reach bound (PROVED-SKETCH).** For any uniform growth bound, the reach of "power sums + positivity + growth" at
     height t is r*(t), the radius at which log max|ζ| on the disc becomes O(1). Ω-theorems force log max|ζ| → ∞ along infinitely many
     heights on discs crossing into σ < 1 (Aistleitner 2016, CITED-ABS via bb). So **r*(t) → 0 for every uniform-in-t
     growth bound, even an RH-strength one**. Averaged growth inputs give only density. As
     β0 → 1/2 the needed upper bound is a local zero-free statement (QRH(β0) near γ0). That is not known to follow from
     Lindelöf; LH + Turán yields only the Halász–Turán density N(σ,T) ≪ T^ε for σ > 3/4 (CITED-ABS via F2).
   - Turán's loss factor is real (T^{−0.65} to T^{−1.3} for discs that include the on-line bulk, COMPUTED) but it is
     **not** the binding obstruction: a disc that excludes the on-line zeros has N = O(1). The binding obstruction is
     (b)+(c).
4. **Calibration (§4, COMPUTED on the harness).** The Turán lower bound "fires" on every object that has an off-line
   zero, and it fires on ρ0's own term:
   - EP5: ρ0's term is 11× all the other zeros together at ν = 2, and 1.1·10⁸× at ν = 20 (ARB, track T).
   - DH: 22× and 3.5·10⁵× (ARB).
   - BZ: ψ_P(x) − x reaches ±0.13–0.15·x^{0.85}, above Révész's one-zero bound (π/2)/|ρ| = 0.111·x^{0.85}, which is proved
     for all Beurling systems (CITED-READ).

   The contradiction step fails where it must:
   - **EP5/DH (integrality, no Euler product):** positivity fails. DH violates |d_k(s1)| ≤ |d_k(σ1)|, with ratio 18.2 at k = 1
     (2.0·10¹⁷ at k = 30, mostly geometry), where ζ satisfies it with ratio ≤ 0.14. EP5's c(n) has both signs (305 positive and 1404 negative for
     n ≤ 2·10⁴), grows (|c(n)|/log n up to 160), and EP5 has a zero at 1.011 + 1193.9i, to the right of σ = 1.
   - **DMV/BZ (Euler product, no integrality):** positivity holds, so the chain reaches dlVP; there are no VK growth
     bounds, so it stops there, which is exactly DMV's zero curve 1 − a/log t.
   - **Selberg zeta (no integrality):** no Vinogradov growth. The local zero density is ≍ T per unit height (order 2),
     so the Turán loss e^{−cT} swamps everything.
5. **Verdict: NO.** Two proposed kill tests (the lead assigns numbers):
   - **KT20 (power-sum self-normalisation / explicit-formula duality).**
   - **KT21 (positivity–growth reach).**

   Both are stated in §5. Turán + integrality is a zero-*free*-region and zero-*density* engine. It reaches exactly as far
   as the integrality growth bound reaches (VK near σ = 1), and its lower bounds are always paid for by the zero that
   produced them.

## 0.1 Target, and the bug-hunt rule (auditor's framing notes, applied 2026-10-14)

- **Rule (bb, via lead).** F1's (W) for every disc is equivalent to RH. A chain that seems to deliver the full lower bound
  is therefore a bug to hunt, not a result.
- **Targets, all strictly weaker than RH:**
  - **(T-a) Fixed disc, one height.** Exclude a single hypothetical zero ρ0 = β0 + iγ0 with β0 ≥ 1/2 + η and γ0 in a
    fixed window [T, 2T]. That is local QRH at one height, not (W) for every disc. This is what the chain of §3 aims at,
    since Turán's classical use is a contradiction from one zero.
  - **(T-b) Fixed disc, the F1 form.** One off-line zero forces ≥ T^{θ*(β0−r)+δ} zeros within the same real-part range.
    This is a zero-count *lower* bound, a power above the density exponent, and only for the disc around ρ0.
- **Outcome.**
  - (T-a): the chain proves (T-a) only for 1 − β0 below the VK width, i.e. inside the region integrality already proves
    zero-free. Nothing new.
  - (T-b): the chain gives nothing. Turán's lower bound is ρ0's own term (§3.2(a)), so not even one extra zero comes out,
    let alone T^{θ*+δ}.
- **Bug-hunt checks performed (COMPUTED, §4).** The chain must *not* exclude the fakes' real off-line zeros.
  - EP5 (0.933 + 15.67i) and DH (0.809 + 85.70i): the chain does not fire, because its positivity step fails for them
    (§4.2). That failure is the correct one.
  - BZ (0.85 + 14.13i): its reach is only O(1/log t) from σ = 1 (§4.3), so it does not exclude this zero either.
  - No step of the chain claims more than VK for ζ. Lemma 3.1 is a negative (reach) claim, so it cannot over-claim (W).

---

## 1. Turán's main theorems, exactly

Notation (van der Poorten's): b_1, …, b_m and z_1, …, z_m complex, f(ν) = Σ_{k≤m} b_k z_k^ν, n ≥ 0 an integer, and ν
ranges over the m consecutive integers n+1, …, n+m. (In the script and in §3 I write N for the number of terms and m for
the shift.)

### 1.1 First main theorem (lower bound relative to the *smallest* |z|)

- **Turán, Satz VII, pp. 38–41** (CITED-SECOND, quoted by van der Poorten p. 17). If |z_m| ≤ |z_j| for all j, then
  max_{n+1≤ν≤n+m} |f(ν)| / |z_m|^ν ≥ (m / (2e(n+m)))^m · |b_1 + ⋯ + b_m|.
  - Normalising min|z_j| = 1, this is the form "|z_j| ≥ 1".
- **Dancs** (CITED-SECOND, van der Poorten p. 18): the constant improves to (1/(2e))·(m/(2e(n+m)))^{m−1}.
- **Makai, exact** (CITED-SECOND, van der Poorten p. 18; van der Poorten's Thm 2 Corollary reproves it, CITED-READ).
  The best possible constant is
  Q2 = { Σ_{l=0}^{m−1} 2^l C(n+l, l) }^{−1}.
  - van der Poorten notes Σ_{l=1}^{m} C(n−u+l−1, l−1) 2^{l−1} ≤ (2e(n−u+m)/(m−1))^{m−1}.
  - So the true loss is exp(−(m−1) log(2e(n+m)/(m−1))), and **exponential loss in m is necessary**.
- **Kolesnik–Straus 1983:** cited by Andersson for the second theorem. Not read.

### 1.2 Second main theorem (lower bound relative to the *largest* |z|)

- **Turán, Satz IX, pp. 46–52** (CITED-SECOND, van der Poorten p. 16). If |z_1| ≥ |z_2| ≥ ⋯ ≥ |z_m|, then
  max_{n+1≤ν≤n+m} |f(ν)| / |z_1|^ν ≥ (m / (24e²(n+2m)))^m · min_{1≤l≤m} |b_1 + ⋯ + b_l|.
- **Improvement history** (CITED-SECOND, van der Poorten p. 16).
  - Sós–Turán (1955) replaced Turán's constant by (m/(A(m+n)))^m with 1.321 < A < 2e^{1+4/e} (< 24).
  - Uchiyama showed e < A < 8e; the upper bound was already in Sós–Turán.
  - Makai showed 2e/log 2 ≤ A, and that the exponent can be taken m − 1.
  - **Makai later constructed an example showing 4e ≤ A.**
- **van der Poorten 1970, Thm 1, Corollary** (CITED-READ, p. 17). For complex a_k:
  max_{n+1≤ν≤n+m} |Σ a_k z_k^ν| / |z_1|^ν ≥ (1/8)·((m−1)/(8e(m+n)))^{m−1} · min_l |a_1 + ⋯ + a_l|.
  - **This is the form the script checks.**
- **Andersson, thesis p. 45, eq. (7)** (CITED-READ). For |z_1| = 1 ≥ |z_2| ≥ ⋯ ≥ |z_n|:
  max_{m+1≤ν≤m+n, ν∈Z} |Σ b_k z_k^ν| ≥ 1.007·(n/(4e(m+n)))^n · min_k |b_1 + ⋯ + b_k|.
  - He calls this "a refined version of Turán's second main theorem (see Turán [5] (with constant 4e instead of 8e), or
    Kolesnik–Straus [1])".
  - He adds: "already Makai [2] showed that 4e is in general the best possible constant in (7)".
  - **Summary: the best constant A in (n/(A(m+n)))^n is 4e, up to the factor 1.007.**

### 1.3 How large the loss must be, and what Andersson's disproof rules out

- **Turán's conjectures** (CITED-READ in Andersson pp. 23–24, 41–42). In 1941 Turán stated power-sum conjectures that
  would imply the Density Hypothesis N(σ,T) ≪ T^{2(1−σ)+ε}. One example: for z_1 = 1 and |z_j| ≤ 1,
  max_{n^{3/2}(1−n^{−0.42}) ≤ ν ≤ n^{3/2}} |z_1^ν + ⋯ + z_n^ν| > e^{−n^{0.09}}.
- **Andersson disproves them.** He shows that even the weaker Claim, inf_λ max_{x∈[1,C]} |Σ e^{λ_k x}| > e^{−o(n)} for
  some C > 1 with λ_1 = 0, is **false**. He writes: "it is a futile attempt to try to prove the density hypothesis just by
  these methods." **Scope:** "these methods" means general power-sum inequalities, valid for all complex z_j. Arithmetic
  inputs (LH, VK growth) still feed Turán-type density theorems (§1.4). Andersson also says that Turán's theory "will
  eventually lead to the same-strength estimates" as zero-detection methods (CITED-READ).
- **Halász's note.** Andersson quotes Halász as saying the conjectures were "probably false" (CITED-SECOND).
- **The cause.** Andersson locates the obstruction in the inversion step: "there is no way of knowing that locally the
  sum over the zeroes in the critical strip do not cancel each other". He adds that the isolation needed,
  N(σ,T+1) − N(σ,T) = o(log T), is equivalent to Lindelöf (Titchmarsh Ch. 13, quoted by Andersson; CITED-SECOND).
  - That is the same Backlund/LH equivalence F2 used.
- **Consequence for this track (corrected after review).** For a disc containing N zeros, (N/(4e(m+N)))^N, about
  e^{−N log(8e)} at m = N, is the loss *guaranteed by Turán's theorem*. It is not a proven minimum for the particular sum.
  - The exponential rate log(8e) is necessary for weighted sums (Makai).
  - For pure sums (b_j = 1, as in G_ν) the loss is exponential with some unknown c ∈ (0, log 8e]. That c is open:
    Andersson's Problem (9), with B(C) ≤ log(4eC/(C−1)).
  - So no *general* power-sum theorem removes an exponential loss. Whether ζ's zeros allow a better rate is not known.

### 1.4 What Turán's method is known to do in prime number theory

- **Zero-density near σ = 1** (CITED-READ, Pintz–Révész 2407.12746 §1).
  - Turán 1954 gave a power-sum proof of Ingham's LH ⇒ DH, and N(1−η, T) ≪ T^{2η+η^{1.14}} log⁶T for η < c1.
  - Halász–Turán combined power sums with Korobov–Vinogradov growth bounds and Halász's idea to get DH in a fixed strip
    near σ = 1.
  - In F2's form: under LH, N(σ,T) ≪ T^ε for σ > 3/4 (HT(3/4); CITED-ABS via F2 and expdb).
- **One-zero Ω-results** (CITED-READ, Révész 2202.01837 abstract and §1). For a zero ρ0 of a Beurling zeta function
  (Axiom A), Δ(x) = ψ_P(x) − x satisfies |Δ(x)| ≥ (π/2 − ε) x^{Re ρ0}/|ρ0| at some x in any large enough interval.
  - The constant π/2 is sharp: for every ε there is a Beurling system with |Δ(x)| ≤ (π/2 + ε) x^{Re ρ0}/|ρ0|. It is
    built from a low-norm sine polynomial and the Broucke–Vindas discretisation.
  - The classical lineage (Turán, Knapowski, Pintz, Kaczorowski–Pintz) is FROM MEMORY / CITED-ABS (WALL-1 B §3).
- **Zero-free regions.** Turán's book derives dlVP-type regions by power sums (FROM MEMORY; not checked). The modern
  explicit VK regions (Ford, Bellotti, Mossinghoff–Trudgian–Yang) use the Landau/Heath-Brown lemma route, not power
  sums (CITED-READ, Ford 1910.08205 §1).

---

## 2. Where integrality enters the near-σ = 1 results

### 2.1 The exponential sum

- **Ford 1910.08209, Theorem 2** (CITED-READ). Let
  S(N,t) = max_{0<u≤1} max_{N<R≤2N} |Σ_{N<n≤R} (n+u)^{−it}|, with N ≤ t and λ = log t/log N. Then
  S(N,t) ≤ 9.463 N^{1 − 1/(133.66 λ²)}.
- **Where n ∈ N is used** (CITED-READ, Ford §5, proof of Lemma 5.1):
  1. **Translation.** Σ_{N<n≤R}(n+u)^{−it} = (1/(M|B|)) Σ_{a≤M1, b∈B} Σ_n (n+ab+u)^{−it} + O(M1 M2). This averages over
     *integer* shifts ab of the summation variable, so the set must be closed under integer translation up to edge terms.
  2. **Taylor.** −t log(1 + ab/z) is replaced by its degree-k polynomial in the integer ab, with error
     t(M1M2)^{k+1}/((k+1)N^k).
  3. **Vinogradov's mean value.** After Hölder, the sum is controlled by J_{s,k}(P), which counts *integer* solutions of
     Σ_{i≤s}(x_i^j − y_i^j) = 0 for 1 ≤ j ≤ k, with 1 ≤ x_i, y_i ≤ P (Ford (1.3)–(1.4)). It also uses incomplete
     systems J_{s,k,h}(B), Ford's main new idea.
     - The lower bound J_{s,k}(P) ≥ max((2s)^{−k} P^{2s − k(k+1)/2}, P^s) (Ford (1.5)) is a counting fact about Z.
- For a Beurling system, step 1 is meaningless, because generalized integers are not closed under translation. Step 3
  has no analogue either. That is why "Vinogradov mean value theorems … are certainly irrelevant in this generality"
  (Révész 2202.01837 p. 4; CITED-READ).

### 2.1a Integrality as a concrete KT14 test (auditor's note (2))

**The decisive integrality step is the first display of the *proof* of Ford 1910.08209, Lemma 5.1**, reused for small λ
in (6.1) (CITED-READ):

  Σ_{N<n≤R}(n+u)^{−it} = (1/(M|B|)) Σ_{a≤M1, b∈B} Σ_{N<n+ab≤R}(n+ab+u)^{−it}.

This holds because the summation set {n ∈ ℕ : N < n ≤ R} is invariant under n ↦ n + ab, up to O(M1M2) edge terms, for
integers a ≤ M1 and b ∈ B. It is followed by the integer-variable Taylor polynomial (5.1)–(5.2) and the integer counts
J_{r,k}(⌊M1⌋), J_{s,g,h}(B). Integrality is also used in Lemma 6.1, in Lemma 6.2 and in §7 (7.1) (Euler–Maclaurin), so
"the" step means "the decisive mechanism, integer shift-invariance". Its output is Theorem 2, S(N,t) ≤ 9.463 N^{1−1/(133.66λ²)}. Through Theorem 1 that becomes
the growth bound |ζ(σ+it)| ≤ A t^{B(1−σ)^{3/2}} log^{2/3}t, and through Ford 1910.08205 Theorem 1 the VK region.

**Test against DMV.**
- *Step.* The analogue sum is S_P(N,t) = Σ_{N<n≤R, n∈N_P} n^{−it} over generalized integers. N_P ⊄ ℕ, and N_P is not
  invariant under n ↦ n + ab for any shift. The first display has no meaning, so the lemma does not apply.
- *Conclusion, refuted directly (CITED-SECOND, via F2's reading of Broucke §6.2).* DMV has ζ_DMV(σ+it) =
  Ω(|t|^{(1−σ)/(1−θ)−ε}). The VK form t^{B(1−σ)^{3/2}} would need B(1−σ)^{3/2} ≥ (1−σ)/(1−θ) − ε, which is false for
  1 − σ < (B(1−θ))^{−2}. Broucke's Ω holds only for fixed σ ∈ (θ, 1), and its proof is "routine calculations which we
  omit". So the refuted range is **1 − σ < min(1 − θ, (B(1−θ))^{−2})**. That includes 1 − σ < 0.202 when θ ≤ 0.798, and
  1 − σ < 1 − θ otherwise (up to the ε and the log^{2/3} factor).
  - A cleaner proof of the same conclusion (bb): DMV has an Euler product. VK growth plus positivity would give the VK
    zero-free region, which DMV's zeros on 1 − a/log t contradict. **So the conclusion of the
  integrality step is false for DMV near σ = 1** (PROVED, arithmetic from the cited Ω). DMV's zeros on 1 − a/log t then
  show the chain cannot get past dlVP there.
- **KT14 verdict:** the chain fails for DMV at Ford Lemma 5.1, a named step, as it must.

**Test against BZ (θ = 1/2, conjectured).**
- *Step.* As for DMV: the BZ integers are products of continuous random draws, so they are not in ℕ and not
  translation-invariant. The first display is undefined.
- *Conclusion.* Partial summation gives S_P(N,t) = A∫_N^R x^{−it}dx + ∫_N^R x^{−it}dR_P(x). The only general bound for the
  second term is |t|·N^{θ} + N^{θ} with θ = 1/2 (CITED-READ in H for the finite-range evidence; asymptotically
  CONJECTURED). That gives no saving uniform in t ≥ N, so no growth bound of VK type follows.
- Whether BZ actually *violates* the VK growth bound is not established here (OPEN; it would need |ζ_P| near σ = 1 at
  large t).
- **KT14 verdict:** the step is undefined for BZ, the chain stops at dlVP, and BZ's zero at 0.85 is not excluded.

**Test against Selberg zeta Z_Γ.**
- *Step.* The analogue sum is Σ_{N<N(γ)≤R} N(γ)^{−it} over norms N(γ) = e^{ℓ(γ)} of primitive hyperbolic classes. These
  are not integers for a general Γ, the set is not translation-invariant, and there is no Taylor polynomial in an integer
  variable. For arithmetic Γ the norms are ε² for units ε of orders in quadratic fields: algebraic, still not shift-closed
  (FROM MEMORY).
- *Conclusion (UNVERIFIED; corrected after review).* Z_Γ has order 2, and its zeros at height ≤ T number ≍ (area/4π)T²
  (Weyl law, FROM MEMORY). The earlier claim "log|Z_Γ(σ+it)| ≍ |t| in the strip" is withdrawn: that holds only for
  σ < 1/2, through the FE.
  - For 1/2 < σ < 1 the expected scale is log|Z_Γ| ≪ |t|^{2−2σ}/log|t| (Hejhal/Randol type; FROM MEMORY, UNVERIFIED).
    With a matching Ω-result (also UNVERIFIED), the VK form exp(B(1−σ)^{3/2} log t) would fail.
  - KT14 needs none of this: the step is undefined for Z_Γ.
- **KT14 verdict:** the chain fails for Z_Γ at the same named step. Its growth also makes the Turán loss e^{−cT} (§4.4).

**Test against WALL-3 B's twist ζ_TW (added after bb's review of track B; CONDITIONAL ON RH).**
- *Definition* (`wall3/B/beurling3.md` §3.1; `[auditor's tree]/review_wall3_B/`):
  ζ_TW(s) = ζ(s)/(ζ(s+1−ρ0)ζ(s+1−ρ̄0))·C(s), with ρ0 = 0.85 + 14.13i and C a finite correction at small primes.
- *What it has:*
  - Its support is exactly ℕ (frequencies log n), with real weights a(n) ∈ (0, 4).
  - Its prime weights are positive (Λ-type positivity holds), and it satisfies (R).
  - It has an exact simple zero at ρ0 (ARB in B).
  - Under RH it has density. Its three θ values are different quantities:
    - θ ≤ 1/(4−2β0) = 0.435: the pointwise bound, proved under RH (B; re-derived by bb);
    - θ ≈ 0.40: observed up to 1e9 (B's §4 table: 0.39–0.41);
    - θ = β0 − 1/2 = 0.35: the mean-square / pole-level exponent.

    The pointwise improvement to 0.35 is OPEN.
- *The integrality step applies.* Ford's shift n ↦ n + ab applies to the ζ factor. For σ > β0, Re(s+1−ρ0) > 1, so the
  denominator is bounded above and below. Hence ζ_TW inherits ζ's VK growth near σ = 1 (PROVED, elementary, given B's
  definition).
- *The positivity step applies too.*
- **So TW passes both steps of this chain, yet has a zero at 0.85.** That is consistent with KT21: the chain's reach is
  only VK-near σ = 1.
- **Under RH it is an explicit object showing that integer frequencies + positivity + EP + (R) + density do not force the
  empty step.** It lacks integer *coefficients* and the FE.
- **KT14 verdict:** TW is the sharpest "integrality is NOT sufficient" witness here, conditional on RH. EP5/DH are
  unconditional witnesses but fail positivity, which TW does not.

**Test against EP5 and DH (they have the step).** Lemma 5.1 applies to each Dirichlet L-function factor (Ford Cor. 2A),
so the growth bound holds for EP5 and DH near σ = 1. The chain fails for them at the *positivity* step instead (§4.2,
COMPUTED). So **integrality is not sufficient**: EP5/DH unconditionally, and more sharply ζ_TW, conditional on RH, which also has positivity (above). "Necessary" is *not* claimed: the objects lacking it (DMV, BZ,
Selberg) also lack the FE or ζ-scale (F), so they are confounded. All that holds is that **integrality is this chain's only
route past dlVP**, which follows from its construction. This is consistent with F2's "KT14 is necessary, never
sufficient".

### 2.2 From the sum to growth and to zero-free regions

- **Growth.** |ζ(σ+it)| ≤ A t^{B(1−σ)^{3/2}} log^{2/3} t for t ≥ 3 and 1/2 ≤ σ ≤ 1.
  - Ford Thm 1 has B = 4.45, A = 76.2.
  - Bellotti 2023 Thm 1.1 has B = 4.43795, A = 70.6995.
  - Both also prove the Hurwitz version (CITED-READ).
- **Zero-free.** If the growth bound holds with constant B, then ζ(β+it) ≠ 0 for large t and
  1 − β ≤ 0.05507 B^{−2/3}/((log t)^{2/3}(log log t)^{1/3}) (Ford 1910.08205 Thm 1, CITED-READ).
  - Explicitly, c = 1/57.54 for all t ≥ 3 (Ford). Bellotti has 1/54.004 for |t| ≥ 3, and 1/48.0718 asymptotically.
  - Mossinghoff–Trudgian–Yang have C2 = 55.241, as quoted by Bellotti (CITED-SECOND).
- **Density near 1.** N(σ,T) ≪ T^{58.05(1−σ)^{3/2}} log^{15} T, via Montgomery *Topics* Thm 12.3 (Ford 1910.08209 §1
  (iii), CITED-READ; Montgomery not read).
  - This is the Turán–Halász zero-detection machine fed with the integrality growth bound.
- **Pintz–Révész's Beurling "integrality condition"** (CITED-READ, 2407.12746 §2–§5). The condition is that norms are
  natural numbers (N ⊂ ℕ, multiplicities G(ν) allowed). Together with Ramanujan and Axiom A(θ), it gives:
  - B_B(η) = 2/(1−η) for θ = 0 and η ≤ 8/71, which is near-DH near σ = 1 (Corollary 1);
  - the proof runs through Pintz's Lemma 1, in which the auxiliary function is the *Riemann* ζ, with Bourgain's
    μ(1/2) ≤ 13/84. Integer frequencies are what let a Beurling zeta borrow ζ's growth bounds through the detector.

  **This is a precise, weak form of "integrality" that already buys near-σ=1 density.** It is a candidate refinement of
  the KT14 ingredient list: "frequencies ⊂ log ℕ" as distinct from "a(n) = 1".

### 2.3 Why the exponent is 2/3, and what fails toward σ = 1/2

**Lemma 2.1 (reach of a growth bound; PROVED-SKETCH).** Suppose log max_{|s−(1+it)|≤2r}|ζ(s)| ≤ φ(r)·log t uniformly in
t. Then the power-sum / Landau-lemma route excludes zeros with 1 − β ≤ δ(t), where δ is the largest r with
φ(r) log t ≍ 1 (up to log log factors).

*Sketch.*
1. Jensen gives N ≲ φ(r) log t zeros in the disc of radius r.
2. Turán, or Borel–Carathéodory, pays e^{−cN}.
3. The positivity gain is at most a bounded factor (§3.2). For it to beat e^{−cN} at a zero inside the disc we need
   N = O(1), i.e. φ(r) log t = O(1), and the zero must lie within O(r) of σ = 1.

*Check.* With φ(r) = B r^{3/2}, this gives δ ≍ (B log t)^{−2/3}, which reproduces both the 2/3 and **Ford's B^{−2/3}**
(Thm 1). The log log factor comes from the log^{2/3} t in the growth bound. Same-session derivation, not a proof.

**What fails as σ moves toward 1/2.** Arithmetic is COMPUTED in `out/turan_powersums.txt` §E.
- **The growth input loses to convexity.** B(1−σ)^{3/2} < (1−σ)/2 iff 1 − σ < 1/(4B²): 0.01262 for Ford, 0.01269 for
  Bellotti. So for σ < 0.987 the integrality growth bound is worse than the convexity bound that FE + Phragmén–Lindelöf
  give.
- **The uniform VK form saves little.** At λ = 2 (N = t^{1/2}, the length that matters on the line), the λ-uniform
  saving of Ford Thm 2 is N^{−1/(133.66·4)} = N^{−0.00187}. Lindelöf needs N^{−1/2}: a factor of 267 in the exponent.
  - **Caveat (review):** VK is not the tool at λ = 2. Ford uses Weyl there (S ≤ 30N^{1−1/83}). Integrality-based exponent
    pairs and decoupling (Bourgain μ(1/2) ≤ 13/84, FROM MEMORY) save about N^{−0.19}, roughly 2.6× short of Lindelöf.
  - Against the best known bound μ(σ) ≤ (13/42)(1−σ), the VK form wins only for 1 − σ < (13/(42B))² ≈ 0.0048 (bb).
  - These are all growth inputs and fall under KT21. Integrality is not useless away from σ = 1. It is useless *for this
    chain*.
  - The λ^{−2} shape comes from the Taylor step: degree k ≍ λ is needed for t·(ab/N)^{k+1} ≪ 1 (FROM MEMORY / my
    reading of (5.2)).
  - Improving J_{s,k} to the main conjecture (Bourgain–Demeter–Guth 2016, Wooley; FROM MEMORY) improves the constant B
    but not the shape: Bellotti 2023 is still of the form t^{B(1−σ)^{3/2}} (CITED-READ).
- **The reach collapses for uniform-in-t growth bounds** (Lemma 2.1 with the Ω-theorems; §3.3). log max|ζ| on a disc
  that crosses σ = 1 − r is at least (log t)^{r−o(1)} **for infinitely many t** (Aistleitner 2016: max_{t≤T}|ζ(α+it)| ≥
  exp(c_α(log T)^{1−α}/(log log T)^α); Montgomery earlier; CITED-ABS via bb). So δ(t) → 0 for any *uniform-in-t* growth
  bound. Averaged growth (Bohr–Jessen: O(1) in distribution) gives a fixed reach for almost all t, but that is density
  again, not exclusion at a given height. **What fails is that ζ is unbounded in the strip**, which is the Bohr/Euler-product phenomenon
  itself, not a technical loss.
- **Zero-free VK widths** (COMPUTED, Ford c = 1/57.54):

| T | 1e3 | 1e6 | 1e12 | 1e24 | 1e50 | 1e100 |
|---|---|---|---|---|---|---|
| 1 − β ≥ | 3.85e−3 | 2.19e−3 | 1.28e−3 | 7.54e−4 | 4.37e−4 | 2.63e−4 |

---

## 3. The attempt: Turán lower bound vs integrality upper bound

### 3.1 The chain

Let ρ0 = β0 + iγ0 with β0 = 1/2 + η, η > 0, be a hypothetical zero of ζ. Put s1 = 1 + κ + iγ0 with κ > 0.

**(I) Identity (PROVED; the Hadamard product, standard).** For ν ≥ 2,

  G_ν(s1) := Σ_ρ (s1 − ρ)^{−ν} = (−1)^{ν−1} [z^{ν−1}] (ξ'/ξ)(s1 + z)
          = D_ν(s1) + A_ν(s1),

where:
- D_ν(s1) = Σ_n Λ(n) (log n)^{ν−1} n^{−s1} / (ν−1)! is the Dirichlet part, up to a sign convention;
- A_ν is the explicit archimedean and pole part (Γ'/Γ, 1/s, 1/(s−1)).

COMPUTED check (`§A`): G_ν from the zero lists agrees with the FFT Taylor coefficients of ξ'/ξ to ≤ 7e−7 relative for
3 ≤ ν ≤ 41, for EP5, DH and ζ.

**(II) Turán lower bound (CITED-READ, van der Poorten / Andersson).** Take the N zeros in the disc |s − s1| ≤ R, put
z_j = 1/(s1 − ρ_j), and take b_j = 1, so min|b_1 + ⋯ + b_l| ≥ 1. Then for every m ≥ 0 there is ν ∈ [m+1, m+N] with

  |Σ_{disc} (s1−ρ)^{−ν}| ≥ 1.007 (N/(4e(m+N)))^N · |s1 − ρ_near|^{−ν},

where ρ_near is the zero nearest s1. If ρ0 is the nearest, the right side is c(N,m)·|s1 − ρ0|^{−ν}.
- The zeros outside the disc contribute at most Σ_{|s1−ρ|>R} |s1−ρ|^{−ν} ≲ (log γ0) R^{−ν+1}.
- So (II) transfers to the full G_ν once (|s1−ρ0|/R)^ν·(log γ0) ≪ c(N,m).

**(III) Upper bound.** It must bound |G_ν(s1)|, equivalently |D_ν(s1)| + |A_ν|, *without knowing where the zeros are*.
The candidates:
- (i) positivity Λ ≥ 0: |D_ν(s1)| ≤ D_ν(1+κ) = κ^{−ν}(1 + o(1)), the pole term (PROVED, standard);
- (ii) multi-point positivity (3–4–1, Fejér kernels);
- (iii) integrality, via growth bounds;
- (iv) a direct exponential-sum bound for Σ Λ(n) n^{−iγ0} weighted at log n ≈ (ν−1)/κ.

**(IV) Contradiction wanted:** c(N,m) |s1−ρ0|^{−ν} > (upper bound) for some admissible ν.

### 3.2 Where it fails

**(a) Self-normalisation (PROVED, trivial).** The lower bound in (II) is c(N,m) ≤ 1 times ρ0's own term. The true value
can be ρ0's term alone: if ρ0 were the only zero in the disc, |G_ν^{disc}| = |s1−ρ0|^{−ν} exactly. So (II) never implies
the existence of any zero other than ρ0. **A Turán lower bound cannot amplify one zero into many.** Any "many zeros"
conclusion has to come from (III) failing at many centres, i.e. from an upper bound. That is the density direction, which
gives o(T), not ≫T.
- ARB (track T, arb_fakes, Arda main 2dfc6eeee; `wall3/T/certs/P_dominance_ratios.cert.json`). At EP5's first
  off-line zero, ρ0's term divided by the sum over *all* other zeros is:
  - EP5, ν = 2/5/10/20/30/41: 10.982 / 88.878 / 10618 / 1.1291e8 / 1.1993e12 / 3.22003e16;
  - DH, same ν: 22.017 / 22.325 / 588.62 / 3.4672e5 / 2.0415e8 / 2.2747e11.

  The float run (`§C`) is wrong at ν = 41 for EP5; see "T certification applied".
- The Turán lower bound "fires" exactly because ρ0 is there, and the bound is attained by ρ0.

**(b) Positivity can never close (PROVED).**
- With (i): |s1 − ρ0| ≥ 1 + κ − β0 > κ for every β0 < 1. So c(N,m)|s1−ρ0|^{−ν} < κ^{−ν} for every ν. No contradiction,
  for any β0 < 1 and any κ.
- With (ii): a non-negative cosine polynomial a_0 + Σ_{k≥1} a_k cos kθ ≥ 0 of degree K has a_1 ≤ 2a_0 cos(π/(K+2)) < 2a_0
  (Fejér–Egerváry–Szász; FROM MEMORY). So the gain over (i) is a factor below 2. The contradiction then needs
  ((1+κ−β0)/κ)^ν < 2/c(N,m), i.e. 1 − β0 ≲ κ·(log 2 + N log(4e(m+N)/N))/ν.
- The far zeros and A_ν must be below κ^{−ν}, which forces ν ≳ (log M)/log(R/κ) with R ≍ 1. Hence 1 − β0 ≲ κ/log M.
  That is dlVP, c/log t, when log M ≍ log t (PROVED-SKETCH; it matches Z1 in F2).
- COMPUTED (`§D`, ζ): |[z^k]F'/F(1.5 + iγ)| / |[z^k]F'/F(1.5)| ≤ 0.090 at γ = 15.67 and ≤ 0.139 at γ = 85.70, for all
  k ≤ 30. Positivity holds, and the complex point is always dominated by the real point.

**(c) Integrality enters only through log M (Lemma 2.1).**
- (iii) improves log M from ≍ r log t to ≍ B r^{3/2} log t, and the reach from dlVP to VK. Nothing else changes.
- (iv) is not independent. By (I), D_ν(s1) = G_ν(s1) − A_ν(s1), so any bound on the weighted prime sum is a bound on
  Σ_ρ (s1−ρ)^{−ν}, i.e. a statement about zero positions.
  - Concretely, ψ(x) − x ≪ x^{θ+ε} for all x ⇔ no zeros with β > θ (Landau; standard, FROM MEMORY).
  - Unlike Σ n^{−it}, the twist n^{−it} is completely multiplicative. In Vaughan / Heath-Brown decompositions the type-II
    bilinear pieces Σ a_m b_n (mn)^{−it} factor exactly as (Σ a_m m^{−it})(Σ b_n n^{−it}), so they carry no extra
    cancellation. The only integrality saving available is the type-I sum S(N,t), i.e. growth of ζ itself (PROVED,
    elementary observation; SPECULATIVE that no other route exists).
  - Feeding Ford's growth bound through (I)–(IV) gives back the VK region and nothing more.
- **Duality made exact (PROVED, elementary).** Let U be any upper bound for |G_ν(s1)| that is valid for the actual ζ.
  - Suppose U has been derived from the statement "no zeros in a region Ω" and growth data.
  - Then U is also valid for any configuration with zeros only outside Ω and the same growth.
  - If ρ0 ∉ Ω, the configuration containing ρ0 is such a configuration. It satisfies Turán's bound and U at once, so
    (IV) cannot follow.
  - **The chain excludes ρ0 only if ρ0 ∈ Ω**, i.e. only inside the zero-free region the upper bound already encodes.
  - This assumes U is monotone in the information used, as in every known proof. A U that uses information beyond
    "Ω zero-free + growth" escapes this, and is exactly what would be new.

**(d) As β0 → 1/2.**
- The upper bound needed in (IV) is, by (c), local QRH(β0): no zeros with β ≥ β0 − o(1) near γ0. Equivalently,
  |Σ_{n≈X} Λ(n) n^{−iγ0}| ≪ X^{β0−ε} at the scales log X ≍ ν/κ.
- Lindelöf does not give this. LH ⇒ only o(log T) zeros per unit box (Backlund; F2) and, through Halász–Turán,
  N(σ,T) ≪ T^ε for σ > 3/4. These are density statements, not zero-free statements.
- **So the needed bound is not known to follow from LH** (it is implied by RH). A single-height local statement is not
  comparable in strength with the global LH, so "beyond Lindelöf" is withdrawn.
- **Lemma 3.1 (reach under any uniform-in-t growth bound; PROVED-SKETCH, Ω input CITED-ABS via bb: Aistleitner 2016).**
  Even granting the *best possible* uniform growth on σ ≥ 1/2 consistent with known Ω-results, log max_{disc reaching 1−r}|ζ|
  ≥ (log t)^{r−o(1)} for infinitely many t, so any uniform bound φ must allow this. Lemma 2.1 then
  needs (log t)^{r} ≲ log log t, i.e. r ≲ log₃t/log₂t. **The reach tends to 0.** The positivity–growth engine cannot
  reach any fixed σ < 1, even with RH-strength *uniform* growth bounds.

**(e) The Turán loss factor (COMPUTED `§E`).** Take ρ0 = 1/2 + η + iT, κ = 1/2, and a disc reaching ρ0 that also contains
the on-line zeros within distance R. Then N ≈ (√(R² − 1)/π) log(T/2π), and the van der Poorten factor at m = N is:
- T = 1e6: T^{−0.76} (R = 1.2), T^{−1.03} (R = 1.5);
- T = 1e12: T^{−0.65} and T^{−1.20};
- T = 1e24: T^{−0.74} and T^{−1.28}.

The gain of ρ0 over the on-line bulk is ((1/2+κ)/(1/2+κ−η))^ν. It beats N_bulk ≍ log T at ν* ≈ log log T / log(1/(1−η)):
31 for η = 0.1 and T = 1e12, 330 for η = 0.01.

So yes, the loss is a power of T. **But it is not the binding obstruction:**
- choose R < 1/2 + κ and the disc contains no on-line zero, so N = O(1) and the loss is O(1);
- the gain of ρ0 over the bulk is then automatic for large ν;
- the binding obstruction is (b)+(c): there is nothing to compare against except positivity and growth.

**Answer to Q3's "is the failure structural?" Yes, on two counts.**
1. **Self-normalisation.** The lower bound is ρ0's own term, so it is fake-blind and amplification-blind.
2. **Duality plus reach.** The upper side is a zero-location statement, and its zero-blind sources (positivity, growth)
   reach at most r*(t) → 0 for uniform-in-t growth. The needed bound (local QRH) is not known to follow from LH.
3. Turán's loss is exponential for general power-sum inequalities (Makai; Andersson; the optimal pure-sum rate is open) but
   secondary.

---

## 4. Calibration

All numbers COMPUTED in `out/turan_powersums.txt` (double precision, float zero lists from the harness; no Arb). Track T
could certify the G_ν values with `arb_fakes`; this has not been done, so **no ARB claims**.

### 4.1 Does the Turán lower bound fire where off-line zeros exist?

| object, centre s1 | N in disc R = 2 | nearest zero | max \|g_ν\|/\|z1\|^ν, ν ∈ [m+1, m+N] (m = 0, N, 4N, 20N) | vdP guarantee | ρ0 share of G_ν (ν = 2 / 20 / 41) |
|---|---|---|---|---|---|
| EP5, 1.5 + 15.668i | 2 (ρ0 and 1−ρ̄0; ARB) | ρ0 = 0.93297 + 15.66825i | 1.3957, 1.0620, 1.0002, 1.0000 (ARB lower bounds) | 2.9e−3 … 1.4e−4 | 10.982 / 1.1291e8 / 3.22003e16 (ARB) |
| DH, 1.5 + 85.699i | 2 (ARB) | ρ0 = 0.80852 + 85.69935i | 1.5284, 1.1476, 1.0032, 1.0000 (ARB lower bounds) | same | 22.017 / 3.4672e5 / 2.2747e11 (ARB) |
| ζ, 1.5 + 15.668i | 1 | 0.5 + 14.1347i | 1 (trivially) | 1 | – |
| ζ, 1.5 + 85.699i | 2 | 0.5 + 84.7355i | 1.07, 1.25, 1.02, 1.0000 | 2.9e−3 … | – |
| ζ, 1.5 + 1000i | 3 | 0.5 + 999.7916i | 1.78, 0.99, 0.998, 1.0000 | 1.2e−4 … 2.7e−7 | – |

- The guarantee always holds, by 2–7 orders of magnitude. With so few terms Turán is far from sharp.
- On EP5 and DH the maximum is carried by ρ0 (self-normalisation, §3.2(a)). On ζ it is carried by the nearest *on-line*
  zero, and the same theorem holds verbatim.
- **The power-sum lower bound cannot tell ζ from the fakes.** It only reports which zero is nearest.

### 4.2 EP5, EPQ2, DH: integrality yes, (R)/Euler product no. Where the chain stops

- **Growth (step iii) holds.** EP5 = ζL(χ_{−20}) + L(χ_{−4})L(χ_5), and each factor has Ford-type bounds near σ = 1:
  Ford 1910.08209 Cor. 2A covers Dirichlet character sums (CITED-READ). DH = ((1−iκ)L(χ) + (1+iκ)L(χ̄))/2 likewise.
  So the integrality input is available to the fakes (PROVED, from the decompositions in the harness README and Ford's
  corollary).
- **Positivity (steps i–ii) fails.**
  - DH: |[z^k]F'/F(1.5 + 85.70i)| / |[z^k]F'/F(1.5)| = 18.211381 (k = 1), 2233.5672 (k = 5), 1.3793857e6 (k = 10),
    5.2641693e11 (k = 20), 2.0087093e17 (k = 30).
    - ARB (track T, arb_fakes, Arda main 2dfc6eeee; `wall3/T/certs/P_positivity_ratios.cert.json`), computed from
      exact local acb_series Taylor coefficients of F'/F, with no contour.
    - It matches the corrected float run and bb's mpmath values.
    - For ζ the same ratio is ≤ 0.14 for all k ≤ 30 (ζ and EP5 rows also ARB, same certificate), as it must be.
    - Large-k values mostly measure geometry, about (2.5/0.69)^k: DH has no pole at the real point, so any zero nearer
      to s1 than 2.5 would push the ratio above 1. The meaningful evidence is k = 1 together with the c(n) sign counts.
    - (Earlier values 44 / 1.3e9 / 1.6e25 were a Taylor-radius artefact: radius about 4 crossed DH's trivial zero at
      s = −1. See "Review applied".)
  - EP5: the ratio stays < 1 here (0.71 to 0.02), but only because EP5's pole at s = 1 sits at the real point. It is not
    a theorem for EP5.
  - EP5's c(n) (F'/F = Σ c(n) n^{−s}) has 305 positive and 1404 negative values for 2 ≤ n ≤ 2·10⁴, and
    max|c(n)|/log n = 8, 32, 160 on [1e2,2e2], [1e3,2e3], [1e4,2e4] (§G).
  - DH's c(n): 3909 positive, 3915 negative; ratio 1.3, 3.6, 16.
  - EP5 has a zero at 1.011049 + 1193.946405i (harness list), to the right of σ = 1. So F'/F has no convergent
    Dirichlet series with one-signed coefficients anywhere on σ ≤ 1.011, and **the anchor of every positivity argument
    (|log F| bounded on σ = 1 + κ) fails.**
- **Verdict for EP5/DH:** the chain fails at steps (i)–(ii), the Euler product / (R) step. That is consistent with F2's
  minimal failed rungs Z0 (zeros in σ > 1) and C1 (density). Any Turán + integrality mechanism must use positivity, and
  therefore the Euler product, at that step. If it did not, EP5 and DH would refute it.

### 4.3 DMV and BZ: Euler product and (R), no integrality and no FE

- **A one-zero Ω-theorem fires** (Révész's theorem: a Mellin/kernel argument, not a Turán power-sum theorem). It is proved
  *for Beurling systems* (CITED-READ), so the one-zero oscillation
  |Δ(x)| ≥ (π/2 − ε) x^{β0}/|ρ0| holds for DMV and BZ.
- COMPUTED (`§F`, BZ seed 20261014, ρ = 0.85 + 14.1347i): (ψ_P(x) − x)/x^{0.85} ranges over
  - [−0.06, +0.25] on [1e3, 3e3],
  - [−0.127, +0.159] on [1e5, 3e5],
  - [−0.137, +0.147] on [3e6, 9e6].

  It settles towards ±2/|ρ| = ±0.141, above the guaranteed (π/2)/|ρ| = 0.111. For ζ the same quantity is ≤ 0.0035 in
  modulus on [3e6, 9e6].
- **Positivity holds.** Λ_P ≥ 0 by the Euler product, so the chain reaches dlVP (Z1 holds for Beurling systems with
  Axiom A; FROM MEMORY, Diamond–Zhang, as in F2).
- **Integrality is absent**, so there is no VK growth bound. DMV's zeros on σ = 1 − a/log(|t|+2) (CITED-READ via H's
  README / Broucke §6.2) show that **the chain stops exactly at dlVP for DMV**, which is what Lemma 2.1 predicts with
  log M ≍ log t.
- The mechanism fails for DMV at step (iii), as it must.
- BZ is subtler. Its only off-line zeros are ρ and ρ̄, at β = 0.85 > 3/4. The chain cannot exclude them, since step
  (iii) is unavailable, and positivity reaches only O(1/log t) from σ = 1.

### 4.4 Selberg zeta: FE and a product, no integrality, finitely many real exceptional zeros

- The exceptional zeros s_j ∈ (1/2, 1) are real. Turán fires on them: the prime geodesic theorem has main terms li(x^{s_j})
  (FROM MEMORY).
- There are finitely many of them, and they are never amplified. Any "one zero ⇒ many" mechanism must therefore fail
  here.
- **It fails at step (iii) and at the loss.**
  - The lengths are not log n, so there is no Vinogradov sum.
  - Z_Γ has order 2, and its zeros on the critical line have counting function ≍ (area/4π) T² (Weyl law; FROM MEMORY).
  - So a disc of radius ≍ 1 at height T contains N ≍ T zeros, and the Turán loss is e^{−cT}, against e^{−c log T} for ζ.
    This uses only the zero count (Weyl law, FROM MEMORY), not the withdrawn strip-growth claim of §2.1a.
  - Positivity (non-negative "von Mangoldt" weights over geodesics) does hold (FROM MEMORY). SPECULATIVE: it gives at
    most a dlVP-type region in the order-2 normalisation, which is consistent with exceptional zeros at fixed σ < 1.
- This is not a numerical calibration: the harness has no Selberg zeta.

### 4.5 Summary table

| object | integrality | Euler / Λ ≥ 0 | FE | Turán lower bound fires on its off-line zero | chain's upper side | where it fails |
|---|---|---|---|---|---|---|
| ζ | yes | yes | yes | (no off-line zero) | positivity + VK growth | reaches VK width only (§2.3) |
| EP5, EPQ2, DH | yes | **no** | yes | yes (COMPUTED) | growth yes, positivity no | step (i)–(ii) |
| DMV, BZ | **no** | yes | no | yes (Révész; BZ COMPUTED) | positivity only | step (iii): stops at dlVP |
| Selberg Z_Γ | **no** | yes (geodesics) | yes | yes (real exceptional zeros; FROM MEMORY) | positivity, order-2 growth | step (iii) + loss e^{−cT} |
| FK5 / FF fakes | (q^{−s}: one frequency) | yes for FK5 | yes | yes | – | not run here. SPECULATIVE: Z(q^{−s}) is periodic in t, so Turán's lower bound recurs at every period 2π/log q and amplification is trivial there |

---

## 5. Verdict: NO

**No GO mechanism.** Turán + integrality, in the only forms available, is a machine for zero-free regions and zero
density near σ = 1, and it reaches exactly as far as the integrality growth bound reaches: VK, 1 − β ≍ (log t)^{−2/3}.
The attempt to make it produce "one off-line zero ⇒ many" fails for structural, not technical, reasons. Two kill tests
are proposed. Numbers are provisional; the lead assigns them.

**KT20 (power-sum self-normalisation / explicit-formula duality).** A proposed mechanism that derives a contradiction
from a hypothetical zero ρ0 by:
- (i) a lower bound on a linear functional of the zero set at a centre s1 (a Turán power sum Σ_ρ K(s1 − ρ), a
  zero-detector, or a one-zero Ω-result), and
- (ii) an upper bound on the same functional

must show that (ii) is **derived from** inputs that do not already encode a zero-free region containing ρ0. That
derivation must also fail on EP5/DH (positivity) and on DMV/BZ (KT14). Otherwise the mechanism reduces to "zero-free region
⇒ zero-free region".
- An *independent* proof of a bound that is merely *equivalent* to a zero-free region (e.g. ψ(x) − x ≪ x^{1/2+ε}) is not
  circular, and is not killed by KT20.

It must also not claim that (i) produces any zero other than ρ0: Turán's lower bound is a fraction of the nearest zero's
own term.
- *Fake check:* (i) holds verbatim for EP5 and DH (Turán power sums, ARB) and for BZ and DMV (Révész's one-zero Ω-theorem,
  for every Beurling system; that is a Mellin/kernel argument, not a Turán power-sum theorem; BZ COMPUTED).
- *Kills:* "one zero ⇒ many via Turán", and any Turán/Ω-result route to RH whose prime-sum upper bound is *derived from* a
  zero-free region containing ρ0.
- *Kills no theorem:*
  - dlVP: its (ii) comes from positivity;
  - VK: its (ii) comes from growth;
  - the Turán / Halász–Turán density theorems: they bound counts through mean values and are not pointwise
    contradictions.

**KT21 (positivity–growth reach).** A mechanism whose zero-blind inputs are positivity (Λ ≥ 0, non-negative cosine
kernels) plus a **uniform-in-t** growth bound log max_{disc}|ζ| ≤ φ(r) log t cannot exclude zeros farther than r*(t) from σ = 1,
where φ(r*) log t ≍ 1 (Lemma 2.1).
- Since log max|ζ| over a disc crossing σ = 1 − r is ≥ (log t)^{r − o(1)} for infinitely many t (Montgomery; Aistleitner
  2016, CITED-ABS via bb), any uniform φ must allow this, and r*(t) → 0 **even under RH-strength uniform growth**.
- *Not covered:* averaged or mean-value growth inputs. They give a fixed reach for almost all t, which yields density, not
  exclusion at a given height.
- *Kills no theorem:* dlVP (trivial growth, r* ≍ 1/log t), VK (r* ≍ (log t)^{−2/3}), and the Ingham/Turán LH ⇒ DH and
  Halász–Turán density theorems, which are outside its scope.
- *Status:* PROVED-SKETCH. Lemma 2.1 is a heuristic optimisation; it is checked against Ford's B^{−2/3} and the dlVP
  width.
- *What survives:* a mechanism with an upper-bound input that is neither positivity nor growth, e.g. one using the FE
  (track E) or a resonator (track R), is not touched by KT21. It is still subject to KT20 if its lower bound is a
  zero-functional.

**What this track does establish:**
- the exact Turán constants with sources;
- the precise entry point of integrality in VK (Ford Lemma 5.1);
- the self-normalisation and duality observations, with numbers on EP5, DH, BZ and ζ;
- the reach heuristic reproducing Ford's B^{−2/3};
- the calibration table.

**What it does not establish:**
- no theorem about ζ;
- no proof that no Turán-type mechanism exists (KT20 has an escape clause, a U with information beyond
  "Ω zero-free + growth");
- Lemma 2.1 and Lemma 3.1 are sketches;
- Selberg zeta and FF fakes were not computed;
- no Arb certificates.

**OPEN, as side items** (not needed for the verdict):
- (1) Track T could certify §4.1's G_ν values for EP5 and DH with `arb_fakes`.
- (2) Pintz–Révész's Beurling "integrality condition" (norms in ℕ) is a candidate for a finer KT14 ingredient,
  "frequencies ⊂ log ℕ". A Beurling system with integer norms, θ = 0 and an off-line zero beyond its line would be the
  sharpest calibration object for track B.

---

## Changes after the auditor's framing notes (2026-10-14, via lead)

The pre-change memo is saved as `out/turan_pre_auditnotes.md`.
- Added §0.1: the targets (T-a) and (T-b), and the bug-hunt checks on EP5, DH and BZ.
- Added §2.1a: the integrality step named exactly (Ford Lemma 5.1, first display, then Thm 2, Thm 1 and the VK region),
  with a concrete KT14 test for DMV, BZ, Selberg zeta and EP5/DH.
- Requested Arb certification of the §4.1 power sums from track T (`T_REQUEST.md`).
- Verdict unchanged.

---

## T certification applied (2026-10-14; track T, arb_fakes, Arda main 2dfc6eeee; certs in `wall3/T/certs/`)

The pre-change memo is saved as `out/turan_pre_Tcert.md`.

1. **A float artefact corrected (LOUD).** The EP5 dominance ratio at ν = 41 was printed as 1.13e24. That is wrong.
   - **Cause.** `rest = G_zero − own` was computed in double precision. At ν = 41, |rest|/|own| ≈ 3e−17, below machine
     epsilon, so the subtraction returned rounding noise.
   - **Correct value.** The true "others" are dominated by the partner zero 1 − ρ̄0 = 0.0670 + 15.668i, at distance
     1.4330 from s1 against 0.5670 for ρ0. So the ratio is about (1.4330/0.5670)^41 = 3.2e16. The Arb value is 3.22003e16.
     The disc count in the §4.1 table (two zeros) already capped it.
   - The float values for ν ≤ 30 agreed with Arb to the digits printed.
   - **All dominance ratios in §3.2(a) and §4.1 are now T's ARB values** (`P_dominance_ratios.cert.json`).
2. **Small shifts at ν = 2:** EP5 11.1 → 10.982, DH 22.1 → 22.017. My zero list was truncated at |Im| ≤ 2000 with no
   tail, which matters only at ν = 2, where Σ|s1−ρ|^{−2} over |γ| > 2000 is about 1e−2 relative (cf. §A's ν = 2
   discrepancy of 9e−4 to 3e−3). T's values include the tail rigorously.
3. **Further items now ARB:**
   - [LEAD 2026-10-15, per bb's PR #743 review: ARB EXCEPT slivers of width ~5e−7 near Re s = 3/2 (rectangles centred on a
     1e−6-rounded γ0); fix and regeneration pending with T.] The disc |s − s1| ≤ 2 contains exactly ρ0 and 1 − ρ̄0, for both EP5 and DH (`P_disc_count.cert.json`,
     `P_third_zero.cert.json`).
   - The window lower bounds max |g_ν|/|z1|^ν in §4.1, certified as stated (`P_local_windows.cert.json`):
     - EP5: 1.3957, 1.0620, 1.0002, 1.0000;
     - DH: 1.5284, 1.1476, 1.0032, 1.0000.
   - **EP5's zero right of σ = 1:** exactly one zero in the box [1.006, 1.016] × [1193.941, 1193.951], winding 1, with
     the box strictly inside Re s > 1 (`P_EP5_zero_sigma_gt_1.cert.json`). §4.2's "1.011 + 1193.9i" is therefore ARB, not
     only a harness float.
3a. **Provenance.** arb_fakes, with the pole guard, is cited as "arb_fakes, Arda main 2dfc6eeee" (PR #741 merged;
   identical to 72470dd5f). T's helper scripts (t3tools and the cert scripts) are still on T's unpushed local branch
   wall3/telperion-certs.
4. Still COMPUTED only (not certified): the c(n) statistics (§G), the BZ oscillation (§F)
   and the arithmetic tables (§E).
5. **The verdict is unaffected.** The qualitative claim (self-normalisation: ρ0's own term carries the Turán lower
   bound) holds with the corrected numbers.
6. `out/turan_powersums.txt` still shows the float 1.13e24 at ν = 41 as a record of the artefact. The memo's figures are
   the ARB ones.

---

## Review applied (2026-10-14; AI review by bb, `[auditor's tree]/review_wall3_P/REVIEW_wall3_P_2026-10-14.md`)

Pre-review copies: `out/turan_pre_review.md`, `out/turan_powersums_pre_review.py`, `out/turan_powersums_pre_review.txt`.
**The verdict NO is endorsed.** Final kill-test numbers, assigned by the lead: **KT20** and **KT21**.

1. **New numerical error: DH positivity ratios (fixed).**
   - `positivity()` used a real-point Taylor radius of about 4 for DH. That circle crosses DH's trivial zero at s = −1
     (a pole of f'/f and of ψ((s+1)/2)), so the trapezoid rule returned Laurent, not Taylor, coefficients.
   - The radius is now capped below |σ1 + 1| = 2.5.
   - Recomputed values: 18.21 (k = 1), 2.234e3 (k = 5), 1.379e6 (k = 10), 5.264e11 (k = 20), 2.009e17 (k = 30). They
     match bb's independent mpmath values 18.2 / 2.2e3 / 1.38e6 / 5.3e11 / 2.0e17.
   - Every occurrence is fixed (§0(4), §4.2). The conclusion stands, since the ratios are still > 1. Large k mostly
     measures geometry.
   - The ζ and EP5 radii were already safe.
2. **ν = 41 artefact.** The memo was already corrected via T; bb confirms 3.2200325e16. The script now sums the other
   zeros directly, without subtraction, and prints 3.22e16. `T_REQUEST.md` is annotated.
3. **Turán loss.** e^{−cN} is what Turán's theorem guarantees, not a proven minimum. The rate log(8e) is necessary for
   weighted sums (Makai); the pure-sum rate is open (Andersson's Problem (9)). "Futile" covers only general power-sum
   inequalities (§0(1), §1.3, §3.2(e)).
4. **VK integrality.**
   - The shift is the first display of the *proof* of Lemma 5.1, reused in (6.1).
   - Integrality also enters at Lemma 6.1, Lemma 6.2 and §7 (7.1), so "exactly one step" is dropped.
   - "267×" now compares the uniform VK form only. Bourgain's 13/84 is about 2.6× short, and the VK form beats the best
     known bound only for 1 − σ < 0.0048.
   - Constants confirmed by bb: 9.463, 133.66, B = 4.45, 1/49.13, 1/57.54, 0.0126.
5. **Reach.** Ω-results hold only infinitely often. The claim is restricted to uniform-in-t growth, with the
   averaged-growth escape (density only) noted. Ω input: Aistleitner 2016 (CITED-ABS via bb). "Beyond Lindelöf" → "not
   known to follow from LH".
6. **Selberg strip growth** "≍ |t|" is withdrawn (valid only for σ < 1/2). The replacement scale |t|^{2−2σ} is marked
   UNVERIFIED. KT14 for Z_Γ rests only on the integrality step being undefined.
7. **KT20.** "Equivalent to" → "derived from"; an independent proof of an equivalent bound is not circular. **KT21** is
   restricted to uniform growth. Both state that they kill neither dlVP, VK nor the Turán density theorems.
8. **§2.1a DMV.** The refuted range is min(1 − θ, (B(1−θ))^{−2}), and bb's cleaner positivity + VK argument is added.
   Only "integrality is NOT SUFFICIENT" is claimed; "necessary" is withdrawn as confounded, replaced by "this chain's only
   route past dlVP".
9. **Révész's π/2 theorem** is relabelled as a one-zero Ω-theorem (Mellin/kernel), not a Turán power-sum result.
10. **T certification of §D (after review).** The positivity ratios for ζ, EP5 and DH are ARB (`P_positivity_ratios.cert.json`;
    exact acb_series Taylor coefficients). DH: 18.211381 / 2233.5672 / 1.3793857e6 / 5.2641693e11 / 2.0087093e17.
11. **New calibration object (lead, from bb's review of track B).** WALL-3 B's ζ_TW (`wall3/B/beurling3.md`,
    `[auditor's tree]/review_wall3_B/`) has support exactly ℕ, positive weights, (R), ζ's VK growth near σ = 1, and an exact
    zero at 0.85 + 14.13i. Under RH it also has θ ≤ 0.435 (pointwise, proved under RH; observed ≈ 0.40; mean-square 0.35) and density. It passes this chain's integrality *and* positivity
    steps, so "integrality is not sufficient" is strengthened by an explicit object (conditional on RH). It lacks integer
    coefficients and the FE. Added to §2.1a.

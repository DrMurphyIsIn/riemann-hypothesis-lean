# PAR-1 track B1a: the parity barrier at source, and its link to comb twins (lead, 2026-10-20; rev 2)

conjecture1_proved = False. AI work. bb's REVIEW_B1a (14386830): PASS after A1–A3, applied in this rev 2 (pre-edit copy
B1a_sieve_pre_rev2_62fcd605.md). Nothing here is progress on RH. KT-PAR1 v3 IN FORCE (PLAN 033c93b5). This is
the reading PLAN §2 B1 requires before any 𝒮-premise argument is scored. Labels: CITED-READ (file:line), CITED-READ (secondary)
(a primary quoted by a paper read here), PROPOSED, FROM MEMORY.

**Source read.** J. Friedlander and H. Iwaniec, "Asymptotic sieve for primes", Annals of Math. 148 (1998), 1041–1065,
arXiv:math/9811186. Saved to par1/B/refs/math_9811186.pdf (md5 65e43ac4); text math_9811186.txt (e5434033), and line numbers below are
in that file. Also saved, not yet read: "The polynomial X² + Y⁴ captures its primes", arXiv:math/9811185 (refs/math_9811185.pdf).
- Not reachable here: Bombieri, "The asymptotic sieve" (1976); Selberg's papers on the limitations of elementary methods; Friedlander–
  Iwaniec, *Opera de Cribro*. Their content is used only as FI state it (CITED-READ, secondary).

## 1. The divisibility-sieve form (i) of the parity barrier, at source

- **Set-up** (:56–99). A sequence of nonnegative a_n, with congruence sums A_d(x) = Σ_{n≤x, n≡0 (d)} a_n (1.5), written
  A_d(x) = g(d)A(x) + r_d(x) (1.7), where g is multiplicative, 0 ≤ g(p) < 1, g(p) ≪ 1/p (1.8), and regular on average (1.9).
- **Level of distribution (R)** (:128–135): Σ_{d≤D} μ²(d)|r_d(t)| ≤ A(x)(log x)^{−2} for all t ≤ x, with x^{2/3} < D(x) < x (R1).
- **Bilinear hypothesis (B)** (:140–158): Σ_m |Σ_{N<n≤2N, mn≤x} γ(n)μ(mn)a_{mn}| ≤ A(x)(log x)^{−2}. It must hold for N in the range
  Δ^{−1}√D < N < δ^{−1}√x (B1), with sieve coefficients γ(n) = Σ_{d|n, d≤C} μ(d) (B2) and 1 ≤ C ≤ x/D (B3).
- **The parity barrier, as FI state it:**
  - "it was shown [S], [B] to be inevitable that, in the sieve's original framework, no such result was possible although one could
    come tantalizingly close. This general limitation is recognized as the 'parity problem'" (:17–23).
  - "with (R) alone one cannot capture the primes, even for D(x) = x^{1−ε}, which is the case treated by Bombieri [B]" (:194–195).
  - Bombieri's and Selberg's results are thus CITED-READ (secondary).
- **Selberg's twin** (:235–245). a_n = ½(1 + λ(n)), the indicator of integers with an even number of prime factors, so a_p = 0 for
  every prime. "This sequence satisfies (R) with D = x^{1−ε} but fails to satisfy (B)." The reason given is 2r_d(x) = λ(d)Σ_{ℓ≤x/d} λ(ℓ)
  + O(1), so μ(d)r_d(x) has constant sign on long ranges of d.
- **What breaks it** (:202–203, :226–228). "By introducing into the sieve axioms the additional hypothesis (B) we shall be able to
  resolve the 'parity problem'". "The source of cancellation in the bilinear form in (B) comes from the sign changes of the Möbius
  function µ(mn)". Also (:223–225): narrowing (B1) to N > √D "would not be able to break the parity problem", so the range of the
  bilinear form matters.
- **Theorem 1** (:169–176): under (R) and (B), Σ_{p≤x} a_p log p = HA(x)(1 + O(log δ/log Δ)).

## 2. The link to comb twins in 𝒮_θ, form (ii) (PROPOSED, for review)

PLAN v3 §3 (ii) defines 𝒮_θ for combs c ≥ 0 by equidistribution in progressions a mod q, q ≤ x^{θ−ε}. Form (i) concerns divisibility,
d | n. The proposed link:
- **Form (i) → form (ii).** Comb-form parity twins are combs carrying the prime number theorem's mass but supported on integers with
  the wrong parity. bb's A1: c(n) = κ·log n·1_{Ω(n)=2} with κ constant has mass ~ κ·x·log log x (bb COMPUTED Σ log n over Ω = 2:
  2.68x at 10⁶, 2.87x at 10⁷), so it cannot carry the prime number theorem's mass. Use instead c(n) = (Λ⋆Λ)(n)/log n on n = pq
  (bb COMPUTED: 0.82x at 10⁷, tending to x). It is also a convolution, which the level-of-distribution theorem below needs. Selberg's ½(1 + λ) is the form-(i) model.
  The comb's level of distribution in progressions at θ = 1/2 is a Bombieri–Vinogradov theorem for a bilinear convolution
  (products of two primes). Such theorems are known for general convolutions α ⋆ β with one factor in a suitable range
  (Bombieri–Friedlander–Iwaniec; Motohashi), but that is FROM MEMORY and owed at source before any twin is certified.
- **What the twin lacks, in both forms (A2).** In form (i), Selberg's twin satisfies (R) and fails (B) (:239). FI's (B) is a
  hypothesis on the sifted sequence, and its literal comb-form analogue is degenerate for Λ: Σ_m |Σ_n γ(n)μ(mn)Λ(mn)| = 0 for
  m, n > 1, because Λ vanishes on products. So in comb form it reduces to support (mass-on-primes) information, coherent with R1 and
  track A. The P₂ twin fails it, since μ(pq) = +1 and γ(q, C) = 1. Consistent with bb's Q5, what the twin lacks is cancellation, not
  bilinear structure.
- **Consequence for B3 (PROPOSED, A2).** The input B3 would need is a t-twisted (large-values) bilinear hypothesis on ζ's
  coefficients a_n = 1 with γ-weights. That is a new type of hypothesis, modelled on FI's (B), not FI's (B) itself. B3 must say where
  the absolute values sit in that t-twisted version, and should cite FI :228–232 (d must be well below N; (B) is realistic only for
  D > x^{2/3+ε}) for its ranges.

## 3. Bearing on the B1b map

- B1b found the zero-density chain's discarded structure to be the factorable a = μ_{≤y} ⋆ 1_{≤z}. In FI's vocabulary this is a
  γ-type sieve weight (B2) times a smooth factor. It is the kind of coefficient that appears inside (B), not (B) itself.
- **So the steps read use Type I (γ-weight) and ζ-moment information, and no (B)-type bilinear cancellation (A3).** This holds for
  TTY's Lemma 39 chain and GM's Theorem 1.1. GM's Type II zero count rests on Maynard–Pratt Lemma 24, which is unread, so the claim is
  qualified there. The detector's coefficients are exactly FI's γ(n, y) for n ≤ z. Whether a (B)-type input could be fed to large
  values at (9/13, τ₀*) is B3's question.
- **Not yet read at source:**
  - FI's x² + y⁴ (where (B) is proved, :262–265);
  - Heath-Brown's x³ + 2y³;
  - Matomäki–Radziwiłł;
  - Bombieri–Friedlander–Iwaniec / Motohashi (for the twin's level);
  - Maynard–Pratt Lemma 24.

  Until they are read, no twin is certified, and no 𝒮-premise argument is scored.

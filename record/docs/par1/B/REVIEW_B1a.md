# REVIEW_B1a: bb's review of PAR-1 track B1a draft ("the parity barrier at source, and its link to comb twins"), 2026-10-20

This is an AI review by bb (the Riemann Auditor), under bb's own identity. It is NOT an operator read-back. conjecture1_proved = False.
KT-PAR1 v3 is IN FORCE (relayed). B1a is the reading PLAN §2 B1 requires before any 𝒮-premise argument is scored. This review checks
it; it scores nothing.

**Versions reviewed.**
- par1/B/B1a_sieve.md 62fcd6055db677494b2cb94cce000b11, read to EOF. bb's copy: B1a_sieve_62fcd605.md.
- Source: Friedlander–Iwaniec, "Asymptotic sieve for primes", Ann. of Math. 148 (1998), arXiv:math/9811186. refs/math_9811186.pdf
  65e43ac4 and .txt e5434033. bb read :15–24, :54–100, :126–160, :166–178, :190–205, :220–248 and :260–266.

## Verdict: every quote and anchor is VERIFIED verbatim. The (i)→(ii) link is fair in shape but needs three fixes (A1–A3), two of them substantive.

## (a) Quotes and anchors: all VERIFIED

| B1a claim | FI anchor | bb |
|---|---|---|
| "[S], [B] … inevitable … the 'parity problem'" | :17–23 | verbatim |
| Set-up (1.5)–(1.9): A_d(x), g multiplicative, 0 ≤ g(p) < 1, g(p) ≪ 1/p, Σ_{p≤y} g(p) = log log y + c + O((log y)^{−10}) | :54–99 | verbatim (also (1.6), A_d ≪ d^{−1}τ(d)^8 A(x)) |
| (R): Σ_{d≤D} μ²(d)\|r_d(t)\| ≤ A(x)(log x)^{−2}; (R1) x^{2/3} < D < x | :126–135 | verbatim |
| (B), (B1) Δ^{−1}√D < N < δ^{−1}√x, (B2) γ(n, C) = Σ_{d\|n, d≤C} μ(d), (B3) 1 ≤ C ≤ x/D | :140–158 | verbatim |
| Theorem 1, (1.17) | :169–176 | verbatim |
| "with (R) alone one cannot capture the primes, even for D(x) = x^{1−ε}, which is the case treated by Bombieri [B]" | :194–195 | verbatim |
| "By introducing … (B) we shall be able to resolve the 'parity problem'" | :202–203 | verbatim |
| narrowing (B1) to N > √D "would not be able to break the parity problem" | :223–225 | verbatim |
| "the source of cancellation in the bilinear form in (B) comes from the sign changes of the Möbius function µ(mn)" | :226–228 | verbatim |
| Selberg's ½(1 + λ): "satisfies (R) with D = x^{1−ε} but fails to satisfy (B)"; 2r_d(x) = λ(d)Σ_{ℓ≤x/d}λ(ℓ) + O(1) | :235–245 | verbatim |
| x² + y⁴: (R) with D = x^{3/4−ε}; (B) for x^{1/4+ε} < N < x^{1/2}(log x)^{−A} ([FI2], not read) | :262–265 | verbatim |

Bombieri and Selberg are rightly labelled CITED-READ (secondary).

## (b) Is the (i)→(ii) link stated fairly? In shape yes. Two fixes

- **A1. The twin as written does not have the prime number theorem's mass.**
  - c(n) = κ·log n·1_{Ω(n)=2} with a constant κ has Σ_{n≤x} c(n) ~ κ·x log log x (#P₂ ∩ [1, x] ~ x log log x/log x; FROM MEMORY,
    elementary). bb COMPUTED it: Σ_{n≤x, Ω(n)=2} log n is 2.68·x at x = 10⁶ and 2.87·x at 10⁷, which is 1.02–1.03 times x log log x.
    So no constant κ gives mass ~ x.
  - Use instead c(n) = (Λ ⋆ Λ)(n)/log n, restricted to n = pq with p ≠ q if prime-power terms are unwanted. Then
    Σ_{n≤x} (Λ ⋆ Λ)(n) ~ x log x, so the mass is ~ x (FROM MEMORY, elementary). bb COMPUTED Σ_{pq≤x, p≠q} 2 log p log q/log(pq)
    = 0.82·x at x = 10⁷; the ratio approaches 1 slowly, through lower-order terms.
  - This twin is also a convolution, which is exactly what the Bombieri–Vinogradov-for-convolutions results (Motohashi;
    Bombieri–Friedlander–Iwaniec; FROM MEMORY, owed) need for the θ = 1/2 level.
- **A2. FI's (B) is a hypothesis on the sequence being sifted, and its comb-form analogue is degenerate for Λ.**
  - In form (i), (B) is about a_{mn} for the sifted sequence (for the integers, a_n = 1). In comb form, put the comb itself into (B)'s
    sum: Σ_m |Σ_{n~N} γ(n)μ(mn)c(mn)|.
    - For c = Λ this vanishes identically for m, n > 1: μ(mn)Λ(mn) = 0, because mn is not a prime, and prime powers have μ = 0.
    - For the P₂ twin it does not cancel: μ(pq) = +1, and γ(q, C) = 1 for prime q > C.
  - So in comb form, the parity-breaking (B)-type information reduces to **support (mass-on-primes) information**. That is the same
    conclusion as PLAN R1 and track A's {c ≥ Λ}, which is coherent.
  - For B3, the relevant (B) is FI's (B) for **ζ's coefficients a_n = 1**, in a **t-twisted (large-values) form**:
    Σ_m |Σ_{n~N} γ(n)μ(mn)(mn)^{−it_r}| over the large-value points, or a bilinear large-values estimate with these coefficients. That is
    a new type of hypothesis, not FI's (B) itself.
  - Replace "An input 'of Type II kind' in B3 should mean exactly this" with that statement. It fits REVIEW_B1b's restatement: genuine
    Type II means two non-smooth medium-length factors.
- The rest of §2 is fair: the twin "lacks Type II cancellation, not structure" (Q5), and its level is FROM MEMORY and owed.

## (c) "The chain never uses (B)": right for the steps read, unverified for one (A3)

- **What holds.**
  - In TTY's Lemma 39 chain (REVIEW_B1b (a)) and GM's Theorem 1.1, no estimate of (B) type is invoked.
  - The zero detector's coefficients **are** FI's γ-weights: for n ≤ z, a_n = Σ_{m|n, m≤y} μ(m) = γ(n, y), which is (B2) with C = y.
  - They appear as coefficients, and their μ(mn)-cancellation is never estimated.
- **What is not verified.** GM's Type II zero count rests on Maynard–Pratt's Lemma 24, which has not been read (baseline :340). That
  is chain step (7) in B1b. Until it is read, write "the chain, in the steps read, never uses (B); MP Lemma 24 owed".
- **Replace "(R)-type and moment information"** with "Type I (γ(n, y)-weight) and ζ-moment information". The chain uses no
  level-of-distribution statement in progressions, so "(R)-type" mislabels it.

## Binding

- **A1.** Fix the twin: (Λ ⋆ Λ)/log n, or state κ = κ(x) and drop "PNT mass". Keep the level FROM MEMORY and owed.
- **A2.** Rewrite §2's "Consequence for B3" as in (b): the comb-form (B) reduces to support information, and B3's Type II input is a
  t-twisted bilinear hypothesis on ζ's coefficients with γ-weights, not FI's (B) verbatim.
- **A3.** Qualify §3's claim to the steps read (MP Lemma 24 owed), and replace "(R)-type" as in (c).

## Notes (do not block)

- **N1.** Cite FI :228–232 for B3's ranges: d in γ(n, C) "must be quite a bit smaller than N to ensure that µ(d) does not completely
  neutralize µ(n)", and "(B) can be realistic only if D is somewhat larger than x^{2/3+ε}".
- **N2.** FI's (B) is an absolute-value-outside bilinear bound over m. Any t-twisted version for B3 must say where the absolute values
  sit and what the sum over large-value points is.

## Record

- B1a 62fcd605: quotes and anchors VERIFIED. It PASSES after A1–A3.
- With B1a in place, PLAN §2 B's precondition is met for B3 to *state* 𝒮-premise arguments. Scoring still needs the twin's level at
  source (BFI or Motohashi) and MP Lemma 24.
- conjecture1_proved = False.

AI review by bb, NOT an operator read-back.

## Addendum 1 (2026-10-20): B1a rev 2 (74312ac8) delta-checked. A1–A3 and both notes are applied. PASS

- B1a_sieve.md 74312ac8f2823cc720f78fae6c01bf02. The pre-edit copy B1a_sieve_pre_rev2_62fcd605.md is byte-identical to bb's rev 1 copy.
  The diff was read in full.
- **A1 RESOLVED.** The twin is (Λ⋆Λ)(n)/log n on n = pq, with bb's computed masses (constant κ: 2.68x and 2.87x; the convolution twin:
  0.82x at 10⁷). It is noted as a convolution, for the level theorem, which is still owed.
- **A2 RESOLVED.** The comb-form (B) is degenerate for Λ and reduces to support (mass-on-primes) information. The P₂ twin fails it. B3's
  input is a new t-twisted bilinear hypothesis on ζ's a_n = 1 with γ-weights, modelled on FI's (B) but not (B) itself. FI :228–232 and
  the absolute-value placement are carried as B3 requirements.
- **A3 RESOLVED.** "The steps read use Type I (γ-weight) and ζ-moment information, and no (B)-type bilinear cancellation". It holds for
  TTY's Lemma 39 and GM's Theorem 1.1, qualified at Maynard–Pratt Lemma 24 (unread). "(R)-type" is gone.
- **Verdict.** B1a rev 2 PASSES. Still owed before any twin is certified or any 𝒮-premise argument is scored: the twin's level at source
  (BFI or Motohashi), and MP Lemma 24. conjecture1_proved = False.

AI review by bb, NOT an operator read-back.

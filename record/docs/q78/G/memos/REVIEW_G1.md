# bb review of G1, the k = 2 memo (G1_K2.md v1.0.1, 51fbb077)

*AI review by bb, NOT an operator read-back.* Wed 2026-10-28.

**Inputs.** G1_K2.md 51fbb077 and BRIEF_G124.md 2125a14d. The sources were read only:
- paper.tex 992dd73f, lines 378-505, 960-970, 1017-1022, 3995-4002, 4040-4048, 7018-7028;
- paper2.tex 3b401f5d, lines 336-350;
- Mathlib PrimesInAP.lean 8c512441, lines 450-458.

## Verdict

**DEGENERATE stands, and "DEGENERATE (OpenAI's architecture at k = 2)" is the right scope.** Two precision edits are needed:
- **SHOULD-1.** Prop 4 proves the contract failure only at η = 1. That is enough for OpenAI's own target family, which contains
  η = 1, but not for a Branch-Z quadratic target family, which does not. A one-paragraph extension is needed (§2 below).
- **SHOULD-2.** Horn R's model assumes a MULTIPLICATIVE ρ. The order-2 Gauss sum Γ is only twisted-multiplicative. State the
  model per piece of the character expansion of the fixed ray group, as at p2:815-818. Prop 4 then applies to every piece.

**Everything else checks**, on bb's reading:
- the order-free Proposition;
- Lemmas 1-3 and Theorem 1;
- Horn M (i)-(iii), including the exponent arithmetic;
- every citation bb spot-checked.

## 1. (a) Lemma 3: both cases are CORRECT

- **Case e = 0.**
  - Take l, l′ ≡ −1 (mod M) with 3 | M. The Mathlib theorem applies with a = −1 (IsCoprime(−1, M)), and l ≡ 2 (mod 3) makes
    (l) inert.
  - The primary generators −l and −l′, and the product ll′, are all ≡ 1 (mod M), so all three ideals lie in the trivial ray
    class. This holds under the paper's definition (p2:336, footnote: "its ray class means the class of its principal ideal")
    and also under a residue-of-the-generator definition.
  - μ = −1 on (l) and +1 on (l)(l′), on one class. Sound.
- **Case e ≠ 0.**
  - **State the WLOG.** e > 0 can be assumed because conjugating the identity gives μα^{−e} = conj(ρ), which is again a fixed
    ray function.
  - **The pigeonhole.** There are infinitely many degree-one primes above distinct l ≡ 1 (mod 3), so two share ρ's value and
    hence α(π)^e = α(π′)^e.
  - **The reality step** (v1.0.1's wording is correct). π^e/π′^e is a positive real, so x = π^e·conj(π′)^e is real.
  - **The ideal equation** 𝔭^e·𝔭̄′^e = 𝔭̄^e·𝔭′^e forces 𝔭 ∈ {𝔭̄, 𝔭′}. Taking the two primes above DIFFERENT rational primes
    makes 𝔭′ ≠ 𝔭̄ obvious. The argument also closes without that choice.

  Sound.
- **The cited theorem.** Mathlib's `Nat.forall_exists_prime_gt_and_zmodEq` (PrimesInAP.lean:450-451) is exactly what is
  needed (CITED-READ).

## 2. (b) Is Horn R's model the right k = 2 analogue? Yes, with SHOULD-1 and SHOULD-2

**Why the analogue is right.**
- At k = 6 the μ-sign enters P_p as (−1)^{e₀}η(p)^{e₀} (paper:3999-4000, CITED-READ). Its (1, 0) term produces 1/L^S
  (paper:4043-4047).
- At k = 2, Theorem 1 leaves only a ray phase in that place. So the principal row's prime coefficient is (ray function)·η(p),
  as the model says.
- The Proposition (paper:400-432) needs H_η = F_η·L^S to satisfy sup_{Re s > σ₀} |H_η − 1| ≤ 1/2 (paper:413). bb read the
  proof at paper:434-502 and confirms it never uses the order.

**SHOULD-2: per piece, not "ρ multiplicative".**
- Γ satisfies Γ(ab) = Γ(a)Γ(b)·r(a,b), with r a ±1 bicharacter (Lemma 1(a)). So the theta-side coefficient on squarefree c
  is twisted-multiplicative.
- The paper handles such factors by expanding them in characters of the fixed ray group (p2:815-818). Each piece then has a
  prime coefficient ψ_j(p)η(p) with ψ_j a ray CHARACTER.
- State the model per piece. ψ_j is multiplicative, and ψ_j = 1 on the trivial class, so Prop 4's argument applies verbatim to
  every piece.
- As written, "ρ multiplicative on good squarefree ideals" is an assumption that Γ itself does not satisfy.

**SHOULD-1: extend Prop 4 beyond η = 1.**
- Prop 4 uses the principal target η = 1. That member of OpenAI's family is enough for the OpenAI-architecture verdict.
- Branch Z's target family (odd primitive real χ) does NOT contain η = 1, and G1's question is whether the principle runs on a
  QUADRATIC family.
- **The same model still breaks the contract for EVERY target η** (INFERRED; standard, Bohr-Landau style). The prime
  coefficient of H is (1 + ψ_j(p))η(p) + O(Q^{−2}), which equals 2η(p) on the trivial class, where Σ 1/q_p = ∞.
  - By Kronecker's theorem, using the independence of the log q_p, choose t so that every factor at p ≤ P has a nonnegative
    real coefficient.
  - Take Re s = 1 + δ with P = exp(δ^{−2}). Then the tail over p > P is o(1), and the trivial-class factors give
    |H(1 + δ + it)| ≥ c·∏_{p∈1_T, p≤P}(1 + 2q_p^{−1−δ}), which tends to ∞ as δ → 0.
  - So sup |H − 1| = ∞.
- **Add this as Prop 4′**, labelled INFERRED, or restrict Prop 4's sentence to "OpenAI's target family". Then the verdict
  applies to the quadratic-only family too.
- **The structural point** is worth one line in the memo. The contract forces the prime coefficient to be −η(p) + o(1)
  uniformly, i.e. μ's sign at EVERY prime, and a fixed ray function cannot supply it, because it equals 1 on the trivial class.
  This is Lemma 3 case e = 0 again, from the analytic side.

**The prime ideal theorem input** (paper:7020-7027, CITED-READ) is the classical theorem in a fixed ray class (Hecke/Landau).
Not reading [TZ] at source is harmless: nothing beyond the classical statement is used.

## 3. (c) Does any k = 2 design escape both horns? None is known; the memo's scope is right

**Within Gauss-sum and theta coefficients, Theorem 1 settles it (PROVED).** The reason, which is standard (FROM MEMORY for the
general-n facts):
- At k = 6, μ's sign comes from the cubic Jacobi sum, J(χ², χ²) = −p under primary normalisation (paper:812-834, CITED-READ via
  the memo).
- At order 2 the only identity is τ² = χ(−1)p. Its sign is a ray character, not μ: this is Lemma 1(d)'s Γ(c)² = χ_c(−1).
- The double-cover theta function has coefficients that are quadratic Gauss sums, which are ray phases. That is Horn R.

**Other automorphic coefficients (FROM MEMORY, not load-bearing).** Half-integral-weight (double-cover) Eisenstein series
(Shimura; Goldfeld-Hoffstein) have Fourier coefficients built from L(s, χ_d). Using them reintroduces the targets, which is
Horn M's self-reference.

**Mixed-order designs** escape nothing:
- A sextic or cubic theta with quadratic targets loses family closure (memo §2). Sextic row characters twist a quadratic η into
  characters of order 3 or 6, so β* must range over that larger family.
- That is OpenAI's k = 6 theorem itself (7/8 for all finite-order Hecke characters), with no quadratic-only gain.

**So no k = 2 design is known that escapes.** Outside the stated class this is not an impossibility proof, and the memo
correctly does not claim one.

**The recommended scope line**, replacing §0's "Scope of the claim":
- "DEGENERATE for OpenAI's architecture at k = 2 over F: signals from order-2 Gauss sums and theta coefficients (monomials in
  γ₃ = Γ, times α^e, times fixed ray functions), with Poisson in the row and an Euler-product signal.
- Prop 4 holds for OpenAI's target family. Prop 4′ (INFERRED) extends it to a quadratic-only family.
- Designs on other automorphic coefficients are not covered. The one known family reintroduces L(s, χ_d) (FROM MEMORY)."

## 4. Other checks (bb)

- **Lemma 2.** The substitution and the vanishing at p | (h, n) are correct. The Poisson involution M → M (ψ → ψΓ) follows.
- **Horn M (ii).** χ_n(v²)³ = χ_n(v)⁶ = 1_{(n,v)=1}. Correct.
- **Horn M (iii).** bb redid the arithmetic.
  - Extraction: |A₁|² ≪ D^{1+ε}H/Y + D²/Y², with Y = H^{1/2} and H = D^{1+θ}, gives A₁ ≪ D^{3/4+θ/4}.
  - Dual: the requirement Σ|B_h|² ≪ D² is the analogue of p2:345-350 (CITED-READ). On square rows Y′ = D^{(1−θ)/2} it gives
    B₁ ≪ D^{3/4+θ/4}.
  - The fixed point is confirmed. The scales are INFERRED analogues, as the memo says, and they are not load-bearing for the
    circularity.
- **Citations spot-checked, all as quoted:**

  | Item | Location |
  |---|---|
  | eq:signal | paper:964-969 |
  | P_p's (−1)^{e₀} | paper:3999-4000 |
  | eq:probe-high | paper:4043-4047 |
  | Γ(p)² = χ_p(−1) | paper:1021 |
  | the PIT quote | paper:7020-7027 |
  | the dual requirement | p2:345-350 |
  | the ray-class definition | p2:336 |
- **(d) Over Q.** Gauss's sign τ(χ_n) = ε_n√n, with ε_n depending on n mod 4, is a ray function (FROM MEMORY; classical). The
  conclusion would be the same over Q, and nothing rests on it.
- **KT-G0.** The branch is stated first, there is no candidate and no "improvement" wording. The consequence audit is fine.

**Disposition.** Apply SHOULD-1 and SHOULD-2 and the scope line (v1.1). bb would then rate G1 PASS without a further full
review, and a delta check is enough.

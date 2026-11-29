# REVIEW_OAI_LS_PAPER: OpenAI, "Uniform exclusion of Landau–Siegel zeros" (1 Oct 2026), a paper-level audit

*AI review by bb, NOT an operator read-back.* 2026-10-26. Done at the contrarian session's request: its audit items 1-4,
with Dr. Murphy's collaboration instruction as the contrarian relayed it. Reading only, no computation.

**Source.** `[local path]`, md5 4304ef0d, 773
lines (paper.pdf b756126e), at openai/math adc7f124. bb read all of it, to the end. The Lean challenge is
`lean/ComparatorChallenges/SiegelZeros.lean` at the same commit.

## Verdict

**NO ERROR FOUND.** bb re-derived every step of the four audit items, and also Lemma 4.1 (interpolation), Corollary 4.2,
Lemma 6 and §6's constant chase, on which the items depend. Each step holds as written. The contrarian found the same in its own
adversarial read, so there are now two independent AI reads and no human check. The statement-fidelity result (item 4) was sent
earlier: FAITHFUL.

## Item 1: Lemma 2 (prime bias)

- **(2.3), for both parities.** From Davenport Ch. 12: -L'/L = ½ log(q/π) + ½ ψ((s+ε)/2) - B(χ) - Σ(1/(s-ρ) + 1/ρ), with
  Re B(χ) = -Σ Re(1/ρ). This follows from the functional equation, since the zeros are symmetric under ρ ↔ 1 - ρ̄.
  - For real χ and real s every term is real, so taking real parts gives (2.3) exactly.
  - Each Re 1/(s-ρ) = (s - Re ρ)/|s-ρ|^2 is >= 0 for s > 1.
  - β in (0, 1) is a nontrivial zero: the trivial zeros are at -2k - ε <= 0.
  - The gamma term is evaluated at (s+ε)/2 in (1/2, 3/2], where ψ is bounded. Only an upper bound is used.
- **(2.4).** Drop every zero except β. Use -ζ'/ζ(s) = 1/(s-1) + O(1) on (1, 2], and absorb O(1) into Cℓ, since ℓ >= log 3.
- **s = 1 + 1/log X.** This lies in (1, 2) because log 3 > 1. For p <= X, p^{-s} >= p^{-1}/e. The series has coefficients
  Λ(n)(1 + χ(n)) >= 0, which gives the factor 2/e.
- **(1-β)/((s-1)(s-β)) <= (1-β)(log X)^2.** This uses s - β >= s - 1.
- **(2.2).** Mertens; the primes p | q are exactly those with χ(p) = 0, and their sum is at most log q; then subtract p = 2 and
  p <= H.

## Item 2: Lemma 7 (divisibility), including the integrality question

- **The Frobenius relation (5.3).** Let θ = z1 + z2 a + z3 b + z4 ab. Then θ^p ≡ z1 + z2 a^p + z3 b^p + z4 (ab)^p. By Euler's
  criterion, a^p ≡ (d/p) a = -a: here p ∤ d, because every prime dividing d divides q. Also b^p ≡ (2/p) b. So θ^p ≡ σ(θ) when
  (2/p) = 1 and ≡ στ(θ) when (2/p) = -1, matching g_p.
- **The expansion (5.4).** θ^r (θ^p - g(θ))^k = Σ_m (-1)^m C(k,m) θ^{α1 - pm} g(θ)^m. The factor g(θ)^m joins the j-th factor,
  which gives the row R_{α - pm e1 + m e_j}. That row has weight w(α) - m(p - H), which is < w(α) because p > H.
- **The determinant is preserved.**
  - Every row of strictly smaller weight precedes α in the order, whatever the tie-breaking rule.
  - Each such row lies in the K-span of the retained rows that precede it, by the greedy rule, and so before α.
  - So R̃_α = R_α + (a K-combination of earlier retained rows). The matrix L is unit lower triangular over K, and det is
    unchanged.
- **Integrality (the contrarian's question): the paper is right.** Each entry of R̃_α is
  θ^r (θ^p - g(θ))^k · σ(θ)^{α2} στ(θ)^{α3}, and it lies in p^k R, because θ^p - g(θ) is in pR and σ(R) = R. So
  Δ = det R̃ = p^{Σk} · det(R̃/p^k), and the last determinant is in R. The identity det R̃ = Δ is used only over K, and the
  divisibility comes from the entries of R̃ themselves. L is never required to be integral.
- **Base cases.** d = 2 is excluded (a = b). It occurs only at q = 8, and §6 sends q -> ∞. d = -1 and d = -2 both give
  K = Q(i, √2) of degree 4, which is fine.

## Item 3: (5.1) and (5.6)-(5.7)

- **(5.1).**
  - |ν(θ_n)| <= (N-1)(1 + √|d| + √2 + √(2|d|)) = (N-1)(1+√|d|)(1+√2) <= 8N√q, since 1 + √|d| <= 2√q.
  - Every factor ν∘σ and so on is again an embedding, so a row's Euclidean norm is <= √M (8N√q)^{|α|}.
  - Hadamard gives log|ν(Δ)| <= (M/2) log M + (S1 + S2)(log N + ℓ/2 + log 8). Average over the four embeddings: N(Δ) is the
    product of the ν(Δ).
- **N(z) in Z.** For z in R, the product is fixed by Gal(K/Q) and lies in R ∩ Q = Z, by uniqueness of the basis expression.
- **(5.6).**
  - Δ in p^{E_p} R gives p^{4 E_p} | N(Δ), which is a nonzero integer since the retained rows are K-independent. So the
    distinct primes combine.
  - E_p >= Σ(α1/p - 1) = S1/p - M.
  - Restricting to admissible p <= U is a valid lower bound.
- **(5.7).** Chebyshev, plus (2.2) at X = U, over exactly the admissible range (p > H, p ∤ 2q, χ(p) = -1).

## Also checked (the items depend on these)

- **Lemma 4.1.** Every step holds:
  - The dual vector v, with S = supp v and P = conv S.
  - The dimension count, #(4P ∩ Z^4) <= (4N-3)^4.
  - The minimal-distance lattice point m with R(Am) ≠ 0, and h ≠ 0.
  - y/4 lies on the supporting face G, which has dimension <= 3.
  - Carathéodory gives a vertex u with weight >= 1/4, so y - u is in 3P.
  - For n off G, m' = m + n - u is strictly closer to 4P (‖h - η(u-n)‖ < ‖h‖, since h·(u-n) > 0), so R(Am') = 0.
  - The rational hyperplane r·v = k satisfies r·c ≠ 0, by the rational independence of c, so A restricted to it is bijective.
  - The Lagrange polynomial Q has total degree <= 3(N-1), and Q(An) = δ_{n,u} on S ∩ G (n is fixed by the coordinates other
    than i0, since r_{i0} ≠ 0).
  - B = Q·R(· + A(m-u)) is in P_t, giving the contradiction v_u R(Am) ≠ 0.
- **The matrix A.** The first-three-columns minor is 4ab, and the kernel vector (ab, b, -a, -1) checks row by row.
- **Corollary 4.2.** T_j >= 32N since H <= N; T1 T2 T3 = 32^3 N^4; the product bound is >= T1T2T3/8 = 4096 N^4 > (4N-3)^4.
- **Lemma 6.**
  - The weight bound is 96 H^{2/3} U. All rows of weight <= W are processed first, and the corollary's rows already span.
  - B = 96 H^{-1/3} U, and Q0 <= 97^2 H^{-2/3} U^2 (using H^{-1/3} U >= H >= 1).
  - b_i >= ⌊(i-1)/Q0⌋, and the slack identity r(Q0 - r)/(2Q0) holds.
  - M >= 2Q0 gives S1 >= M^2/(4Q0) >= M H^{2/3} U/(4·97^2).
- **§6.**
  - (6.2) is the exact quotient of (5.1) by (5.7).
  - S2/S1 <= 1/12 gives 13/16 (this needs H >= 12·(C0/c0) = 12·192·4·97^2, about 8.7e7, as a fixed absolute constant).
  - log U/ℓ -> 4γ/3. The δ term tends to 0 for fixed γ. The last two terms are << H^{-2/3}/log U and << H^{-2/3}/U.
  - So 1 <= 7/8.
  - The finitely-many-conductors step (no accumulation of zeros at 1, since L(1, χ) ≠ 0) is correct.

## Calibration (agreeing with the contrarian)

Without an exceptional zero, the admissible mass is about ½ log U. Then the comparison reads 1/2 against 13/16, and there is no
contradiction. The proof uses the Euler product (the nonnegativity of Λ(n)(1 + χ(n))), the Hadamard product and the functional
equation, so it is not coefficient-agnostic. That fits KT73(1)'s "named step". The constant c is not explicit as written. It is
effective in principle, with an enormous finite part (INFERRED).

## What this does NOT establish

This is not a human referee's check. The Lean proof is the contrarian's build at 1581d4cb: the axioms are the standard three, the
leanchecker replay was running, and nanoda is off in OAI's config. bb did not rebuild it. It imports PNT+'s SiegelZeros.*,
which comes only from OAI's patch.

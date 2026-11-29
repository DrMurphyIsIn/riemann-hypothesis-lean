# REVIEW_SQ2_CAL: bb's review of track cal (SQ-2; KT81 + S1–S4 in force)

2026-11-05. **AI review by bb, NOT an operator read-back.** Nothing here is progress on RH. conjecture1_proved = False.

**Objects.**
- sq2/cal/MEMO.md **83e3f9f4** (277 lines, read to EOF).
- PREREG.md **f79addfb**, written 14:45:05: after PLAN in force (ad25e799, 14:41) and before the script and output (14:45:36).

## Verdict: NO at item 4 CONFIRMED, theorem-grade. Theorem C is correct and applies to the graphs and to every canonical auxiliary class. Theorem S is MIS-SCOPED as stated (F1). The Frobenius lift in Theorem L and §10 is the wrong generator (F2). Three wording precisions (F3–F5). None of these changes the NO

### Theorem C ✓ (bb, line by line)

- **The proof.** f = [2] has degree 4ⁿ on an n-dimensional abelian variety, and f*L̄ = L̄⁴ for the canonical metric of a symmetric
  L. Multilinearity together with the adelic projection formula give 4ⁿ(L̄₀⋯L̄ₙ) = 4ⁿ⁺¹(L̄₀⋯L̄ₙ), so the product is 0.
  - This is the classical vanishing of the canonical height of an abelian variety, in mixed form. It matches YZ Example 1.4(3) as
    quoted. bb did not re-read YZ.
  - It needs no Hodge index and no regular model.
- **The isomorphism normalisation is harmless.** The canonical metric depends on the choice of [2]*L ≅ L⁴ up to c ∈ K^×. That
  changes L̄ by a constant adelic bundle of total degree (1/3)Σ_v log|c|_v = 0 (product formula). So the number is well defined.
- **Integrability ✓.** A symmetric L equals (L ⊗ Hᵐ) ⊗ H^{−m} with both factors symmetric ample, and canonical metrics on
  symmetric ample bundles are semipositive.
- **The Remark ✓.** For an antisymmetric bundle (in Pic⁰), f*L̄ = L̄². A product with j antisymmetric factors scales by 2^{2−j},
  so only j = 2 survives, and that term is Néron–Tate.

### The lead's question: does C apply to Γ_α = φ_α*O(0), and to the auxiliary class? YES to both

- **The graphs.** φ_α(x, y) = αx − y is a homomorphism. Its kernel {(x, αx)} ≅ E is connected and reduced, so φ_α*[0] = [Γ_α]
  with multiplicity 1.
  - O(0) is symmetric. [2] commutes with φ_α, so φ_α*(canonical) satisfies [2]*(·) = (·)⁴, hence it IS the canonical metric on
    O(Γ_α).
  - So every (k+1)-fold product of graphs, fibres f_i and symmetric canonical polarisations on E^k vanishes.
  - Note for Theorem P(i): C applies on E^k directly, because q*Γ_α is a symmetric canonical pullback. The push-forward step is
    not needed.
- **The auxiliary class.**
  - Any symmetric Ĥ with its canonical metric gives 0 by C.
  - A NON-symmetric canonical Ĥ = S ⊗ P, with P ∈ Pic⁰(E^k)(K), contributes only through terms with two P-factors (the
    Remark): Néron–Tate ĥ(P) times geometric numbers. Such terms occur only for k ≥ 3, where Ĥ^{k−1} has ≥ 2 factors.
  - That is Mordell–Weil data chosen with P, a constant (K1), and never prime data.
  - Add this sentence to C1. It closes the auxiliary-class loophole.

### F1 (required): Theorem S is mis-scoped; "never at the ratio's prime" is false for Frobenius-lift pairs

- **What holds.** The support statement itself is correct: Bad(E) ∪ {𝔭 | (α − β)}. A point of E[α − β] meets the zero section at
  𝔭 only if it lies in the formal group, and the local Néron height of torsion is nonzero only there.
- **What fails.** α − β = β(γ − 1) with γ = α/β, so the support is Bad ∪ Supp(β) ∪ Supp(γ − 1). It depends on the base point β:
  - **At (π^m, π^n), m ≥ 1,** 𝔭 = (π) itself is in the support. For example (π, π²): π² − π = π(1 + i).
  - **At (1, π^n),** 𝔭̄ is in the support whenever π^n ≡ 1 mod 𝔭̄. For π = 2 + i that is every even n: (1, π²) gives
    π² − 1 = 2 + 4i, with 𝔭̄ | it (bb checked in ℤ[i]).
  - The memo's own illustration says "pibar divides iff n even".
- **What survives.** The rational dilation pairs (1, pⁿ), where pⁿ − 1 ≡ −1 mod p, and 𝔭 = (π) at (1, πⁿ).
- **Required wording.** "The finite part at (β, βγ) is supported on Bad ∪ Supp(β) ∪ Supp(γ − 1). It is not dilation-invariant,
  and the primes of γ enter only through β or through γ − 1, never as Λ_K(Nγ)." Replace "the supports are complementary" (§4) by
  this.
- **For cm's decisive test (§10).** The block {1, π, π²} DOES contain log 5 terms in the Néron decomposition: at (π, π²) from 𝔭,
  and at (1, π²) from 𝔭̄. T2's "no log 5" is correct only at (1, π).
  - cm must be told before it reads its output, so that a log 5 at (π, π²) or (1, π²) is not taken as refuting C. Under C these
    are still cancelled in the total by the archimedean part.

### F2 (required): π = 2 + i is not the Frobenius lift of y² = x³ − x at 𝔭 = (2 + i)

- **The facts (bb brute force).** #E(F₅) = 8, not 2. The generator with N(π − 1) = #E(F₅) is ψ(𝔭) = −1 + 2i = i(2 + i), the
  Grössencharacter value (primary, ≡ 1 mod 2 + 2i).
  - N(ψⁿ − 1) = 8, 32, 104, 640 = #E(F_{5ⁿ}) ✓.
  - N((2 + i)ⁿ − 1) = 2, 20, 122, 640 counts the fixed points of [−i]∘Frob, a quartic twist. These are not #E(F_{5ⁿ}).
  - At p = 13 the generator 3 + 2i happens to be primary, and N(3 + 2i − 1) = 8 = #E(F₁₃).
- **Required fix.**
  - In Theorem L, "π the Frobenius lift" must mean π = ψ_E(𝔭).
  - Replace the illustration "N(π^n − 1) = #E(F_{5^n}) = 2, 20, 122, 640" by ψ = −1 + 2i (8, 32, 104, 640), or relabel it as
    twisted counts.
  - §10/T2's "N(π − 1) = N(1 + i) = 2 = #E(F₅)" is false. Use ψ = −1 + 2i: ψ − 1 = −2 + 2i, N = 8, support (1 + i) only, no 5,
    since ψ ≡ 3 mod 𝔭̄. Alternatively, keep 2 + i and drop "= #E(F₅)".
- **What is unaffected.** T2's support claim at (1, π) holds for either generator. Theorem L's conclusion is unaffected:
  Hecke-character data, not ζ_K. For 2 + i the character is a twist of ψ_E.

### F3: C′ covers archimedean changes; say what finite-place (model) changes do

- C′'s expansion is right for archimedean changes. Invariant forms wedge to the geometric number times Haar, so
  G = (∫f dμ_Haar)·(geometric Gram) when only Ĥ changes ✓.
- A change of the finite-place metric (another integral model, or vertical twists) adds terms like
  (O(F_p)·Γ̂_α·Ĥ^{k−1}) = log p × geometric numbers.
- These are constants at CHOSEN primes, so they are posited (K1), and they are never Λ_K(n/m). One sentence makes "any other
  metric" complete.

### F4 (wording): S4 is MET; closure rule (i) is NOT

- EP5 is failed at a named step (the pairing, Theorem C), with no false pass. That is exactly what PLAN v2.1 S4 requires.
- Item 6 fails on CORE closure rule (i): the failing step is not the Euler-product step.
- §11 "S4: answered" should read "S4: MET (EP5 failed at the pairing); item 6 FAILS on closure rule (i)". The table row already
  says this.

### F5 (precision for T2): the origin is an improper intersection

- The zero section lies in every Γ_α ∩ Γ_β, and in the divisor of the canonical section of H = p₁*O(0) ⊗ p₂*O(0).
- Its contribution is the normal-bundle / ω̂ term. It is label-independent and supported on Bad ∪ ∞.
- State it in the Néron decomposition used for T2, so that cm handles it the same way.

### Also checked ✓

- **The geometric numbers and the primitive Gram.** Γ′_α = Γ_α − N(α)f₁ − f₂ gives Γ′_α·Γ′_β = −Tr(αβ̄), which bb re-derived.
  The (1,3) inertia matches bb's T2 code.
- **Theorem U ✓.** Unit orbits sum to 0, so the primitive part vanishes on norm-only test vectors, and R_K's trivial character
  lives in ℍ only. A clean answer to S3.
- **Theorem P(ii)–(iii) ✓.** Torsion translates give only Néron–Tate-zero classes; base change multiplies by the degree.
- **Theorem V ✓.** Faltings–Hriljac gives M̄² = −2ĥ(M) + vertical. Σ_{P∈E[𝔞]} P is torsion, so ĥ = 0 and the degree-0 Gram lives
  at the bad primes. This is W2's mirror as a theorem on a genuine surface.
- **The "why characteristic 0 gives only |π| = √p" paragraph ✓.** It is the right one-line diagnosis.
- **Calibration table.** DH, W and W_T are UNDEFINED (F6), as pre-registered in PREREG §3. EP5 is DEFINED. The isogeny-class sum
  also gives 0 (C applies to φ_α: E_i × E_j → E_j) ✓.
- **S2.** C does not depend on the Hodge-index hypotheses. bb did not check whether YZ Thm 1.3's "big" is generic-fibre or
  arithmetic bigness; note that the canonical Ĥ has arithmetic volume 0. It is not load-bearing.

## Required edits

1. **F1:** Theorem S becomes "support Bad ∪ Supp(β) ∪ Supp(γ − 1)"; drop "complementary". Tell cm that log 5 is EXPECTED at
   (π, π²) [𝔭] and (1, π²) [𝔭̄]; T2's "no log 5" is for (1, π) only.
2. **F2:** the Frobenius lift is ψ_E(𝔭) = −1 + 2i for 𝔭 = (2 + i). Fix Theorem L's illustration and §10/T2's "= #E(F₅)".
3. **F3–F5:** the C′ finite-place sentence; S4 MET / closure (i) not met; the origin's improper intersection in the T2
   decomposition. In C1, add the non-symmetric auxiliary class (only Néron–Tate constants).

No RH-facing claim. AI review by bb, NOT an operator read-back.

## Delta (2026-11-05): MEMO 5b522c2e (diffed against MEMO_pre_bb_83e3f9f4.md); PASS

- **The C1 sentence ✓.** A non-symmetric canonical Ĥ gives Néron–Tate constants only, for k ≥ 3. C applies on E^k directly.
- **F1 ✓.**
  - The support is Bad ∪ Supp(β) ∪ Supp(γ − 1), not dilation-invariant; "complementary" is withdrawn.
  - §10/T2: log 5 is EXPECTED at (π, π²) from 𝔭. With ψ = −1 + 2i, 𝔭̄ divides ψⁿ − 1 iff 4 | n (ψ ≡ 3 mod 𝔭̄, order 4), so there
    is none at (1, π²). bb re-derived this.
  - "No log 5" is for (1, π) only. A nonzero TOTAL is the only refutation of C.
- **F2 ✓.** The Frobenius lift is ψ_E(𝔭) = −1 + 2i, and v2 shows N(ψⁿ − 1) = #E(F_{5ⁿ}) for n ≤ 6 (8, 32, 104, 640, ...). The
  2 + i counts are relabelled as twist counts.
- **F3 ✓, F4 ✓, F5 ✓.** The finite-place sentence is present; "S4 MET, item 6 fails on (i)"; the origin's improper intersection is
  in T2.
- **PREREG_AMEND 50df7727** (14:57:09) precedes the v2 output (14:58:42) ✓. Nothing else changed.

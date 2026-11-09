# ADIST_DESIGN: using the distribution of leading coefficients in the lower bound

ehc1-o, 2026-10-23. This is a design only: nothing here is built. The build waits on ehc1-best-o's BEST.md and the lead's
go. Labels: COMPUTED (numerics/adist_estimate.py, adist_estimate.out), NEW and PROVED (vendored v1.2.0, file:line),
FROM MEMORY (never load-bearing). Not RH work. conjecture1_proved = False.

## 1. What the lever is

At σ = 1 - δ, the pole coefficient of class C is coeffR(a_C) = a_C^{-δ} · C₁ (`coeffR_eq`). The remainder majorant
carries the same factor:
- BgR(a_C) = 2·2^{σ-1/2} κ_c · coeffR(a_C) (`BgR_eq`);
- BgRL(a_C) = 2 λ^{-(σ-1/2)} κ_λ · coeffR(a_C) (`BgRL_eq`).

So the exact class-sum inequality behind (L) is

  Z₂ · (Σ_C a_C^{-σ}) < C₁ · (|ζ(1-2δ)| + k) · S,   where S := Σ_C a_C^{-δ},

and k is the remainder factor. v1 used a_C^{-δ} ≤ 1, that is S ≤ h. Any bound S ≤ θh + E with θ < 1 improves c1.

## 2. The injection: classes into integral ideals, by norm (no binary forms needed)

The construction:
- For the Hermite representative of class C: J = J_C ∈ C⁻¹ with data (A, B, C) (HCN `exists_classReps`,
  ClassPartition.lean:523).
- A ∈ J, because A is the least positive integer in J (`IsHermite`). So (A) ⊆ J, and in a Dedekind domain J ∣ (A).
- So there is an integral ideal **I_C with (A) = J_C · I_C**.

Its properties:
- **Class.** mk0 I_C = mk0((A)) · (mk0 J_C)⁻¹ = 1 · (C⁻¹)⁻¹ = C. So C ↦ I_C is **injective**, because each ideal lies in
  only one class.
- **Norm.** N((A)) = A² (finrank 2), and N(J_C) = AC (`IsHermite.absNorm_eq`). So N(I_C) = A/C = formA A C = a_C. This is
  also Q_J(1, 0) = N(A)/N(J), the value the form takes at (1, 0).

Hence, for every X ≥ 1:

  #{C : a_C ≤ X} ≤ M(X) := #{integral ideals I of O_K : N(I) ≤ X},

and, since a^{-δ} ≤ 1 on a ≤ X and a^{-δ} ≤ X^{-δ} on a > X:

  **S ≤ M(X) + h X^{-δ}.**

The same injection bounds any decreasing weight f: Σ_C f(a_C) ≤ Σ_{N(I) ≤ X} f(N(I)) + h f(X).

## 3. The ideal count M(X)

The classical bound is that the number of ideals of norm n is r(n) = Σ_{k|n} χ(k) ≤ τ(n), so
M(X) ≤ Σ_{n≤X} τ(n) ≤ X(log X + 1) (FROM MEMORY; the Dirichlet divisor sum). A primitive-ideal or reduced-form count
gives Σ_{a≤X} 2^{ω(a)} instead, about (6/π²) X log X. That only changes the constant.

**Why nothing much better is available.** For X ≤ √d, the average of r(n) over n ≤ X is not controlled by any cheap
input. Character sums of length < √d are not small under the trivial or Pólya–Vinogradov bounds. The heuristic count
X·L(1, χ) ≈ πhX/√d would need a lattice-point error term that is not provable for X < √d.

## 4. The resulting bound, and how much it buys (COMPUTED)

From §1 and §2:

  h ≥ (Z₂/(C₁(|ζ(1-2δ)| + k)) − M(X)) · X^δ,   with δ = c/L and X = √d / L^j.

To keep M(X) ≲ h we need X ≲ √d/L², and then X^{-δ} = e^{-c(1/2 - j log L / L)}. The gain therefore arrives only like
log L / L.

Results (adist_estimate.out: best over c ∈ [0.5, 4], j ∈ [1, 6]; λ-remainder; π²/6; tan bracket):

| d | h·L/√d without ADIST | with ADIST | best c, j |
|---|---|---|---|
| 1e4 | 0.1923 | 0.0798 | worse |
| 1e6 | 0.1942 | 0.1806 | worse |
| 1e8 | 0.1944 | 0.2012 | +3.5% |
| 1e10 | 0.1943 | 0.2131 | +9.6% |
| 1e12 | 0.1942 | 0.2236 | +15% |
| 1e20 | 0.1938 | 0.2545 | +31% |
| 1e50 | 0.1932 | 0.3063 | +59% |
| 1e100 | 0.1929 | 0.3355 | +74% |

The asymptotic limit is ζ(2)/(π e/2) = 0.3852. Optimizing c in e^{c/2}/c gives c = 2, against e^c/c with c = 1, so c1
**doubles** as d → ∞ and D(h) improves by a factor of 4. In the range that matters for D(h) at h ≤ 10⁴ (d ≲ 10¹⁰) the
gain is at most about 10%, and below d ≈ 10⁷ the bound is worse. A theorem would take max(old, new).

**Conclusion for the lead.** ADIST is the only lever that changes the asymptotic constant. It is a weak lever over the
d-range where LemmaLab's thresholds live. To close a factor 1.5–2.9 in D(h) at h ≤ 10³ it is not enough on its own.

## 5. Lean plan (NEW unless marked; estimates)

| step | content | lines | risk |
|---|---|---|---|
| A1 | I_C: from `IsHermite` (A ∈ J, `Ideal.dvd_iff_le`), the ideal I with (A) = J·I; `absNorm_span_singleton`, with Algebra.norm ℤ of A ∈ ℤ equal to A² (finrank 2); absNorm I = A/C; mk0 I = Cl from mk0 J = Cl⁻¹ (`exists_classReps`) and mk0 of a principal ideal = 1 | 120–180 | low |
| A2 | injectivity of Cl ↦ I_C, and #{Cl : a_Cl ≤ X} ≤ #{I : absNorm I ≤ X} (Finset card with `Ideal.finite_setOf_absNorm_le` or a Fintype on the bounded set) | 60–100 | low |
| A3 | **the ideal count**: #{I : absNorm I = n} ≤ τ(n) for quadratic K, via factorization into primes over p (split: k+1 ideals of norm p^k; inert: ≤ 1; ramified: 1) using CN-1's splitting/ramification modules (CN1.Foundations.{Splitting, Ramified}, `absNorm_maximal_cases`); multiplicativity over coprime norms | 400–800 | **high**: multiplicativity and the prime-power case are the bulk |
| A3' (alternative) | count primitive ideals via the Hermite normal form: I primitive of norm n ↔ b mod 2n with b² ≡ -d (mod 4n); Σ_{n≤X} #roots ≤ Σ 2^{ω(n)+1}; CRT and Hensel for the root count | 500–900 | high |
| A4 | Σ_{n≤X} τ(n) ≤ X(log X + 1): τ = 1 * 1, swap of sums, harmonic bound (Mathlib `harmonic_le_one_add_log`) | 80–150 | low |
| A5 | the class-sum assembly with S: a variant of `classSum_lt_zero_y0` keeping a_C^{-δ} in the pole and remainder terms (`re_class_ge_minus`, `_lam` with coeffR a in place of C₁) | 80–120 | low |
| A6 | explicit form and numerics for the chosen (c, j); max with the old bound | 100–200 | medium |

**Total: about 850–1550 lines.** A3 is the critical path.

**K2 (no circularity) is safe by construction.** Nothing here mentions a class-number table or a classification:
- A1–A2 use only `exists_classReps` and Mathlib's class group;
- A3 is a statement about ideals of a fixed field.

The audit allowlist would add CN1.Foundations.{Splitting, Ramified}, already PROVED modules with no classification
content, and Mathlib's ideal norm theory.

## 6. Cheaper partial versions (if the lead wants something in between)

- **A1 + A2 + a crude count.** Replace A3 with M(X) ≤ #{(A, C, B) : C ∣ A, AC ≤ X, 0 ≤ B < A}, i.e. Hermite data with B
  reduced mod A. This is useless: it is about X². There is no cheap substitute for a root count.
- **Bootstrap without counting.** None found. Any bound on #{C : a_C ≤ X} below h needs the arithmetic of ideals of
  norm ≤ X.

Recommendation: build ADIST only if BEST.md shows that the target constants need the asymptotic gain, for example if the
headline is "c1 → 0.385" or if D(h) matters for h ≳ 10⁶. For the h ≤ 10⁴ range, the cheap items and the λ-remainder
already give c1 ≈ 0.194–0.200 against 0.1837 in v1. The bigger practical lever there is a per-d explicit statement.

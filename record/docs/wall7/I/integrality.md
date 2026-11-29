# WALL-7 / I: what the integers alone prove at θ = 0 (the Gelfond–Schnirelman ceiling)

2026-10-15. Track I, answering PLAN.md's I bullet. All AI work, not reviewed. **conjecture1_proved = False. This is not
progress on RH.** Labels: PROVED / COMPUTED / CITED-READ (I read the source) / CITED-ABS (abstract, or the statement as
quoted by a source I read) / FROM MEMORY. Sources are listed in SOURCES.md; the fetched PDFs and the verbatim passages
I rely on are under out/sources/ and out/quotes.txt. Numerics: out/gs_numerics.py → out/gs_numerics.txt; the explicit
certificate: out/gs_certificate.py → out/gs_certificate.txt, out/gs_certificate.json.

## 0.0 Definition: "integrality-only", and the levels of arithmetic input (fixed before arguing)

A mechanism for a bound on ψ is **integrality-only (level 0)** if its arithmetic content is exactly the following.
- (L0-a) Objects in ℤ[x] or ℤ[x_1, …, x_n], and the moment identities ∫_{[0,1]^n} x^α dx = ∏_i (α_i + 1)^{−1}: consecutive
  integers as reciprocals of Lebesgue moments. Equivalently (Habsieger–Salvy 1997 (1), CITED-READ): the integrals of the
  integer polynomials of degree < N are exactly ℤ/lcm(1, …, N).
- (L0-b) The discreteness step: a nonzero element of (1/D)ℤ has absolute value ≥ 1/D, with D = lcm(1, …, N) = e^{ψ(N)}.
  The identification lcm = e^ψ is the only place where primes enter: every prime at its exact position, multiplicity
  exactly 1, in the system ℕ.
- (L0-c) Elementary real estimation of the explicit number so bounded: |∫P| ≤ ∫|P| ≤ ‖P‖_∞, nonvanishing via P² or P ≥ 0,
  and the approximation theory of integer polynomials on a compact set (integer Chebyshev constants, weighted capacities).
- (L0-d) Monotonicity of ψ (Λ ≥ 0), to pass from averaged to pointwise statements.
Not allowed at level 0: convolution identities of arithmetic functions (Λ * 1 = log, μ * 1 = δ, Legendre's
v_p(n!) = Σ_k ⌊n/p^k⌋), Stirling's formula applied to arithmetic sums, Möbius inversion, Tauberian arguments, any
Dirichlet series as an analytic object beyond its half-plane of absolute convergence (continuation, the pole as an
asymptotic N(x) = Ax + o(x) of any other system, FE, Γ-factor, zeros, ζ(1+it) ≠ 0, the explicit formula), mean values,
and any upper bound on ψ supplied from outside. Positivity of the multiplicities enters only through (L0-c)/(L0-d).

The levels above it, used in §4 to place every PNT-strength argument:
- **Level 1: multiplicativity, first order** (the Euler product's combinatorics). Adds one convolution identity
  (Λ * 1 = log, i.e. Legendre's formula) and Stirling: Chebyshev 1852. Two-sided bounds.
- **Level 2: multiplicativity, second order, plus a Tauberian step.** Adds Möbius inversion (μ * 1 = δ), Selberg's
  symmetry formula with its elementary asymptotics (Σ_{n≤x} 1/n = log x + γ + O(1/x)), then a compensation / Tauberian
  argument: Erdős–Selberg 1949. The PNT with no error term. This is still "elementary" (no continuation), which is why
  "elementary" and "integrality-only" must not be conflated: the elementary proof of the PNT is level 2, not level 0.
- **Level 3: analytic.** Continuation past Re s = 1 (de la Vallée Poussin; Beurling for generalized systems), the FE,
  the zeros: error terms and, at the top, RH.
The ceiling claims of this memo are about level 0 only; they are a theorem for one variable (§3) and, for the
several-variable level-0 method, a fixed-weight theorem with an open supremum (Pritsker's Problem 1.4). The level
scheme itself is my bookkeeping, not a result.

## 0. The short version

- **The mechanism.** For P ∈ ℤ[x] of degree n, ∫_0^1 P dx = Σ a_k/(k+1) ∈ ℤ/lcm(1, …, n+1), and lcm(1, …, N) = e^{ψ(N)}.
  If the integral is nonzero, lcm(1, …, n+1)·|∫P| ≥ 1, so ψ(n+1) ≥ −log|∫_0^1 P| ≥ −log max_{[0,1]}|P| (CITED-READ:
  Pritsker 2005b (1.5)–(1.6); Diamond 1982 p. 580–581 (a)–(c); Habsieger–Salvy 1997 p. 763 (1)). Taking P = Q² gives
  lim inf ψ(x)/x ≥ −log t_ℤ([0,1]), where t_ℤ([0,1]) = lim (min_{0≠Q∈ℤ_n[x]} ‖Q‖_{[0,1]})^{1/n} is the integer Chebyshev
  constant. The PNT would follow if t_ℤ([0,1]) = 1/e = 0.3679.
- **The ceiling (one variable).** t_ℤ([0,1]) > 1/e: Gorshkov 1956 (CITED-ABS via Pritsker 2005b p. 2 and 2005a p. 5);
  the Gorshkov polynomials give t_ℤ ≥ 0.420726 (CITED-READ, Pritsker 2005a (1.18); constant not re-verified by the
  reviewer). Current brackets: 0.4213 ≤ t_ℤ([0,1]) ≤ 0.422685 (lower: Pritsker 2005a, not re-verified by the reviewer;
  upper: Flammang 2014; CITED-READ via Niedbala Giraudin 2026 p. 1
  and Pritsker 2005b p. 2), i.e. **c_1 := −log t_ℤ([0,1]) ∈ [0.8611, 0.8644]**. The theorem behind the upper end is
  **Pritsker 2005a (J. Anal. Math. 96), Theorem 3.1, p. 12 (CITED-READ; its constants not re-verified by the
  reviewer): 0.4213 < t_ℤ([0,1]) < 0.4232**, i.e.
  C ∈ ]0.85991, 0.86441[ in Sanna's notation; Sanna 2017 p. 639 (CITED-READ): "As a consequence of Pritsker's result,
  the Gelfond–Shnirelman–Nair method cannot lead to a lower bound better than ψ(x) ≥ 0.86441·x". (The lead's brief
  places this Theorem 3.1 in the Canad. J. Math. paper, arXiv 1307.5361, which contains no such theorem: the two 2005
  papers were conflated. Bazzanella–Sanna 2026, arXiv 2604.15157 p. 2, prints the interval reversed and the cap as
  0.85992, a slip: the cap is the upper end.) The 2026 preprint on t_ℤ narrows the bracket to [0.4222286000,
  0.4226846976], i.e. c_1 ∈ [0.86113, 0.86221] (CITED-READ, preprint, certificates not run by me).
  So "c ≈ 0.86" in the brief is c_1; it is the integer transfinite diameter of [0,1], **not** a weighted capacity, and it
  is **not Pritsker's constant**: Pritsker's contribution is the lower bound t_ℤ ≥ 0.4213 (c_1 ≤ 0.8644; not re-verified
  by the reviewer). "Optimal" is
  tautological for the one-variable method (c_1 is the infimum over all integer polynomials); its numerical value is
  bracketed, not known. Habsieger–Salvy 1997 p. 764 (CITED-READ): "Therefore one cannot prove the prime number theorem in
  this way." Diamond 1982 p. 581 (CITED-READ): one-variable polynomials nonnegative on [0,1] "cannot achieve the bound
  lim ψ(x)/x ≥ .9 [Apa]".
- **The ceiling (several variables; this is where the weighted capacity lives).** Trigub 1971, Nair 1982b, Chudnovsky 1983,
  Pritsker 2005b (CITED-READ in full): integrals over [0,1]^n of squared weighted Vandermonde determinants give
  ∫_1^x ψ(t) dt ≥ B(w)·x²/2 + O(x log² x) with B(w) = −2 log c_w/(4α+3), c_w a weighted capacity (Thm 1.1); the
  Nair–Chudnovsky weight (x(1−x))^{0.195} gives **B = 0.99035** (Cor. 1.2; my recomputation 0.99036, COMPUTED). This is
  a bound on the **integral** of ψ. Pointwise, monotonicity of ψ (positivity of the multiplicities) turns the window
  form (3.6) into ψ(x) ≥ 0.812x (COMPUTED from (3.6)), weaker than the one-variable 0.861. **B(w) < 1 for every fixed
  polynomial-type weight (Prop. 1.3, PROVED)**, but the proof is indirect: the error term O(x log² x) contradicts
  Littlewood's ∫_1^x ψ − x²/2 = Ω_±(x^{3/2}) unless B < 1. Whether sup_w B(w) = 1 (a sequence of weights reaching the PNT)
  is **OPEN** (Pritsker Problem 1.4). No form of the method gives an error term; the shape "lower bound + O(x log² x)" is
  exactly the shape the zeros forbid from being sharp.
- **Two precisions (I1, from the contrarian's final pass; pre-edit copy at out/integrality_pre_i1.md).** (1) The cap on
  the several-variable level-0 method, B(w) < 1 for every fixed weight, is proved only through Littlewood's Ω_±(x^{3/2})
  oscillation of ∫_1^x ψ(t) dt − x²/2 (the integrated form of the Ω_±(x^{1/2}) oscillation of ψ(x) − x), i.e. through the
  zeros on the critical line: that ceiling is NOT integrality-internal, and there is no integrality-only proof that the
  several-variable integrality-only method is capped (Pritsker 2005b p. 4 asks for one: "It would be very interesting to
  find a direct potential theoretic argument explaining (1.14)"); the one-variable cap, by contrast, is approximation
  theory of integer polynomials (Gorshkov 1956; Pritsker 2005a Thm 3.1) and uses no zeros. (2) Even sup_w B(w) = 1
  (Pritsker Problem 1.4) would give the PNT only in Cesàro form, lim inf (2/x²)∫_1^x ψ ≥ 1; by monotonicity alone this
  yields lim inf ψ(x)/x ≥ 1/2 (sharp for monotone functions in general; the window form (3.6) gives 1 − 1/(4(α+1)) for
  a weight of parameter α; PROVED, elementary), and reaching the lower half of the PNT pointwise, lim inf ψ(x)/x ≥ 1,
  needs the upper half lim sup ψ(x)/x ≤ 1 as an input that is not in the method; so "one-sided lower bounds" survives even
  the open case, in a stronger form than first stated: the method would not deliver the pointwise lower half of the PNT
  by itself.
- **Consequence (scoped wording).** The one-variable level-0 method is capped at 0.86441 (theorem). The several-variable
  level-0 method reaches 0.99035 for the integrated ψ; each fixed weight is below 1 (theorem, via the zeros); its
  supremum is OPEN (Pritsker Problem 1.4). So "integrality-only mechanisms give fixed-proportion lower bounds" is a
  theorem in one variable and an open problem in several, not a general statement. What is general: a level-0 output
  is a one-sided lower bound (its only arithmetic input is "a nonzero integer has absolute value ≥ 1"), hence no
  asymptote, no error term, no zero information: the slack (1−c)x exceeds any zero term x^β/|ρ| by a factor ≍ x^{1−β},
  and any claimed error term below Littlewood's oscillation is false whatever the number of variables. Every elementary
  proof of the PNT adds multiplicativity, the Euler product's combinatorics (Chebyshev: one convolution identity plus
  Stirling, level 1, with constants → 1 only via Diamond–Erdős's PNT-assisted existence; Erdős–Selberg: Möbius inversion
  and a Tauberian step, level 2), not integrality alone; Beurling's theorem gives the PNT from the pole clause alone, at
  θ < 1, with no integrality at all; Apéry/Beukers/Hermite–Padé arguments **consume** an upper bound on lcm (the PNT or
  Chebyshev's bound) and produce none. §4.
- **The explicit certificate (COMPUTED, exact; §1.5).** P(x) = x⁴(1−x)⁴(2x−1): ∫_0^1 P² = 1/4157010 exactly;
  4157010 | lcm(1, …, 19) = 232792560 = 56·4157010; hence lcm(1, …, 19) ≥ 4157010 and ψ(19) ≥ 0.802121 × 19. The
  statement a kernel check would verify is written in §1.5 and out/gs_certificate.txt; no Lean was built. Sanna 2017
  (CITED-READ) shows the denominator step is lossless (the minimal positive integral over degree < N is exactly
  e^{−ψ(N)}); the whole cap sits in the real-analysis step (L0-c).
- **Calibration.** GS uses three things of P*: the support is all of ℙ with multiplicity exactly 1 (more precisely, the
  system's integers are ℕ as a subset of ℝ, with its additive structure), the multiplicities are non-negative (twice:
  nonvanishing via P² and monotonicity of ψ), and the pole clause in the form N(x) = ⌊x⌋ (consecutive integers are the
  reciprocals of Lebesgue moments). It ignores the FE, the Γ-factor, "no other pole" and Ramanujan. It **cannot be
  formulated** on BDR-deletion (exponent set not additively closed), PT2 (the ℤ-span of the system integers is dense),
  TW, N8/ζ_A (no monoid of integers), DH, EP5/EPQ2 (no Euler product, signed prime side); it **runs on G** through
  the ζ-factor and returns for G exactly what it returns for ζ, while G has off-line zeros: zero-blind by calibration. §5.
- **KT55** (one-variable GS ceiling test), §6: a level-0 one-variable mechanism must exhibit its size step and its
  constant; c > 0.86441 is false (theorem); c = 1 or any error term means an input above level 0, located by the
  protocol; calibration on G / BDR-deletion / PT2 is mandatory. Several-variable claims of the constant 1 are referred to
  Pritsker's Problem 1.4, not refuted; claimed error terms are refuted by Littlewood whatever the number of variables.

## 1. The method, stated exactly

**Setting.** ψ(x) = Σ_{p^m ≤ x} log p, and for N ∈ ℕ, lcm(1, …, N) = ∏_{p ≤ N} p^{⌊log N/log p⌋} = e^{ψ(N)} (PROVED,
elementary; Pritsker 2005b (1.3)–(1.4)).

**Lemma GS-1 (denominators; PROVED).** For P(x) = Σ_{k=0}^n a_k x^k ∈ ℤ[x], ∫_0^1 P(x) dx = Σ a_k/(k+1), and
lcm(1, …, n+1)·∫_0^1 P ∈ ℤ.

**Lemma GS-2 (nonvanishing; PROVED).** If P ≢ 0 then ∫_0^1 P² > 0; more generally if P ≥ 0 on [0,1] and P ≢ 0 then ∫P > 0.

**Theorem GS (one variable; PROVED, classical).** For 0 ≢ Q ∈ ℤ[x] of degree m,
ψ(2m+1) ≥ −log ∫_0^1 Q² ≥ −2 log ‖Q‖_{[0,1]}, and hence lim inf_{x→∞} ψ(x)/x ≥ −log t_ℤ([0,1]) =: c_1.
(Pritsker 2005b (1.5)–(1.8); Habsieger–Salvy 1997 (1)–(2), where C_k := −(1/k) log‖P_k‖ → C = c_1, the limit existing by
Šnirel'man / subadditivity, CITED-READ there.)

**Theorem GS-n (several variables; CITED-READ, Pritsker 2005b Thm 1.1 and §3).** Let w = ∏_{i≤k}|Q_{m_i}|^{α_i} with
Q_{m_i} ∈ ℤ[x] of degree m_i, α_i > 0, α := Σ α_i m_i, and let c_w = cap([0,1], w) be the weighted capacity. Then
∫_1^x ψ(t) dt ≥ (−2 log c_w/(4α+3))·x²/2 + O(x log² x). The proof integrates over [0,1]^n the positive integer polynomial
Δ̃_n^w = ∏_j ∏_i Q_{m_i}(x_j)^{2⌈α_i(n−1)⌉}·∏_{i<j}(x_i − x_j)², whose integral is a nonzero rational with denominator
dividing ∏_{l=n+N}^{2n−1+N} lcm(1, …, l) (3.4); the size step is the asymptotics of the weighted Fekete/Vandermonde
maximum, max_{[0,1]^n} Δ_n^w = exp(n² log c_w + O(n log² n)) (Lemma 2.5, the only potential-theoretic input). The window
form is (3.6): ∫_{(2α+1)x/(2α+2)}^{x} ψ ≥ (−log c_w/(4(α+1)²))·x² + O(x log² x).

**Pointwise from the window (PROVED, elementary; COMPUTED constants).** ψ is non-decreasing, so (3.6) gives
ψ(x) ≥ (−log c_w/(2(α+1)))·x·(1+o(1)). For the Nair–Chudnovsky weight (α = 0.39, c_w = 0.1045575588) this is 0.812x; the
Cesàro bound alone gives only ψ(x) ≥ (B/2)x = 0.495x; with the PNT's lim sup ψ/x ≤ 1 as (circular) input one would get
1 − √(1−B) = 0.902. So the several-variable method's pointwise content is weaker than the one-variable 0.861; its gain is
in the averaged statement.

**The four inputs, named.**
- (I1) **ℤ as a ring inside ℝ, with Lebesgue measure:** the moments ∫_0^1 x^k dx = 1/(k+1) run over consecutive integers,
  and products of monomials are monomials (exponents add). This is the additive structure of ℕ.
- (I2) **Every k ≤ N factors over ℙ with exponent ⌊log k/log p⌋:** lcm(1, …, N) = e^{ψ(N)}. This is "every prime at its exact
  position with multiplicity exactly 1" in the system ℕ.
- (I3) **Positivity:** P² ≥ 0 (nonvanishing), and Λ ≥ 0 so that ψ is monotone (Cesàro → pointwise).
- (I4) **Approximation theory on [0,1]:** cap([0,1]) = 1/4 < 1 (Fekete: t_ℤ(E) ≤ √cap(E), CITED-READ Pritsker 2005a (1.10)),
  so integer polynomials exponentially small on [0,1] exist; how small is the integer Chebyshev problem.
Nothing else enters: no continuation of ζ, no functional equation, no mean value, no zeros.

### 1.5 The explicit certificate (COMPUTED, exact; out/gs_certificate.py → out/gs_certificate.txt, .json)

Take P(x) = x⁴(1−x)⁴(2x−1), degree 9; coefficients, ascending: 0, 0, 0, 0, −1, 6, −14, 16, −9, 2.
- P² has degree 18 with coefficients (ascending) 0, 0, 0, 0, 0, 0, 0, 0, 1, −12, 64, −200, 406, −560, 532, −344, 145, −36, 4.
- I := ∫_0^1 P(x)² dx = Σ_k coeff_k/(k+1) = **1/4157010** exactly (a unit fraction).
- n = 2·9 + 1 = 19; lcm(1, …, 19) = 232792560 = 56 × 4157010, so 4157010 | lcm(1, …, 19) and lcm(1, …, 19)·I = 56 ∈ ℤ_{>0}.
- Hence **lcm(1, …, 19) ≥ 4157010**, i.e. **ψ(19) ≥ log 4157010 = 15.240307 = 0.802121 × 19**. The truth is
  ψ(19) = log 232792560 = 19.265658 = 1.013982 × 19: the certificate is tight to the factor 56 on lcm.

**The statement a kernel check would verify (written, not built; Lean-like).**
```
-- Lemma GS-1 (general):
--   ∀ (n : ℕ) (P : Polynomial ℤ), P.natDegree < n →
--     ((lcm of 1..n : ℕ) : ℚ) * (∑ k in Finset.range n, (P.coeff k : ℚ) / (k + 1)) ∈ Set.range (Int.cast : ℤ → ℚ)
-- Instance:
theorem gs_cert_19 :
    let P2 : List ℤ := [0, 0, 0, 0, 0, 0, 0, 0, 1, -12, 64, -200, 406, -560, 532, -344, 145, -36, 4]
    let I : ℚ := (List.range 19).foldl (fun s k => s + (P2.get! k : ℚ) / (k + 1)) 0
    I = 1 / 4157010 ∧ 4157010 ∣ Nat.lcm_list (List.range' 1 19) ∧ (4157010 : ℚ) ≤ Nat.lcm_list (List.range' 1 19) :=
  by decide   -- or norm_num; every clause is a finite computation
-- consequence: Real.log (Nat.lcm_list (List.range' 1 19)) ≥ 19 * 0.802121
```
Search context (COMPUTED, same script): over (x(1−x))^a(2x−1)^b(5x²−5x+1)^c with deg ≤ 30, the best certified constants
per degree are 0.819 (deg 13), 0.8457 (deg 14, (a,b,c) = (5,2,1)), 0.8488 (deg 28, (10,4,2)); every one is ≤ ψ(n)/n
and below c_1.

**What the certificate shows, with Sanna's identity.** Let S_N be the set of integer polynomials of degree < N with
minimal positive integral over [0,1] (Bazzanella's class). Then ∫_0^1 P = e^{−ψ(N)} for every P ∈ S_N (Sanna 2017,
abstract and p. 639, CITED-READ; it is (L0-a) plus the fact that ℤ/lcm contains 1/lcm), S_N is infinite
((d_N + 1)P − 1 ∈ S_N, Sanna p. 640), and the Aparicio-type structure of S_N is partially known ((x(1−x))^{⌊N/3⌋} divides
some P ∈ S_N, sharp; Bazzanella–Sanna 2026 improve the factor to (x³(1−x)²)^{⌊N/6⌋}, CITED-READ abstract). So the
denominator step (L0-b) is **lossless**: the GS inequality ψ(N) ≥ −log ∫P is an equality on S_N. Every loss, and the
whole cap c_1 < 1, sits in the real-analysis step (L0-c): the passage from ∫P to ‖P‖ with a nonvanishing device.
Knowing the elements of S_N is equivalent to knowing ψ(N) itself; the method's arithmetic is exact and its analysis is
what is blind.

## 2. History and what each source contributes

| Source | Contribution | Label |
|---|---|---|
| Gelfond's comments in Chebyshev, Collected Works I (Moscow 1944) pp. 285–288; the 1936 remark of Gelfond and Schnirelman | the idea: if t_ℤ([0,1]) = 1/e the PNT follows | CITED-ABS (via Pritsker 2005a p. 5, 2005b p. 2, 2013 p. 4; Diamond 1982 p. 580 "[Gel 2]"); not read |
| Gorshkov 1956 (Proc. 3rd All-Union Congress) | (1.7) "can never be achieved": t_ℤ([0,1]) > 1/e; the Gorshkov–Wirsing polynomials (iterates of x(1−x)/(1−3x(1−x))) give t_ℤ ≥ 1/s_0 = 0.420726 | CITED-ABS via Pritsker 2005b p. 2; CITED-READ Pritsker 2005a (1.18); 0.420726 not re-verified by the reviewer |
| Trigub 1971 | the several-variable idea "apparently first appeared" here | CITED-ABS via Pritsker 2005b p. 2 |
| Nair 1982a, Amer. Math. Monthly 89, 126–129 | lcm(1, …, n) ≥ 2^n (n ≥ 9 in his statement; true for all n ≥ 7, COMPUTED) via ∫_0^1 x^{m−1}(1−x)^{n−m} dx = 1/(m·C(n,m)); the identity lcm(C(n,1), 2C(n,2), …, nC(n,n)) = lcm(1, …, n); rediscovery of GS | CITED-READ via Hong 2009 Thm 1 and p. 1, Habsieger–Salvy 1997 p. 763, Sury 2019 p. 940, Diamond 1982 p. 580; original paywalled (Taylor & Francis / JSTOR), not read |
| Nair 1982b, J. London Math. Soc. 25, 385–391 | the several-variable form with w = (x(1−x))^{α_1}; ∫_1^x ψ ≥ 0.99035·x²/2 | CITED-ABS via Pritsker 2005b (1.10)–(1.11); original paywalled (Wiley), not read |
| Chudnovsky 1983, in Arithmetic and Geometry I (Progr. Math. 35) 61–105 | same bound independently; weights ∏|Q_{m_i}|^{α_i}; the singular-integral approach to the equilibrium measure; the conjecture t_ℤ([0,1]) = 1/s (p. 90) | CITED-ABS via Pritsker 2005b pp. 3, 5 and 2005a p. 5; Springer paywall, no abstract on record |
| E. Aparicio Bernardo: the earlier work Diamond 1982 cites as [Apa], and J. Approx. Theory 55 (1988) 270–278 (Pritsker 2005a's [2], reference checked) | one-variable nonnegative polynomials cannot reach 0.9; the factor structure (x(1−x))^{α_1 n}(2x−1)^{α_2 n}(5x²−5x+1)^{α_3 n}·R_n with α_1 ≥ 0.1456 etc. | CITED-READ via Diamond 1982 p. 581 [Apa] and Pritsker 2005a (1.20)–(1.21) |
| Montgomery 1994, Ten Lectures, ch. 10 "Small polynomials with integral coefficients" | exposition of GS; Thm 2 p. 182: t_ℤ([0,1]) ≥ 1/s with s the lim inf of leading coefficients of irreducibles with all roots in [0,1]; conjecture of equality; Thm 3 (Gorshkov) p. 187: lim|c_n|^{1/n} = 2.3768417062639 | CITED-ABS via Pritsker 2005a p. 5, 2005b p. 2, 2013 p. 11; book not accessed |
| Borwein–Erdélyi 1996 (Math. Comp. 65) | C ∈ (0.8586616, 0.8657719), i.e. t_ℤ ∈ (0.42070, 0.42376); α_1 ≥ 0.26; strictness of Gorshkov's bound | CITED-READ via Habsieger–Salvy 1997 p. 764 and Pritsker 2005a p. 6; AMS site blocked |
| Habsieger–Salvy 1997 (Math. Comp. 66, 763–770) | integer Chebyshev polynomials to degree 75; t_ℤ ≤ 0.42347945; "one cannot prove the prime number theorem in this way" | CITED-READ pp. 763–764 (wayback copy) |
| Flammang–Rhin–Smyth 1997 (JTNB 9); Flammang 2009, 2014; Meichsner | successive upper bounds, down to 0.422685 (Flammang 2014) | CITED-ABS via Niedbala Giraudin 2026 p. 1; FRS97 PDF fetched, not read in detail |
| Pritsker 2005a, J. Anal. Math. 96, 151–190 (arXiv math/0101166) | weighted-potential lower bounds; **Theorem 3.1: 0.4213 < t_ℤ([0,1]) < 0.4232**, the one-variable ceiling theorem; history §1 | CITED-READ pp. 1–8 and Thm 3.1 (p. 12); the proof of Thm 3.1 not read; its constants 0.4213 / 0.4232 not re-verified by the reviewer |
| Sanna 2017, J. Théor. Nombres Bordeaux 29, 637–646 | S_N (minimal positive integral, degree < N): ∫_0^1 P = e^{−ψ(N)} exactly, S_N infinite; (x(1−x))^{⌊N/3⌋} divides some P ∈ S_N, sharp; the consequence of Pritsker's Thm 3.1 stated verbatim: no bound better than ψ(x) ≥ 0.86441·x | CITED-READ pp. 637–641 |
| Bazzanella–Sanna 2026, arXiv 2604.15157 | (x³(1−x)²)^{⌊N/6⌋} divides infinitely many P ∈ S_N; prints the interval reversed and the cap as 0.85992 (a slip) | CITED-READ abstract, pp. 1–2 |
| Pritsker 2005b, Canad. J. Math. 57, 1080–1101 (arXiv 1307.5361) | Thm 1.1 (weighted-capacity bound), Cor. 1.2 (0.99035), Prop. 1.3 (B(w) < 1 via Littlewood), Problem 1.4 (sup B open), Thm 2.1 (equilibrium measure) | CITED-READ in full (20 pp.) |
| Pritsker 2013 survey (arXiv 1307.6200) | bracket 0.4213 < t_ℤ < 0.42291334 as of 2013 (the 0.4213 is Pritsker 2005a's, not re-verified by the reviewer); Montgomery Thm 3 attribution | CITED-READ pp. 4, 11 |
| Diamond 1982, Bull. AMS 7, 553–589 | the three ingredients (a)–(c) p. 580–581; Chebyshev's 0.92129 < a ≤ A < 1.10555 and a + A = 2 via Selberg (p. 569); "a finite amount of arithmetical information appears sufficient to give only upper and lower estimates for ψ(x)/x, but no asymptote" (p. 580); the Rosser / Erdős–Kalmár / Diamond–Erdős construction uses the PNT (§9) | CITED-READ (wayback copy), §§5, 9 |
| Niedbala Giraudin, arXiv 2610.00386 v3 (12 Oct 2026) | 0.4222286000 ≤ t_ℤ([0,1]) ≤ 0.4226846976 by explicit certificates; reports Qu–Yang's proof of Montgomery's conjecture t_ℤ([0,1]) = s^{−1} | CITED-READ pp. 1–3; preprint, certificates not run by me; the Qu–Yang report is CITED-ABS only (paper not seen) and is used in no verdict |
| Hong 2009 (arXiv 0907.3401) | Nair's identity and the n ≥ 9 statement; Hanson 1972: lcm ≤ 3^n | CITED-READ (3 pp.) |
| Sury 2019 (Amer. Math. Monthly 126, 940–942) | elementary lcm > 2^n for n > 6; attributes to Nair "a slick proof using a certain beta integral" | CITED-READ |
| Beurling 1937 (Acta Math. 68); Diamond 1970 (Illinois J. Math. 14, 29–34) | N(x) = Ax + O(x log^{−γ} x), γ > 3/2 ⇒ π_P(x) ~ x/log x; γ = 3/2 does not suffice | CITED-ABS (Wikipedia "Beurling zeta function"; Vindas 2012 abstract; search summaries); FROM MEMORY for the proof shape |
| Vindas 2012 (arXiv 1201.1405) | Chebyshev bounds 0 < lim inf ψ_P/x ≤ lim sup < ∞ from an L¹ condition plus N = ax + o(x/log x) | CITED-ABS |
| Littlewood's Ω theorems (Ingham 1932 pp. 83, 91–92) | ∫_1^x ψ − x²/2 = Ω_±(x^{3/2}); under RH it is O(x^{3/2}) | CITED-READ as quoted in Pritsker 2005b pp. 3–4 |
| Beukers 1979 (Bull. LMS 11, 268–272); Dougherty-Bliss–Koutschan–Zeilberger, "Tweaking the Beukers integrals" | the "integer-ating factor" E(n) = lcm(1, …, n)^ν with log E(n)/n → ν; irrationality needs log β > ν, i.e. an UPPER bound on ψ | Beukers FROM MEMORY; the Tweaking paper CITED-READ pp. 6–7 |
| Diamond–Erdős 1980 (Enseign. Math. 26, 313–321) | Chebyshev-type combinations with constants arbitrarily close to 1 exist, "by using the P.N.T. Thus we are not giving another proof of the P.N.T." | CITED-READ via Diamond 1982 §9 |
| Pritsker, "Distribution of algebraic numbers", J. Reine Angew. Math. 657 (2011) (arXiv 1307.5734) | **not about GS**: the brief's "Gelfond–Schnirelman method… J. Reine Angew. Math. 2011?" is a mis-attribution; the GS paper is Canad. J. Math. 2005 | CITED-ABS (title/abstract only) |

## 3. The ceiling: statement and status

**Theorem C1 (one variable; PROVED, literature).** The best constant obtainable from Theorem GS over all sequences of
integer polynomials is c_1 = −log t_ℤ([0,1]), by definition of t_ℤ. Known: 0.4213 < t_ℤ([0,1]) ≤ 0.422685 (the lower
bound is Pritsker 2005a's, not re-verified by the reviewer), so
0.8611 ≤ c_1 < 0.8644, and in particular c_1 < 1 (Gorshkov 1956; any of the lower bounds for t_ℤ since). The preprint
bracket gives 0.86113 ≤ c_1 ≤ 0.86221. The value is not known exactly. (Montgomery's characterisation t_ℤ = 1/s is discussed in §7 only; it enters no
statement here.)
- Where the lower bounds for t_ℤ come from (i.e. why c_1 < 1): the extremal polynomials must contain the Aparicio factors
  (x(1−x))^{α_1 n}(2x−1)^{α_2 n}(5x²−5x+1)^{α_3 n}… with α_1 ≥ 0.264151, α_2 ≥ 0.021963, α_3 ≥ 0.005285 (FRS 1997, via
  Pritsker 2005a p. 7), and the Gorshkov / weighted-potential arguments bound the norm from below. This is pure
  approximation theory on [0,1]: the obstruction is the archimedean size of [0,1] and the integrality of the
  coefficients, nothing about primes.
- COMPUTED (out/gs_numerics.txt §2): with the three Aparicio factors at optimal proportions the family's asymptotic
  constant is 0.84106 (grid search), below c_1; explicit small-degree polynomials give −log(∫P²)/(2 deg P + 1) between
  0.68 and 0.80, always ≤ ψ(n)/n, with every denominator dividing the lcm, as the theorem requires.

**Theorem C2 (several variables, fixed weight; PROVED, Pritsker 2005b Prop. 1.3).** For every weight of the form (1.12),
B(w) = −2 log c_w/(4α+3) < 1. Proof shape (CITED-READ): Thm 1.1's bound has error O(x log² x); if B(w) = 1 it would read
∫_1^x ψ ≥ x²/2 − O(x log² x), contradicting Littlewood's Ω_−(x^{3/2}). Pritsker: "The reason for such a conclusion
transpires from the error term in (1.13), which is 'too good'", and "It would be very interesting to find a direct
potential theoretic argument explaining (1.14)."
- So the several-variable ceiling for a fixed weight is a consequence of the **existence of zeros** of ζ on the
  critical line (Littlewood's theorem uses them). The integrality mechanism is capped by the very objects it cannot see.
- The best computed value is B = 0.99035 (Nair 1982b, Chudnovsky 1983; Pritsker Cor. 1.2 with c_w = 0.1045575588,
  α_1 = α_2 = 0.195). Pritsker p. 4: adding the one-dimensional integer Chebyshev factors beyond x and 1−x gave no
  numerical improvement.

**Open (Problem 1.4).** B := sup_w B(w) over weights (1.12): if B = 1, a sequence of weights would give the PNT (Cesàro,
then pointwise by monotonicity) with no error term; if B < 1, whether it is attained. Pritsker also notes (p. 4) that the
weighted Vandermonde determinants are "a very special case of a multivariate polynomial with small norm, which is unlikely
best possible", pointing to multivariate transfinite diameters (Zaharjuta; Bloom–Calvi). So "the several-variable GS
method cannot give the PNT" is **NOT** a theorem; what is proved is that no fixed weight does, and that no version of the
method gives an error term below Littlewood's oscillation.

**Summary of the ceiling's status.** One variable: c_1 ∈ [0.8611, 0.8644] (PROVED: Pritsker 2005a Thm 3.1 for the
upper end, read; Sanna 2017 states the consequence verbatim: no bound better than ψ(x) ≥ 0.86441·x), optimal by
definition, value unknown. Several variables: 0.99035 for ∫ψ with each fixed weight < 1 (PROVED, via zeros), supremum OPEN. In no form
does the method produce an upper bound, an asymptote, or an error term.

## 4. Consequence: what integrality gives, and what each PNT- or RH-strength argument adds

**Proposition I-1 (one-sidedness; PROVED, trivial).** The only arithmetic fact used by a GS-type mechanism is "a nonzero
rational with denominator dividing D has absolute value ≥ 1/D", i.e. D ≥ 1/|Q|. Every such step bounds a denominator
from **below**. No upper bound on lcm(1, …, N), hence no upper bound on ψ, can come from it; and a lower bound ψ ≥ cx
with c < 1 carries no information about ψ − x at any scale x^β, β < 1, because the slack (1−c)x dominates
(COMPUTED, out/gs_numerics.txt §4: at x = 10^8 the slack is 1.4·10^8 against 4.5·10^3 for the first zero pair).

**Proposition I-2 (the zeros cap the method; CITED-READ, Pritsker Prop. 1.3 and Littlewood).** Any mechanism whose output is
∫_1^x ψ ≥ c·x²/2 + O(x log² x), or ψ(x) ≥ cx − o(x^{1/2}), has c < 1: the first by Ω_−(x^{3/2}) for ∫ψ − x²/2
(CITED-READ via Pritsker pp. 3–4), the second by ψ(x) − x = Ω_−(x^{1/2}) (FROM MEMORY: Littlewood 1914, Ingham ch. V).
The output shape of GS is a lower bound with an error term smaller than the true oscillation; the constant must then fall
short of 1 by a margin that absorbs the oscillation.

**Proposition I-3 (the PNT at θ < 1 needs no integrality; CITED-ABS, Beurling 1937).** If N_P(x) = Ax + O(x log^{−γ} x)
with γ > 3/2 then ψ_P(x) ~ x; γ = 3/2 does not suffice (Diamond 1970). Any system with θ < 1, in particular every
D-arith(0) system of position_twist.md Q-C (N = Ax + O(x^ε)), satisfies the PNT. The proof uses the continuation of ζ_P
past Re s = 1 that the error term provides, and Λ_P ≥ 0 (the 3-4-1 trick); the multiplicities need not be integers. So the
gap between c_1 = 0.86 and 1 is closed by the pole clause with an error term, not by integrality, and integrality on its own
never closes it.

**Table: PNT- and RH-strength arguments that touch integrality, and where their extra input sits in P\*.**
P\* = (A) positive-integer comb on {k log p} over the actual primes; (B) Γ-type FE; (C) simple pole at 1, no other;
(D) Ramanujan.

| Argument | The integrality step | Output | Extra input beyond integrality | Where it sits in P\* |
|---|---|---|---|---|
| GS, one variable | ∫_0^1 P ∈ ℤ/lcm(1..n+1) | ψ ≥ c_1 x, c_1 ≤ 0.8644 | none (approximation theory on [0,1] only) | (A) with support = ℙ and the ring ℤ; positivity; (C) in the form N(x) = ⌊x⌋. Ignores (B), (D), "no other pole" |
| GS, several variables | ∫_{[0,1]^n} Δ̃ ∈ ℤ/∏ lcm | ∫ψ ≥ 0.99035·x²/2; pointwise 0.812x | none; ceiling < 1 proved via Littlewood | same |
| Chebyshev 1852 | log⌊x⌋! = Σ_n ψ(x/n) (integers counted exactly: ⌊x/n⌋) + Stirling | 0.92129 ≤ lim inf ψ/x ≤ lim sup ≤ 1.10555, two-sided | the convolution identity Λ * 1 = log, which is −ζ'/ζ·ζ = −ζ' at the level of Dirichlet series, i.e. the Euler product paired with the pole of residue 1 **and** the O(1) error of N(x) = ⌊x⌋; Stirling (archimedean). Finitely many terms give no asymptote (Diamond 1982 p. 580); constants → 1 only via the PNT (Diamond–Erdős 1980) | (A)+(C) with O(1) error; positivity. Ignores (B), (D) |
| Erdős–Selberg 1949 | Möbius inversion and the hyperbola method over ℤ (⌊x/n⌋) | PNT, no error term | Selberg's symmetry formula needs Σ_{n≤x} 1/n = log x + γ + O(1/x) and Σ_{d≤x} μ(d)/d ≪ 1, i.e. the Laurent expansion of ζ at s = 1 to the constant term, plus a Tauberian "unaveraging" (Diamond 1982 §§5–6) which is where ζ(1+it) ≠ 0 hides | (A) positivity + (C) with its second Laurent coefficient. Ignores (B), (D) |
| Beurling 1937 | none | ψ_P ~ x | continuation to a neighbourhood of Re s = 1 from the error term of N_P; Λ_P ≥ 0 | (C) with error term + positivity only; **no integrality** |
| de la Vallée Poussin / Hadamard 1896 | none | ψ = x + O(x e^{−c√log x}) | continuation + polynomial growth + 3-4-1; for Beurling systems with N = Ax + O(x^θ), θ < 1, the same shape of error term is available (FROM MEMORY: Hilberdink–Lapidus 2006 / Diamond–Zhang; not re-read) | (C)+(A)-positivity; no FE needed |
| RH-strength x^{1/2+ε} | none known | — | a zero-free region to Re s = 1/2; for the P\* objects ζ_K this is GRH, open (Siegel zeros) | all of P\* and more; KT26/KT53 |
| Apéry 1978 / Beukers 1979 (ζ(2), ζ(3)) | d_n^k(a_n ζ(k) − b_n) ∈ ℤ, d_n = lcm(1..n) | irrationality | **consumes** d_n ≤ e^{(1+ε)n} (PNT), or Chebyshev's 1.10555 / Hanson's 3^n (COMPUTED, out §5: 4^n is not enough); run backwards it needs a lower bound for |a_n ζ(2) − b_n|, an irrationality measure of π², analytic and circular | not a prime-counting mechanism; (C)-side upper bound as input |
| Hermite–Padé for log, exp (Chudnovsky 1983's main subject; "Tweaking" §: log 2 with E(n) = lcm(1..n), ν = 1) | denominators lcm(1..n)^ν | irrationality measures | needs log β > ν with ν = lim log E(n)/n = 1 by the PNT: an upper bound on ψ, consumed | same |

**Level map (Definition 0.0).** GS one and several variables: level 0. Chebyshev 1852: level 1 (Λ * 1 = log plus
Stirling; each finite combination has constants away from 1, Diamond 1982 p. 580's assessment, and combinations with
constants → 1 exist by Diamond–Erdős 1980, whose existence proof uses the PNT). Erdős–Selberg: level 2 (Möbius, Selberg's
formula, Tauberian). Beurling, de la Vallée Poussin, RH-strength: level 3. Apéry/Beukers/Hermite–Padé: consumers of a
level-1 or level-3 upper bound.

**Plain reading.** Among all the classical uses of "the integers", the only one that produces prime information from
integrality alone (level 0) is GS, and it produces a one-sided bound with a constant strictly below 1 in one variable. The arguments that reach the
PNT add the pole clause in its strongest (O(1)-error) form and a Tauberian or ζ(1+it) ≠ 0 step; the arguments that look
most "integral" (Apéry, Hermite–Padé) consume the PNT rather than produce it. Nothing in this list touches an error term
below x, let alone x^{1/2+ε}; and RH itself, written as log lcm(1, …, n) = n + O(√n log² n), is a statement about an
integer at a scale that every integrality mechanism's slack swamps by a factor n^{1/2}.

## 5. Calibration

### 5.1 Which P\* clauses GS uses, and which it ignores (PROVED by reading the proof)

| Clause | Used? | How |
|---|---|---|
| (A) support = ℙ, every prime present | **yes, essentially** | (I2): lcm(1..N) = e^{ψ(N)} needs every k ≤ N to factor over the system's primes; and (I1) needs the exponent set {k} to be additively closed (P², binomial expansions). See 5.2 for what breaks when support is deleted or moved |
| (A) multiplicities integer | yes | the system's integers must be a discrete ℤ-module (step (c), "the smallest positive integer is 1"); real weights give no integers at all |
| (A) multiplicities ≥ 0 | yes, twice | nonvanishing (P² ≥ 0 integrates to > 0) and monotonicity of ψ (window/Cesàro → pointwise) |
| (A) multiplicity exactly 1 | **more than P\* asks** | the ring used is ℤ itself; m_p ≥ 1 suffices only in the sense that a system containing ℕ (e.g. G) inherits the bound through its ζ-factor |
| (C) simple pole at 1 | yes, in a stronger form | N(x) = ⌊x⌋ = x + O(1): θ = 0 with O(1) error and the consecutive-integer moment structure. "No other pole" is never used |
| (B) Γ-FE | no | ζ's continuation is never used; the method does not know ζ(s) exists for Re s ≤ 1 |
| (D) Ramanujan | no | automatic for ℕ (coefficients 1), never invoked |
| degree | d = 1 | the moment sequence 1/(k+1) is that of ℤ ⊂ ℝ; for ζ_K (degree d > 1) the system integers are ℕ with multiplicities a_K(n), zero at the inert primes, so the closure (b′) of §5.2 fails as it does for BDR-deletion, and GS only ever sees the rational primes (KT53: the step that uses d = 1 is (I1)) |

### 5.2 Where the two support-dependent steps break (PROVED, elementary)

Write the GS argument for a general Beurling system P with generalized integers 𝒩_P ⊂ ℝ_{≥1} (a multiplicative monoid)
and "polynomials" Σ c_q x^{q−1}, c_q ∈ ℤ, q ∈ 𝒩_P, so that ∫_0^1 x^{q−1} dx = 1/q. Two things must hold:
- (b′) **closure of the exponent set:** the products and squares used to force nonvanishing must again be sums of
  monomials x^{q−1} with q ∈ 𝒩_P, i.e. q + q′ − 1 ∈ 𝒩_P; equivalently the exponent set {q − 1} is additively closed.
  This is the additive structure of ℕ. It fails for every proper sub-monoid of ℕ and for every non-integer system.
- (c′) **discreteness:** with L = ∏_{q ≤ Q} (max prime-power parts) = e^{ψ_P(Q)}, the numbers L/q are system integers and
  L·∫P = Σ c_q (L/q) must be bounded away from 0 when nonzero. This needs the ℤ-span of {L/q : q ≤ Q} to be discrete,
  i.e. the L/q pairwise commensurable (rational ratios). For 𝒩_P ⊂ ℕ the span is ℤ and the bound is 1; for PT2 the
  ratios T(p)/T(p′) are irrational in general and the span is dense.
BDR-deletion keeps (c′) and loses (b′); PT2 loses (c′) (and (b′)); real-weight systems have no 𝒩_P. The conclusion
ψ_P(x) ≥ c_1 x is **true** for BDR-deletion (ψ_{P′}(x) = ψ(x) − Σ_{p∈S, p^k≤x} log p = x(1+o(1)) because the deletion is
sparse, π_S ~ Li(x^α); PROVED, elementary, from D1 §D.4's definition) and for PT2, TW, N8 (all have ψ_P ~ x), but
**not derivable** by GS there. That the dependence on full support is essential and not cosmetic: a Bernoulli deletion
of each prime independently with probability δ (not a zoo object, and outside P\*: HEURISTIC, its ζ should have a branch
point rather than a pole at 1) has ψ_del(x) ~ (1−δ)x a.s. (PROVED, strong law), which is **below** c_1 x as soon as
δ > 1 − c_1 ≈ 0.139. So no support-blind variant of GS can exist: any mechanism that outputs ψ ≥ c_1 x from "integer
multiplicities ≤ 1 on a subset of ℙ" is refuted by it.

### 5.3 The zoo

| Object | Prime side (Q1 dictionary) | GS applicable? | Where it breaks / what it gives | ψ_F ≥ c_1 x true? | Zero information |
|---|---|---|---|---|---|
| **ζ** | ℕ, Λ ≥ 0 | yes | ψ ≥ c_1 x, c_1 ∈ [0.8611, 0.8644]; several variables ∫ψ ≥ 0.99035 x²/2 | yes (PNT) | none: slack (1−c)x |
| **ζ_K** (P\* objects, KT53) | as a Beurling system: ℕ with multiplicities a_K(n) = #{𝔞 : N𝔞 = n}, which vanish at the inert primes | only through ℚ | (c′) holds (a sub-multiset of ℕ) but (b′) fails exactly as for BDR-deletion (missing integers: the inert primes and their multiples); GS over ℤ gives ψ_ℚ(n+1) ≥ …, i.e. the rational primes only. (I1) is the d = 1 step of KT53 | yes (Landau PNT, analytic) | none; Siegel zeros untouched |
| **G = ζ·Z_fake(3^{−s})** | ℕ plus N_k ≥ 2 extra integer weights at 3^k (Lemma G0); pole rows on Re 1 and Re 0 | **yes, via the ζ-factor** | 𝒩_G ⊃ ℕ; steps (b′),(c′) run on the ℕ part; L_G ≥ lcm(1..N); output ψ_G(N) ≥ ψ(N) ≥ c_1 N, **identical to the output for ζ** | yes | **zero-blind and pole-blind**: G has FF's periodic off-line zero rows and pole rows; GS returns the same inequality as for ζ |
| **BDR-deletion** (D1 §D.4: P′ = ℙ ∖ supp P_S, π_S ~ Li(x^α), α ∈ (0.7192, 0.8)) | 0/1 multiplicities, support ⊊ ℙ | **no** | (c′) holds (sub-monoid of ℕ), (b′) fails from the first deleted prime on: 1/(k+1) with a deleted prime in k+1 is not the reciprocal of a P′-integer, and squares of Müntz polynomials leave the exponent set | yes (sparse deletion) but underivable | none; its real zero at α beyond (1+θ)/2 is invisible |
| **PT2** (exact transport, primes ≥ 103 moved to irrational positions, multiplicity 1) | support ⊄ ℕ | **no** | (c′) fails: ℤ-span of the L/q dense; no lcm in any discrete sense | yes (displacements ≍ p^{0.85}) but underivable; θ ≈ 1/2 anyway | none; the planted zero at 0.85 is invisible |
| **TW** | Λ(n)(1 − 2Re n^{ρ0−1}), real, negative at p = 23, 53 | **no** | no monoid of integers; "lcm" undefined; positivity fails at two primes | ψ_TW = x − 2Re x^{ρ0}/ρ0 + …, so yes | none |
| **N8 / ζ_A** | continuous / super-exponentially dense atoms, real weights | **no** | no integers at all | yes | none |
| **DH** | log n, 5 ∤ n, real weights of both signs, non-integral | **no** | no Euler product; the prime side is a signed measure, so "ψ_DH ≥ cx" is not even the right output type | not meaningful | none |
| **EP5 / EPQ2** | log ℕ (resp. a semigroup in log ℚ), real weights of both signs | **no** | same as DH | not meaningful | none |

**Reading.** GS is the one mechanism in the zoo that genuinely uses θ = 0 with every prime present at its exact position
with integer multiplicity ≥ 1, and the price of that is total blindness to everything below the scale x: it runs on G
(off-line zeros, pole rows) and returns the same inequality as for ζ. It does not run on any object that lacks a copy of
ℕ, including the two integer-multiplicity calibrators (BDR-deletion, PT2) and the P\* objects of degree > 1 beyond their
rational part. The "uncalibrated core" clause "integer multiplicities with pointwise (F) at θ ≤ 0.437, in particular θ = 0"
therefore has, at θ = 0, exactly one classical occupant, and that occupant proves ψ ≥ 0.86x and nothing else.

## 6. KT55: the one-variable GS ceiling test (number assigned by the lead; scoped per the lead's correction)

**Scope.** Any proposed mechanism whose arithmetic input is level 0 (Definition 0.0) in ONE variable: a nonzero element
of ℤ/lcm(1, …, N) built from the integral, or the sup norm, of an integer polynomial on an interval (GS, Nair's beta
integrals, integer Chebyshev polynomials, one-variable Padé / Hermite–Padé / Apéry-type integrals with lcm denominators),
and which claims an estimate for ψ, π, lcm, or the zeros of ζ (or of any P\* object). **Several-variable** level-0
mechanisms are NOT in KT55's scope: a claim that such a mechanism reaches the constant 1 is a claimed solution of
Pritsker's Problem 1.4 (OPEN) and is referred there, with the requirement that the weight family, its weighted capacity
and its nonvanishing device be exhibited; it is not refuted here. The one clause that applies to any number of variables
is the error-term clause of step 3, which is a theorem (Littlewood, as used in Pritsker's Prop. 1.3).

**Protocol.**
1. **Locate the integrality step.** It must be of the form "Q_n is a nonzero element of (1/D_n)ℤ with D_n | ∏ lcm(1, …, N_j)^{k_j}".
   Record the direction: it yields D_n ≥ 1/|Q_n|, a **lower** bound on a product of lcm's. If the mechanism's conclusion
   is an upper bound, an asymptote, or a zero statement, the integrality step is not where that conclusion comes from: go
   to step 3.
2. **Locate the size step** |Q_n| ≤ ρ_n and compute the constant c = −lim (log ρ_n)/N_n per unit of lcm index.
   - One-variable integrals of integer polynomials over [0,1] (or any interval of length < 4 after an affine change):
     c ≤ c_1 < 0.86441 (PROVED: Pritsker 2005a Thm 3.1; Sanna 2017's statement). A claimed c > 0.86441 is a claimed new
     lower bound for 1/t_ℤ([0,1]) and is false; a claimed c ∈ (0.86221, 0.86441] contradicts the 2026 certificate if that
     preprint stands, and must be checked against it.
   - A mechanism in several variables is outside KT55 (Scope): record the constant, note that for Vandermonde-type
     weights (1.12) each fixed weight has B(w) < 1 (Pritsker Prop. 1.3) with the computed best 0.99035, and refer a claim
     of the constant 1 to Problem 1.4.
3. **Error-term test (theorem-backed in any number of variables).** If the output is ψ(x) ≥ cx + o(x) with c = 1, or
   two-sided, or carries any error term E(x) = o(x):
   - E(x) = o(x^{1/2}) pointwise, or o(x^{3/2}) for ∫ψ, **contradicts Littlewood**: the claim is false, no error-hunt needed;
   - otherwise find the input above level 0, which must be one of: (a) level 1 or 2: a convolution identity, Stirling on an
     arithmetic sum, Möbius inversion, a Tauberian step (Chebyshev / Erdős–Selberg shape); (b) level 3: continuation of ζ
     past Re s = 1, ζ(1+it) ≠ 0, the FE, an explicit-formula / Mellin step (then the zeros are an input, and the argument
     is in the W/R tracks' scope, not here); (c) an **upper** bound on lcm(1, …, n) assumed from outside (Chebyshev,
     Hanson, PNT): level 0 cannot supply it; (d) an irrationality measure (Apéry run backwards: circular).
4. **Calibration run (mandatory).** Run the mechanism verbatim on:
   - **G**: the output must be literally the same as for ζ (it runs through the ζ-factor). If the mechanism claims
     anything about ζ's zeros, it claims it about G, which has certified off-line zero rows: dead.
   - **BDR-deletion** and **PT2**: the integrality step must fail at (b′) resp. (c′). If it does not fail, the mechanism is
     support-blind and is refuted by Bernoulli deletion with δ > 0.139 (ψ_del ~ (1−δ)x < c_1 x).
   - **TW, N8/ζ_A, DH, EP5**: the mechanism must be undefined (no integers). If it is "defined", the integrality step is
     cosmetic and the real input is elsewhere: back to step 3.
5. **Scale test.** A zero at β enters ψ at scale x^β. State the scale at which the mechanism's output is informative; for
   every integrality mechanism it is x (constant < 1). A claimed zero statement needs two-sided control at scale x^β.

**Kills no theorem.** GS, Nair, Chudnovsky, Pritsker, Sanna are theorems about ψ, ∫ψ and the minimal-integral
polynomials; KT55 denies only that a one-variable level-0 step can carry a constant above 0.86441 or any zero
information. **It refutes only**, and it does not refute several-variable constant claims, which go to Problem 1.4.

## 7. What this does NOT establish

- There is no theorem "every integrality-only mechanism has a ceiling below 1". The ceiling is proved for the one-variable
  GS family (by definition of t_ℤ plus Gorshkov's lower bound) and for each fixed Vandermonde-type weight (Pritsker, via
  Littlewood). Problem 1.4 (a sequence of weights reaching the PNT in Cesàro form) is OPEN; even its positive solution
  would give the PNT with no error term, and Proposition I-2 forbids any error term below Littlewood's oscillation.
- c_1 is bracketed, not known; the tightest bracket is a 2026 preprint whose certificates I did not run. Montgomery's
  conjecture t_ℤ([0,1]) = 1/s (s from leading coefficients of irreducibles with all roots in [0,1]) is reported proved
  (Qu–Yang) by that preprint: CITED-ABS, paper not seen, not checked, and used in no gate-facing statement of this memo.
- Sources not read in the original: Gelfond's 1936/1944 comment, Nair 1982a and 1982b, Chudnovsky 1983, Montgomery
  ch. 10, Gorshkov 1956, Beurling 1937, Diamond 1970, Beukers 1979, Diamond–Erdős 1980, Borwein–Erdélyi 1996. Each is
  used only for a statement that at least one read source attributes to it (SOURCES.md says which).
- The calibration verdicts are by reading the proof (PROVED, elementary), not by running code on the zoo: there is nothing
  to run, since the mechanism is undefined on every object but ζ, ζ_K (rational part) and G.
- Nothing here is a mechanism toward RH, and nothing here says the uncalibrated core is empty: it says its θ = 0
  integrality clause has one classical occupant, which is blind below scale x.
- The level scheme of §0.0 is my bookkeeping. The placement of Chebyshev at level 1 and Erdős–Selberg at level 2 is by
  reading which identities they use (Diamond 1982 §§5–6, 9); "each finite Chebyshev combination has constants away from
  1" is Diamond's assessment ("appears sufficient to give only upper and lower estimates"), not a theorem I can cite.
- The certificate of §1.5 is a finite computation checked in exact arithmetic; the Lean-like statement was written and
  not built, per the rules. The 2026 Bazzanella–Sanna preprint is cited for its abstract and p. 2 only; its reversed
  interval is noted, not corrected by me beyond pointing at Sanna 2017.

## 8. Reproduce

`python3 out/gs_numerics.py out/gs_numerics.txt` (plain CPython; exact integer and rational arithmetic for §§1–2;
floats for sup norms and constants). `python3 out/gs_certificate.py out/gs_certificate.txt` (exact; writes
out/gs_certificate.json with the coefficients, the rational integral, the lcm, the bound and the constant). Sections: Nair's divisibilities and lcm ≥ 2^n (fails exactly at n ∈ {1,2,3,4,6});
GS with explicit polynomials; the published constants (c_1 brackets, B(w) = 0.99036 recomputed, pointwise 0.812 from the
window form); scale separation; Beukers-type products (PNT or Chebyshev/Hanson suffice, 4^n does not).

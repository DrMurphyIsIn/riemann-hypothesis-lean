# REVIEW_S3: bb's review of dive-2 direction S3 (cut-and-project, model sets, number fields)

2026-10-31. **AI review by bb, NOT an operator read-back.** One reviewer, one session. No Lean or lake was run, nothing was built,
and no S3 script was run (I read them and their outputs). bb's own checks are in §9. No team file other than this one was written.
I made read-only greps of the pinned Mathlib source (lean-env) for two lemma names; no build.

**Object.** dq1/S3/memo.md, md5 **7871a69c3b7d0e9fcb0669c1f0aa8bf5** (1089 lines, read to EOF). Items: the lead's review
request 11, items 1–7.

**Sources read at source this session (alphaXiv).**
- Kaneko 1902.04203 pp. 1–2 and 6: Thm 1.1 cases I–III; "Conrad [2] has shown that GRH is equivalent to (1.2)"; (1.3)–(1.4)
  "better than what one can reach under GRH".
- Kimura–Koyama–Kurokawa 1210.1216 pp. 1–4: Conj. 1 ⇔ GRH ⇔ ψ(x, χ) = O(√x(log x)²); Conj. 2 (DRH) ⇔ ψ(x, χ) = o(√x log x) by
  Conrad Thm 6.2; Thm 1 (function fields, via Deligne); the χ = 1 pointer to Akatsuka.
- Kaneko–Koyama–Kurokawa 2206.02612 pp. 5–12: Conj. 3.1; the table on p. 6; Thm 3.2 (Akatsuka); Thm 5.2 and its Weil proof
  (pp. 8–9); p. 11 "By [Con05, Theorem 5.3], Conjecture 6.1 is stronger than GRH"; (6.1)–(6.3).
- Humeniuk–Ramsey–Strungaru 2406.13687: Thm 5.13, Prop. 5.4 (sieve), Thm 5.7, Ex. 4.5–4.7, Rem. 5.8 and 5.12.
- Bondarenko–Heap 2608.07399 pp. 1–2: Heath-Brown and Conrey–Iwaniec; Thm 1 (μ < 0.4733 on RH + an exceptional sequence);
  Cor. 2; Inoue's μ < 0.50895.
- Lagarias–Rodgers 1905.12123: Conj. 2.2, p. 2 (δ < ½ ⇒ no Landau–Siegel zeros), Thm 3.1, Lemma 4.6.

**Outputs inspected.** All md5s match the memo's file lists:
- s3_arb_count_total.out ea8c8337, s3_edge_bottom/right/top.out 6f5ed4dc/9a1bc1e7/0e1ee50a, s3_arb_line.out 4ade008a;
- s3_arb_row.out fb5e51b4, s3_arb_rayclass.out f1995b28, s3_arb_far.out 4f10d5f8;
- s3_algebraic_bracket(.out, _salem.out).

Scripts read: s3_arb_count.py 9a455145, s3_arb_certs.py 07460bd5 (tail section), s3_arb_fakes2.py 7519d9f0. I also read
Telperion's `_segment_arg_change`: research-main 49f930b, arb_winding.py fa57acf6.

---

## 0. Verdict

| # | Item | Verdict |
|---|---|---|
| 1 | Rank lemma; HRS Thm 5.13; Meyer order ↔ AH (LR; BH) | **PASS.** The rank lemma is right, and every citation was read at source. Nits N1 (HRS's scope) and N2 ("Meyer = AH" over-identifies) |
| 2 | Hecke-family splitting; the regulator window \|t\| < π/R | **PASS.** I re-derived C1(i) and C1(ii) by hand. F(2) agrees to 8 digits after the tail (§9). The window is a sketch, labelled as such |
| 3 | κ-ladder: ζ(s)/ζ(ks + κ − k); (Θ + k − κ)/k ≤ e(κ) ≤ (k + 1 − κ)/k; regularity at κ = k + θ ⇒ zero-free strip | **PASS with R1.** The identities and the upper bound are right. The lower bound and the "⇒ zero-free" steps skip the **cancellation case**. (iv) is repaired by a height-shrinking chain. The single-σ forms of R2.1 and C2(iii) are not proved as written |
| 4 | R2* needs exactly GRH(χ) via Conrad, not DRH; CITED-SECOND anchors; the graded lemma; O-mono | **PASS.** All anchors are confirmed at source. The graded lemma is right and classical (Kronecker plus the abscissa of convergence). O-mono is right. One twisted-ladder caveat (R2) |
| 5 | M(σ): the ⇐ direction of RH ⇔ M(σ) < ∞ ∀σ > ¼ | **TRUE, but the proof needs R1's repair.** The halving chain closes it for "all σ > ¼". (⇒) is fine |
| 6 | Zoo Z1 and Z2 | **Z1 PASS.** Tails (a)–(c) and the rotated-contour formula are re-derived, and the implementation is read. Scope nit N3. **Z2 PASS.** Both zeros and W are reproduced by bb's own mpmath code. Pure Arb, no hand tails |
| 7 | Lean L1–L9 | **All nine TRUE as written.** L1 and L6 (emitted) are non-vacuous genuine brackets, and the lemma names exist in the pinned Mathlib. N4: the Pisot and Salem conclusions are not carried by any statement (irreducibility is missing) |

**No RH-facing claim. Nothing left the team.**

---

## 1. Rank lemma and Meyer = AH (PASS; N1, N2)

- **C3(i).**
  - A lattice L in ℝ × ℝ^{d−1} × F (F finite) has a dual of free rank d, so the Fourier module π(L⁰) ⊂ ℝ has rank ≤ d ✓.
  - {log n} spans ⊕_p ℤ·log p, which has infinite rank by L4 ✓.
  - Units drop out of ζ_K's support, since log|N ε| = 0 ✓.
- **C3(ii).** The hull is the Bohr torus, and its translations are the prime twists. That is face (a) in model-set language ✓.
- **C2(ii)** (y-rough crystal). bb re-derived it from the CRT split q | P squarefree: φ(P/q)·c_q(a) = μ(q)φ(P)/φ(q). Then
  I_y = (φ(P)/P)μ²(q)/φ(q)², and the total mass is (φ(P)/P)∏ p/(p − 1) = 1 ✓.
- **HRS** (read at source). Thm 5.13 gives γ_count = δ₀, so the diffraction is Lebesgue, for van Hove sequences of intervals with
  |a_n| < d(b_n − a_n) ✓. The proof is by sieve (Prop. 5.4, Bateman–Stemmler) ✓. Ex. 4.5–4.7 ✓. Rem. 5.8 and 5.12 ✓.
  - **N1.** "Lebesgue" is scoped to *interval* van Hove sequences. Rem. 5.15 builds other autocorrelations from non-interval
    ones. Add "for interval averaging".
- **Lagarias–Rodgers / Bondarenko–Heap** (read at source). LR Thm 3.1 and p. 2, and BH p. 2, Thm 1, Cor. 2 and Inoue's 0.50895, are
  all as quoted ✓.
  - **N2.** "A Meyer zero set, after unfolding, is AH-type (½ℤ for rank 1)" over-identifies. Rank-1 Meyer order gives gaps in
    cℤ + (F − F) with F finite. ½ℤ is the particular lattice that LR show compatible with all band-limited correlations (their
    Lemma 4.6 needs a ≤ ½). Say "rank-1 Meyer order is AH-type (gaps in a lattice plus finitely many offsets; LR's ½ℤ is the
    compatible case)". The substantive point stands: correlation data cannot exclude it, and it is the Siegel direction.

## 2. Hecke splitting and the regulator window (PASS)

**C1(i), re-derived.**
- The positive generators of 𝔞 are one per k (N(τ) = −1 handles the sign).
- With v = ½ log|α/α′| − ½ log N, multiplying by ε shifts v by R.
- Poisson in k gives (1/R)Σ_m φ̂_s(m/R)e^{2πimθ/R}, with φ̂_s(m/R) = g̃(s + 2πim/R) (via y = e^{−v}).
- Also e^{2πimθ/R} = λ_m(𝔞)N^{−πim/R}, and λ_m is well defined since (ε²)^{πim/R} = 1 ✓.
- h = 1 is needed so that every ideal is principal. It holds for ℚ(√5) ✓.

**C1(ii), re-derived.**
- Poisson on {(α, α′)}: covolume √5, dual = embedding of 𝔡⁻¹ = (1/√5)ℤ[τ]. This gives θ(u) = u^{−1/2}θ(1/u) ✓.
- The Mellin split yields ½∫₁^∞(u^{s/2} + u^{(1−s)/2})(θ − 1)du/u + 1/(s − 1) − 1/s ✓, so Λ_F(s) = Λ_F(1 − s) ✓.

**Numerics.** bb's own lattice sum gives F(2) = 0.85881883 (α ≤ 4000, |α′| ≤ 9). Adding the omitted density tail
(5^{1/4}/√5)/4000 = 1.672·10⁻⁴ gives 0.8589860, against S3's 0.858986015 ✓.

**The regulator window (R3).** Mode m carries |Γ_R(s + 2πim/R)| ≍ e^{−(π/4)|t + 2πm/R|}. So for 0 < t < π/R the m = −1/0 ratio is
e^{−(π/4)(2π/R − 2t)} ✓, and the first balance height π/R = 6.529 is the first certified row zero (6.5206) ✓. The Rouché step "zeros
of F_K track ζ_K's" holds only away from ζ_K's zeros' neighbourhoods unless the L-value ratio is bounded. That is a sketch, and it
is labelled PROVED-sketch ✓.

## 3. The κ-ladder (PASS on the identities; R1)

**What is right.**
- (i): c_κ(n) = Σ_{d^k|n}μ(d)d^{k−κ} = ∏_{p^k|n}(1 − p^{k−κ}). The Dirichlet series is ζ(s)/ζ(ks + κ − k), and the Haar mean is
  ∏(1 − p^{−κ}) = 1/ζ(κ) ✓.
- (ii): continuity ⇔ κ > k + 1 ✓.
  - Nit: discontinuity at Haar-a.e. h needs points whose zero coordinates make Σ_{h_p=0}p^{k−κ} diverge (e.g. all coordinates
    beyond y set to zero). "Infinitely many zero coordinates" alone does not force c_κ = 0.
- The upper bound in (iii) comes from the exact decomposition of D_κ ✓.
- The data and the exponents (¼ and 0.125 on RH) are as stated.

**R1 (required): the cancellation case.**

Throughout the memo, analyticity of A(s)/ζ(B(s)) in a half-plane is turned into "ζ ≠ 0 there". That step overlooks that a pole of
1/ζ(B(s)) at s₀ can be cancelled by a zero of the numerator ζ at s₀. It occurs at four places:
- C2(iii): "O(x^θ) ⇒ ζ(w) ≠ 0 for Re w > 2θ";
- R2.1: "M(σ) < ∞ ⇒ ζ(w) ≠ 0 for Re w > 2σ";
- R2.2(iii): the lower bound "from the poles at (ρ + k − κ)/k";
- R2.2(iv) and R2*'s twisted (iv).

It can be repaired in the cases that are used:

- **(iv), κ = k + θ, exponent ε → 0.**
  - A zero ρ of ζ with β > θ gives a would-be pole at s = (ρ − θ)/k, with Re s = (β − θ)/k > 0.
  - Cancellation needs ζ to vanish there. That point has real part < (1 − θ)/k ≤ ½, so by the FE the zero
    1 − (β − θ)/k + i(γ/k) also exists. Its real part exceeds (1 + θ)/2 > θ, and its height is |γ|/k.
  - Iterating sends the heights to 0, which contradicts the absence of zeros below height 14.13.
  - **So (iv) is TRUE as stated**, for k ≥ 2. The memo should add these three lines.
- **M(σ) < ∞ for every σ > ¼ ⇒ RH (item 5).** Analyticity holds in Re s > ¼.
  - A zero with β > ½ forces a zero at ρ/2 (real part β/2 ∈ (¼, ½)).
  - Its reflection has real part 1 − β/2 > ½, at height γ/2.
  - Iterating sends the heights to 0, a contradiction. **So the "∀σ > ¼" equivalence is TRUE**, and so is C2(iii)'s use
    "θ = ¼ + ε ∀ε ⇒ RH".
- **Not repaired:** the single-σ statements for σ ∈ (¼, ½).
  - These are "M(σ) < ∞ ⇒ ζ ≠ 0 on Re w > 2σ" (R2.1) and "O(x^θ) ⇒ ζ ≠ 0 on Re w > 2θ" (C2(iii)).
  - The reflected real part 1 − β/2 can fall below 2σ when β is near 1, which stops the chain.
  - Either restate them in the "∀σ" form, or prove them another way. As written they are not PROVED.
  - The general lower bound in (iii) likewise holds "unless ζ vanishes at (ρ + k − κ)/k". State it with that proviso.

## 4. R2*, Conrad, the graded lemma and O-mono (PASS; R2)

**Anchors (at source).** Each sentence in §N+1.1 is as cited:
- Kaneko p. 2 (Conrad ⇔ GRH; DRH stronger);
- KKK p. 2 (Conj. 1 ⇔ GRH ⇔ ψ = O(√x log²x); DRH ⇔ ψ = o(√x log x), Conrad Thm 6.2);
- 2206.02612: p. 5 (Conj. 3.1), p. 6 (table; Thm 3.2 Akatsuka), p. 11 ("stronger than GRH", [Con05, Thm 5.3]), pp. 8–9 (Thm 5.2 via
  Weil);
- KKK Thm 1 (FF DRH via Deligne).

**So R2* needs exactly Conrad's condition = GRH(χ), and is a restatement (F7).** It is not the DRH ✓. CITED-SECOND is the right label
for Conrad's and Akatsuka's own theorems ✓.

**Graded lemma.** It is right, for complex χ as well.
- Product convergence at real w₀ > ½ (to a non-zero limit; say so) ⇔ convergence of Σχ(p)p^{−w₀}. The p^{−2w₀} terms are absolutely
  convergent.
- Kronecker's lemma gives Σ_{p≤x}χ(p) = o(x^{w₀}). Hence ψ(x, χ) ≪ x^{w₀}log x, and −L′/L is analytic on Re s > w₀ ✓.
- The converse follows from the explicit formula ✓.
- "Probably classical": yes. It is the abscissa-of-convergence characterisation, so call it classical. "For real χ" is
  unnecessary.

**O-mono.** It is right. For f ≥ 0 eventually monotone, convergence of Σ_{χ(p)=±1}f(p) is equivalent to that of ∫f(x)dx/(2 log x),
unconditionally. That follows from the PNT in APs with an error O(x/log²x) after partial summation ✓.

The √2 / Aoki–Koyama paragraph matches 2206.02612 (6.1)–(6.3) ✓.

**R2 (required, small): R2*'s twisted (iv) has a cancellation caveat that the chain does not remove.**
- The twisted window's series is ζ(s)/L(ks + κ − k, χ). A pole at (ρ_χ − θ)/k can be cancelled by a zero of **ζ**, not of L(χ).
- That point has real part in (0, (1 − θ)/k) ⊂ (0, ½), so it would be an off-line ζ-zero.
- So the correct conclusion is "D_{κ,χ} ≪ x^ε at κ = k + θ ⇒ L(s, χ) ≠ 0 for Re s > θ, **or** ζ has an off-line zero at
  (ρ_χ − θ)/k".
- Both alternatives are RH-direction, so nothing breaks, but state it.
- Alternatively, twist the base as well: replace ζ(s) by L(s, χ′) with χ′ chosen so the chain closes.

**The tower calibration (§N+1.3)** is float and labelled. The DH pseudo-tower's "convergent to the wrong function" reading is right in
kind: it is blind to DH's off-line zero.

## 5. M(σ) (item 5)

- **(⇐):** see R1. It is TRUE for "M(σ) < ∞ ∀σ > ¼" via the halving chain. The memo's one-line proof omits the cancellation case,
  so add the chain.
- **(⇒):** on RH, 1/ζ(2s) ≪ |t|^ε for Re 2s ≥ ½ + δ, and |ζ(s)| ≪ |t|^{(1−σ)/2+ε} by convexity. So |ζ(s)/(sζ(2s))|² ≪ |t|^{−1−σ+2ε},
  which is integrable. A Paley–Wiener (uniform-in-strips L²) remark makes Plancherel's converse rigorous ✓.
- The **DH-window** calibration ζ(s)/DH(2s) is right in kind. Its poles come from DH's zeros halved (0.404 from 0.8085 + 85.70i).
  The data are float ✓.

## 6. The zoo (item 6)

**Z1: the Gaussian-window fake (PASS, with the hand tails checked).**

- **The rotated-contour formula, re-derived.**
  - For Re s > 1, rotate u ↦ e^{iφ}u (θ is analytic on Re u > 0).
  - Split at |u| = 1, and use θ(u) = u^{−1/2}θ(1/u) on the inner piece.
  - The polar term is ½[u^{(s−1)/2}/((s−1)/2) − u^{s/2}/(s/2)] at u = e^{iφ}, which is e^{iφs/2}(e^{−iφ/2}/(s − 1) − 1/s) ✓.
  - Each outer term is X^{−s/2}Γ(s/2, Xe^{iφ}) with w = e^{−πα′²/√5}, X = πα²/√5 ✓.
  - It continues to all s ≠ 0, 1 ✓.
- **The size claim.** With φ = π/2 − 4/t, e^{−φt/2} = e²·e^{−πt/4}. The terms are about 7× |Λ_F|, so there is no cancellation ✓.
- **(b), the term bound.** X^{−a}Γ(a, Xe^{iφ}) = e^{iφa}∫₁^∞u^{a−1}e^{−Xe^{iφ}u}du. So |·| ≤ e^{−φt/2}I(Re a, X cos φ) for both a and b
  (the b-term with −φ also gives e^{−φt/2}) ✓.
  - I(c, x) ≤ e^{−x}/(x − (c − 1)₊), using log u ≤ u − 1 ✓.
  - The script's (x_Z − 1) assumes (c − 1)₊ ≤ 1. That holds: Re a ≤ 1.5 and Re b ≤ ¼ on the half-path σ ∈ [½, 3] ✓.
  - x_Z = 75 by the choice of Z ✓.
- **(a), the Dirichlet tails.**
  - L2's 1-separation per unit α′-window is TRUE: the norm a² + ab − b² is a non-zero integer.
  - The window-weight sum is 2(1 + 0.2454 + 0.0036 + …) = 2.498 < 2.6 ✓.
  - Σ_{α>Z}α^{−σ} ≤ Z^{−σ} + Z^{1−σ}/(σ − 1), and the log-weighted derivative tail is also right ✓.
  - The |α′| > Y pieces use α ≥ 1/(k + 1) per window, so Σα^{−σ} ≤ (k + 1)^σ + ζ(σ) ✓.
- **(c), the derivative bound.**
  - ∂_a gives (iφ + log u); |·| ≤ φ + u. It is evaluated at max Re a, max Re b and min t, with x a lower bound for X cos φ ✓.
  - Telperion's `_segment_arg_change` uses **only** the jet's derivative and the midpoint value (arb_winding.py:162–173), so the
    script's placeholder value acb(0) in the jet is harmless ✓.
  - The 50× allowance is ample. For |α′| ≤ 10 the true factor is ≈ (1 + φ)/2. For |α′| > 10, one extra power of 1/x (≲ 3·10³ at t = 100)
    sits against ≳ 10⁵ slack in the absorbed 10⁻⁵⁰/cos²φ. bb's estimate of that piece is ~10⁻⁵⁶/cos^{1.5}φ at k = 10.
- **The half-path count.** It is the standard Backlund symmetry: the image of the right half under s ↦ 1 − s̄ is the left half reversed,
  with arguments negated. So N = ΔArg/π ✓. The edges sum to 131.9469 ± 0.006, so N ∈ [41.998, 42.002] ✓. There are 42 certified
  sign changes (the line mode needs only Re, since Λ_F is real on the line) ✓.
- **The row.** 8 zeros in [3.9, 8] × [1, 100], one per strip except [34, 45], exactly at t_k = 6.53, …, 97.93 ✓.
- **N3 (scope).** s3_arb_certs.py's comment justifies TAIL_EXTRA = 10⁻³⁰ "for sig ≤ 6", but the row boxes run to σ = 8. bb's recomputation
  at σ = 8 gives Σ_{k≥8} 2e^{−πk²/√5}((k + 1)^8 + ζ(8)) ≈ 8.6·10⁻³² (×2.2 for the derivative), which is still < 10⁻³⁰. **The certificate
  stands.** Fix the comment, or raise Y.
- **Independent checks (bb, own mpmath code).**
  - |F(4.08858 + 6.52059i)| = 1.3·10⁻⁸, against 6.6·10⁻³ nearby.
  - Λ_F(½ + 6.025i) = −1.317·10⁻⁵ and Λ_F(½ + 6.050i) = +4.649·10⁻⁶. That is S3's first bracket ✓.
- **Verdict.** The hand tails (a)–(c) check, both in derivation and in implementation. Z1 can be called certified in the Arb trust
  class, conditional on the hand tails as now reviewed. That is still not machine-checked; say "hand tails reviewed by bb".

**Z2: the ray-class mod-7 fake (PASS).**
- The characters check: χ₃₅,₉ = χ₅,₄·χ₇,₂ by CRT. The script asserts it, and the conjugates are asserted ✓.
- Both factors are even, so the Γ-factor is Γ_R(s)² and the conductor 245 ✓.
- The FE algebra: ηW = W^{1/2} = η̄ and η̄W⁻¹ = η, so Λ_f(1 − s) = Λ_f(s) ✓. The coefficients 2Re(ηa_ψ(n)) are real ✓.
- **Independent reproduction (bb, mpmath, characters built from the primitive root 3 mod 7).**
  - W = 0.9919779164085227 + 0.12641128651274i, with |W| = 1 and |W(s₁) − W(s₀)| = 1.6·10⁻⁴⁰.
  - Newton roots 0.589688156065 + 51.4644929389i and 0.706974420854 + 42.960758199i: every printed digit of the memo ✓.
- 72 sign changes against a main term of ≈ 76.5 is consistent with two off-line pairs ✓.
- There are no hand tails ✓.

## 7. Lean L1–L9 (all TRUE as written; N4)

| statement | check |
|---|---|
| L1 sqrt5_bracket (emitted) | TRUE and non-vacuous: (559/250)² = 4.99970 ≤ 5 ≤ 5.00417 = (2237/1000)². `Real.le_sqrt_of_sq_le` (Analysis/Real/Sqrt.lean:257) and `Real.sqrt_le_iff` (:227) exist in the pinned Mathlib |
| L1′ | TRUE (≈ 0.618) |
| L2 | TRUE: (a + bτ)(a + bτ′) = a² + ab − b² is a non-zero integer |
| L3 | TRUE: CRT, φ(P/q)c_q(a) = μ(q)φ(P)/φ(q). The edge cases P = 1 and q = 1 hold, and Squarefree 0 is false, so P ≥ 1 |
| L4 | TRUE (unique factorisation) |
| L5 | TRUE: ∏_{p^k\|n}(1 − p^{k−κ}) ∈ [0, 1], including κ = k |
| L6 sqrt13_bracket (emitted) | TRUE and non-vacuous: 12.9960 ≤ 13 ≤ 13.0032 |
| L7 | TRUE: x²((x + 1/x)² − (x + 1/x) − 3) expands to the quartic |
| L8 | TRUE: Σ_{d²\|N}b(d) = (B ∗ 1)(N) with B(d²) = b(d) multiplicative. The m = 0 / n = 1 edge case gives 0 = 0 |
| L9 | TRUE: Kronecker's lemma; dividing by b_N rather than b_{N−1} is harmless since b_{N−1}/b_N ∈ (0, 1] |

**N4.**
- L1 and L6 carry only the brackets. "τ is Pisot" goes through L1′ (sorry). "Salem of degree 4" also needs **irreducibility** of
  x⁴ − x³ − x² − x + 1, which no statement carries.
  - It is TRUE: no roots ±1. A reciprocal factorisation needs ab = −3 with a + b = −1, so a, b are irrational, and the (x² + ax − 1)
    form needs a + b = −1 (from x³) and a + b = 1 (from x) at once.
  - Add it as a statement if the Salem claim is to be kernel-backed.
- The L6 negative control "lo = 3606/1000" was refused only at the rationality guard (as S3 says), so the lower-bound branch has no
  exercised negative control. Rerun it with a Fraction input.

## 8. Other notes

- **N5 (KT74 filing).** §N item 1 calls F_N's twist-breaking "KT74's named escape 'the archimedean factor itself'". But S3's own
  analysis is that the breaking comes from the **additive structure** (the window on the conjugate embeddings), not from the Γ-factor.
  KT74's text (REVIEW_DQ1_DIVE §6) lists bounded window / large non-linear phase / the archimedean factor. F_N is an additive-structure
  escape (and infinite-rank, outside KT74's literal hypothesis). It is calibrated sign-free by Z1. Name it as such.
- **R2.2(ii) nit:** see §3.
- **F12 claims** (C1's F "not found in the literature"; Kopp the nearest) are not checked by me.

## 9. bb's files (scratch directory .../scratch directory/s3/; md5)

| file | md5 |
|---|---|
| bb_s3_zeros.py / .out (Z1 F(2), the row zero and the first line bracket; Z2 W and both zeros) | 235549d6039eb0842599e97337b5af65 / f7c8d3fca3ea435b6ab9f1affb934b71 |

The other checks are by hand, in §§1–7:
- C1(i), C1(ii), the rotated contour and the derivative bound;
- the 2.498 window sum and the σ = 8 tail;
- the κ-ladder identities, the cancellation chain and O-mono;
- L1–L9.

The Mathlib name check was a read-only grep of [local tools]/lean-env/.lake/packages/mathlib.

**Not checked:**
- BMP, BHS and Moody at source;
- Kopp;
- s3_kappa_ladder, s3_dh_window, s3_balance_hunt and s3_crystal_tower (outputs not re-run);
- the C1(i) numerical check at |m| ≤ 3 (no Hecke L-values of my own);
- the Rankin–Selberg identity L(π_m × π̃_m) = ζ_K L(λ_{2m}) (FROM MEMORY in the memo).

conjecture1_proved = False. AI review by bb, NOT an operator read-back.

# GEN-H, Theorem A: an explicit lower bound for every class number (lead, 2026-10-23)

Status: the proof is on paper. Every ingredient except the final summation step is already a kernel-checked HCN lemma
(tenth-discriminant v1.2.0, hcn/formalization). The numerics are COMPUTED (mpmath) and not certified. Nothing is in Lean
yet; the Lean step is queued for after Wed 2026-10-28 16:00 ET. CREDIT (corrected 2026-10-23): this bound is LemmaLab's in substance. Tao-thread comment 698484 states
H(d, 7/8) >= C d^{3/8} with C >= 1/12, certified in Arb, from the class-sum bound of comment 698478 (cn1/refs/
tao_comments_2026-10-21T1923ET.txt:161-175). Stronger posted results:
- LemmaLab 698478: per-h certified thresholds (h<=2: 4164; h<=10: 2.81e5; h<=100: 6.64e7; h<=1000: 1.18e10;
  h<=2000: 5.42e10; h<=5000: 4.02e11; d >= 2^40 => h >= 7946).
- Comment 698561 (Anonymous; Zenodo 10.5281/zenodo.23251443): all h <= 3000 determined under Kimura's explicit
  real-zero bound; under 7/8 the 2^40 tables would settle h <= 17,357.
The lead's earlier statement that the true max d / h^2 stays in [100, 190] was WRONG (sampled 8 values of h): over all
h <= 100 it is 97.2 (h = 4) to 249.7 (h = 63). It is not progress on RH. conjecture1_proved = False.

## Statement

Let K = Q(√-m) with m ≥ 1 squarefree and m ∉ {1, 3}. Let d = |disc K| and h = h(K). With Mathlib's riemannZeta and
Real.Gamma, put a_m = (2/3)√d and define:
- c1(d) = 2^{3/4} √π · Γ(3/8)/Γ(7/8) · d^{-3/8}. This is `coeffg 1 d`, HCN/Numerics/Threshold.lean:46.
- B(d) = Bg(a_m, d). This is HCN/Statements/GeneralCS.lean:78, with c = π√d/(2a_m) = 3π/4.
- P(d) = ζ(7/4) + c1(d) ζ(3/4) - B(d). This is `Pv d`.
- T(d) = a_m^{-7/8} ζ(7/4) + c1(d) ζ(3/4) - B(d). This is `Tv d`.

**Theorem A.** P(d) + (h - 1) · T(d) ≤ 0.

**Corollary A1.** If T(d) < 0, then h ≥ 1 + P(d)/|T(d)|.

**Corollary A2** (numerical constant, COMPUTED; certification pending). For every d ≥ 1000, h > d^{3/8}/12. Equivalently,
every imaginary quadratic field of class number h has d ≤ max(1000, (12h)^{8/3}).

## Proof

1. **Class partition** (kernel-checked: HCN.Statements.ClassPartition). On Re s > 1, ζ_K(s) = Σ_C ½ Z_{Q_C}(s), summed over
   the h ideal classes. Each Q_C is a positive definite form of discriminant -d with leading coefficient
   1 ≤ a_C ≤ (2/3)√d. The principal class has a_C = 1.
2. **General Chowla–Selberg** (kernel-checked: HCN.Statements.GeneralCS). Each ½ Z_{Q_C} equals mainTermg + E_Q, which is
   holomorphic on {Re s > 1/2} \ {1}. At s = 7/8 the real part is at least
   a_C^{-7/8} ζ(7/4) + coeffg(a_C, d) ζ(3/4) - Bg(a_C, d).
3. **Uniform class bound** (kernel-checked: `coeffg_le_coeffg_one`, `Bg_mono`; ζ(3/4) < 0). We have a_C^{-7/8} ≥ a_m^{-7/8},
   coeffg(a_C, d) ≤ coeffg(1, d) and Bg(a_C, d) ≤ Bg(a_m, d). So every class contributes at least T(d), and the
   principal class at least P(d).
4. **Positivity** (kernel-checked: CN1 Positivity, with OpenAI's 7/8 theorem at real points; CN1 numerics give
   ζ(7/8) < 0). By the identity theorem (CN1 Continuation), ζ(s) L(s, χ_{-d}) equals the class sum at s = 7/8. Its value
   there is ζ(7/8) L(7/8, χ_{-d}) ≤ 0.
5. Summing step 3 over the classes, 0 ≥ P(d) + (h - 1) T(d). ∎

HCN's `three_le_classNumber_of_ge` is the case h ≤ 2 of step 5. The general case replaces "h ≤ 2" by an arbitrary h.

## Numerics (COMPUTED, mpmath dps 30; genbound.py md5 8d482a45, output md5 2211c6a8)

- c1(d) |ζ(3/4)| = 22.3156 · d^{-3/8}. As d → ∞, h_lb(d)/d^{3/8} → ζ(7/4)/22.3156 = 0.087935.
- κ(d) = (1 + P/|T|)/d^{3/8} ≥ 0.08366 on [10^3, 10^15], with the minimum at d = 10^3. It decreases toward 0.087935 from
  above for d ≥ 10^8 (0.08828 at 10^15, 0.08797 at 10^30). So 1/12 = 0.08333 works for d ≥ 1000. A proof of the tail is
  routine: |T| d^{3/8} = 22.3156 + O(d^{-1/16}) and P → ζ(7/4).
- Cutoffs D*(h), the largest d with h_lb(d) ≤ h, compared with the true maxima (PARI, complete by Watkins for h ≤ 100;
  hmax3.out md5 01d049d6):

| h | D*(h), Theorem A | true max d | ratio |
|---|---|---|---|
| 1 | 765 | 163 | 4.7 |
| 2 | 4,346 | 427 | 10.2 |
| 3 | 12,391 | 907 | 13.7 |
| 5 | 47,250 | 2,683 | 17.6 |
| 10 | 295,831 | 13,843 | 21.4 |
| 20 | 1,870,859 | 58,507 | 32.0 |
| 100 | 137,152,263 | 1,856,563 | 73.9 |

Consistency: h = 2 gives 4,346, below HCN's proved cutoff 4,778. The proved cutoff is conservative because it closes
with rational brackets. h = 1 gives 765, above CN-1's 652. CN-1 bounds the principal remainder at a = 1 (exponentially
small); Theorem A uses the worst class's B(d) for every class.

## What it is and is not

- **Effective and uniform:** h ≫ d^{3/8}, with an explicit constant, for every imaginary quadratic field at once. Before
  2026 the best unconditional effective lower bound grew only like log d (Goldfeld; Gross–Zagier; Oesterlé's constant).
  The gain comes entirely from OpenAI's 7/8 theorem.
- **Weaker than the truth:** h is about √d L(1, χ)/π, and the true maxima grow like h² (the table's ratio grows slowly).
  Exponent 3/8 gives cutoffs growing like h^{8/3}.
- **Stronger target (EHC-1, round 4):** use the 7/8 zero-free region through L(1, χ) and the class number formula to get
  h ≫ √d/log d, or an effective d^{1/2-ε}. That needs new analytic Lean work (contour or Borel–Carathéodory estimates).
  It is a plan, not a result.

## Lean plan (after the reset)

GEN-H-1: in the HCN tree, add
`HCN.Assembly.General.classNumber_lower : Pv d + (classNumber K - 1) * min (Tv d) 0 ≤ 0`, generalising
`three_le_classNumber_of_ge`. Then add Corollary A2, with monotonicity proofs for the tail and rational brackets at
d = 1000. Run Comparator, the closure audit and controls (a tampered constant 1/11 must fail at d = 1000, where κ < 1/11).
bb reviews it, and nothing is made public without the user's word.

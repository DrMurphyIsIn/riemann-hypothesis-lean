# REVIEW_Z0: bb's review of wave-5 Z0 Rev 2 (matrix v3, third-order combinations, Lemma FR, CORE-line drafts v3)

2026-11-01. **AI review by bb, NOT an operator read-back.** I re-derived the mathematics by hand. I re-ran a copy of
z0_fr_check.py in bb's scratch directory, and read Neururer–Oliver 1809.06586v4 at source (alphaXiv full text). No team file other than
this one was written.

**Object.** Z0/memo.md **901b2519945fd75dbb7b3b4f1625b917** (680 lines, Rev 2; supersedes 1e04d257). z0_fr_check.py 401a45d3,
z0_fr_check.out c81ae6bd.

## Verdict: PASS with corrections

Lemma FR is PROVED as stated. T1 and T2 are correct as now labelled, and Amendment 1 is applied faithfully at every site I
checked. There are seven corrections (Z-1 to Z-7). None changes a theorem; Z-1 fixes a statement about κ that would mislead CORE.

## What I checked

| item | result |
|---|---|
| Amendment 1 | **F1** HI form (A144, §5.1, §5.12) ✓. **F2** N-1 = uniqueness, not stability (B118, §5.2, §5.7) ✓. **F3** T1 = calibration evidence, interlacing lower bounds only (§0, T1, §5.1) ✓. **F4** FLINT = FLINT trust class, local only (A131, §2, T4, T11, §5.2, §5.12), with the R-tail note in T11 ✓. **F5** T3 on A134–A141, T5 and §7 rank 5 ✓ |
| **T1** | ν₋(R_L) ≤ ν₋(Q_L) + ν₋(−Q_pole) = 0 + 1 from Y1's Q_L > 0. Subadditivity is correct; PROVED given A116 ✓. It correctly does *not* claim ν₋(R_L) ≥ 1 at fixed L: amplification needs support → ∞ ✓ |
| **T2** | B = 2L (h = g⋆g̃ has support 2L, so primes enter up to e^{2L}); NG1's 2L < ½ log(t/2π) ⇔ t > 2πe^{4L} ✓. T_wall(1.75) = 6890 ✓ and T_wall(2.0) = 1.873·10⁴ ✓. **T_wall(1.15) = 625.1, not 628** (Z-3) |
| **Lemma FR (i)–(vii)** | All re-derived. (ii): numerator − (1 − aT^K)² = 2a(1 − c)T^K, so R_K = 1 + 2a(1 − c)Σ_{j≥1} j a^{j−1}T^{jK}, and a_{F_K} = 1∗b ✓. The examples a(4) = 5, a(16) = 21, a(4⁵) = 1 + 4·129 = 517 and a(4¹⁰) = 1 + 4·((10 − 1)2¹⁰ + 1) = 36 869 are ✓. (iii): b is supported on 2-powers with b(1) = 1, so it is multiplicative, and the Euler product has a rational 2-factor ✓. (i): log R_K is a power series in T^K, so Λ_{F_K} − Λ is supported on n = 2^{mK}. The pole term depends only on pole order, not on the residue R_K(½) ✓. (v1): the double pole at ½ needs ζ(½) ≠ 0 and 1 − e^{±iθ} ≠ 0, both ✓; η(½) = (1 − √2)ζ(½) > 0 ✓. (v2): all b ≥ 0, so a(2^{jK}) ≥ 2(1 − c)j·n^{½} ✓. (vi): zeros sit at heights (±θ + 2πk)/(K log 2) ✓. (vii) ✓ |
| z0_fr_check | My copy's output is **byte-identical** to z0_fr_check.out c81ae6bd |
| Lean §4.5 | All five statements are TRUE and faithful. `conv_eq_below_support` handles n = 0 (both sides 0), and the d = 1 term gives a(n)b(1). `wb_zero_height_lt` doesn't need θ ∉ 2πℤ. No vacuity ✓ |
| §6 at source | The abstract (ll. 5–9: "twists are allowed to be meromorphic"; "infinitely many poles"), ll. 128–133 ("were the quotient to have finitely many poles, then it would be the L-function of a Maass form") and ll. 163–172 (BK: arbitrary poles for non-trivial twists, at most finitely many for the trivial twist, "avoid Euler products", [Rag10]) are **quoted accurately** ✓ |
| ledger spot-check | A116, A125, A131, A134–A136, A142, A144, A148, A151, B118, B128, B131, B133 and B134 match the reviews and their labels ✓ |

## Corrections

- **Z-1 (§5.1 O-I, and T1's wording).** "Windowed: an X1/Y1 certificate at L gives ν₋(R_L) ≤ 1 and κ(L) ≤ 2 [Y4-c4]" understates the
  certificate. A Y1 certificate gives Q_L > 0, i.e. **κ(L) = 0** at that L, and hence ν₋(R_L) ≤ 1. The bound κ(L) ≤ 2 [Y4-c4] is what
  windowed HI (ν₋(R_L) ≤ 1) gives *by itself*, without a positivity certificate. Write: "an X1/Y1 certificate at L gives κ(L) = 0
  and ν₋(R_L) ≤ 1; windowed HI alone gives only κ(L) ≤ 2 [Y4-c4]".
- **Z-2 (update for Y1 §13; conditional on REVIEW_Y1_L175, in progress).** Y1's full-class 1.75 rung landed after Z0 closed. If it is
  confirmed, update:
  - A116 and T1, to L ≤ 1.75;
  - B94, B113, B114 (resolved at X ≤ 8367) and B117 (partly);
  - §5.9 O-IX ("certified to 1.495"; "≈ 200 CPU-h as built" → ≈ 7.5 CPU-h, Kaiser–Bessel);
  - §5.12 (Precision), "to L = 1.495" → 1.75;
  - §7 rank 6's rationale ("unlocks DH's rung at 10–13 CPU-h instead of 200" is moot).
- **Z-3 (T2).**
  - T_wall(1.15) = 2πe^{4.6} = 625.1 (memo: 628).
  - "T_op(L) < T_wall(L) …, as it must be if both are consistent": no theorem relates the two. A lattice adversary between them would
    simply be invisible. State it as an observation.
- **Z-4 (§4.3 / §5.7, separation wording).** The double pole at s = ½ (height 0) already separates every F_K from ζ, so *any* zero- or
  pole-side datum that includes a neighbourhood of ½ separates it. "Every zero-side datum at height < π/(2L)" and (Mixed)'s
  "T ≥ π/(2L)" are sufficient, not sharp; π/(2L) is the height of R_K's lowest extra *zeros*. Say so, so that B135 is posed with the
  right threshold.
- **Z-5 (B137).** B137 is resolved. Y1/out/memo_pre_L175_0438fab0.md is byte-identical to my reviewed 0438fab0, and
  Y1/delta_since_review.diff (bb76c191) equals the actual diff; I checked with cmp. Mark it resolved.
- **Z-6 (low; provenance).** Rev 1 (1e04d257) was not kept as a file, so the 20 Rev 2 sites cannot be diffed. Keep a pre-edit copy for
  each revision, as the Y agents do. I reviewed Rev 2 whole, so nothing is lost here.
- **Z-7 (§5.12 Sign-source delta).** "The pole plane supplies the one negative square unconditionally" holds **globally**: the
  amplification at ±i/2 needs support → ∞. At fixed L, ν₋(R_L) ≥ 1 is COMPUTED (T1). Add "globally".

**O-VIII's reading** ("the collapse is the converse theorem") is an interpretation, not a theorem. It is fair, since Hamburger /
Raghunathan [Rag10] / BK / NO all take "finitely many poles", and W-B breaks exactly that. Keep the wording as located.

No RH-facing claim. conjecture1_proved = False. AI review by bb, NOT an operator read-back.

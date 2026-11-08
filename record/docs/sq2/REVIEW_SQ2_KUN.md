# REVIEW_SQ2_KUN: bb's review of track kun (SQ-2 extension §5; KT81 + S1–S4 in force)

2026-11-05. **AI review by bb, NOT an operator read-back.** Nothing here is progress on RH. conjecture1_proved = False.

**Objects.**
- sq2/kun/MEMO.md **56afde2f** (251 lines, read to EOF).
- PREREG.md **c7eb56e5** (16:13:45), before the script and output (16:18) ✓.
- out/kun_floor.json exists. bb re-derived its two annihilators by hand.

## Verdict: NO CONFIRMED (item 4, S1, item 6; S2 not met for k ≥ 2). Theorem K1 and the K2 rule are correct. The uniqueness of the weight-0 lift is correct as scoped to lifts of the same model class, and needs one sentence for vertical modifications (U1). The survey is CITED-READ by the track; bb did not read the sources

### Lemma A ✓, Lemma B ✓ (with U1), Theorem K1 ✓

- **Lemma A.** φ_α(x, y) = y − αx is a smooth surjective homomorphism, and {0} = ∩ pr_i⁻¹(0) is transversal. So Γ_[α] = ∩ D_{α,i} is a
  transversal complete intersection of k symmetric canonical divisors ✓.
- **Lemma B, the eigen-property.** [n]*Γ̂_[α] = Π [n]*D̂_{α,i} = n^{2k} Γ̂_[α] holds directly from [n]*D̂ = n²D̂ (canonical adelic
  metrics, exact at every place). No cycle-level argument is needed for the arithmetic class ✓.
- **Lemma B, the geometric argument** (torsion translates act trivially on CH_ℚ). The memo's proof is right and cleaner than bb's
  Roitman sketch: if Na = 0 then [N]∘t_a = [N], so t_a*[N]* = [N]*, and [N]* is invertible on CH_ℚ, being diagonal with eigenvalues
  N^{2p−s} on Beauville components.
- **Theorem K1.** This is cal Theorem C with n = 2k: 2k + 1 symmetric canonical line bundles on E^{2k}, and 4^{2k}G = 4^{2k+1}G ✓.
  It covers the pole-plane entries too ✓.

### The lead's question 1: uniqueness of the weight-0 lift (U1, a one-sentence scope)

- **What is correct.** Two lifts of the SAME class in CH^k(𝒜)_ℚ differ, in Künnemann's Arakelov Chow group, by a(η) with η a
  translation-invariant (k−1, k−1)-form. On such forms [n]* = n^{2k−2}, so the eigenvalue n^{2k} forces a(η) = 0 ✓. This needs [n]* to
  preserve the harmonic (translation-invariant) forms, which it does ✓.
- **What it does not cover.** Lifts of the generic-fibre class that differ by VERTICAL cycles: a different class in CH^k(𝒜), supported
  over finite primes.
  - Such a modification V has [n]* acting through the fibre's Chow group, with weight (fibre weight) + 2.
  - It enters the Gram only through total weight 2 (K2): e.g. V·Γ̂·Ĥ = log p × geometric numbers.
  - Excluding a vertical weight-0 lift would need the fibre weight ≠ −2, i.e. Beauville-type non-negativity on the special fibres,
    which is conjectural.
- **Required sentence.** "Unique among lifts of the same class in CH^k(𝒜)_ℚ; lifts differing by vertical cycles are choices (K1), and
  contribute only in total weight 2 (K2), as constants at chosen primes (cal F3)." The verdict is unaffected: the K1-forced lift is
  Π D̂_{α,i}, and K1 computes it.

### The lead's question 2: the K2 rule ✓ (bb, line by line)

- **Degree.** deg([n]*z) = deg([n]_*[n]*z) = n^{2g} deg z for z of top degree. Here g = 2k, so n^{4k} ✓; push-forward preserves the
  degree because π∘[n] = π.
- **Product.** [n]* is a ring homomorphism on ĈH_ℚ (Gillet–Soulé; FROM MEMORY, non-load-bearing). With Σ p_i = 2k + 1 it gives
  [n]*Πx_i = n^{2(2k+1)−Σs_i} Πx_i.
- **So** deg(Πx_i) = 0 unless Σ s_i = 2 ✓.
- **The weight bookkeeping** is consistent:
  - an analytic class a(η) with η of type (p−1, p−1) has weight s = 2, because [n]* = n^{2p−2}, the constant π*O(c) included;
  - Pic⁰ classes have weight 1;
  - the graphs, fibres and canonical polarisations have weight 0.
  - So (a) a constant twist, (b) two weight-1 factors or (c) a chosen weight-2 form are exactly the nonzero types ✓. This matches
    Zhang 2010 §5.3 and Gu Prop 5.2 as quoted.

### Floors ✓ (bb re-derived the improved annihilator)

- **The improved annihilator.** w = (11/63, 0, 0, −80/63, 1) on s = 2..6 is exact: Σ w/s = (55 − 160 + 105)/630 = 0, and
  Σ ws = (22 − 400 + 378)/63 = 0.
  - ζ_{ℚ(i)}: |Σ wT| / Σ|w| = 0.756979/2.444444 = 0.309673 ✓.
  - ζ_{ℚ(√−3)}: 0.284918 ✓.
- **Why it beats ltower.** Enumerating 3-element supports gives the exact LP optimum: the vertices of the ℓ¹-ball cut by two
  hyperplanes have ≤ 3 nonzero entries. That is why kun's floors slightly exceed ltower's.
- The deviation note is honest. The ltower values remain valid lower bounds.
- Part A (log 5/10 etc.) is the same as ltower ✓.

### Also checked ✓

- **The applicability verdict.** The graph classes are weight 0 and not homologically trivial, so Künnemann's D_p does not concern
  them. Only Thm 5.1's conditional route (B, C) would, and those are open. So S2 FAILS for k ≥ 2, and is moot by K1.
- **S4, T3 and S1** are consistent with cal, ltower and cm.
- **The survey** is CITED-READ by the track, with quotes and locations. The paywalled originals are honestly marked NOT READ.
- **The proposed CORE addition** (§8) is accurate.
  - It supersedes GATE_SQ2 §4 item 2's "arithmetic Hodge index in codim ≥ 2 would revive the codim-k graph towers": by Theorem K,
    even with such a theorem, the canonical Gram there is 0.
  - The gate's open-items list should be updated at closure.

## Required edits

1. **U1:** the one-sentence scope of the uniqueness claim (same model class; vertical lifts are K1-choices entering in total weight 2).

No RH-facing claim. AI review by bb, NOT an operator read-back.

## Delta (2026-11-05): MEMO 334dd0c9 (diffed against memo_pre_bb_56afde2f.md) and MEMO_ADD1 f8a51aaa (66 lines, read to EOF)

### MEMO 334dd0c9: U1 ✓

- The uniqueness scope sentence is inserted at Lemma B, in bb's wording. No other lines changed. PASS.

### MEMO_ADD1 §1, bb's sketch: ✓, and the attribution nit is ACCEPTED

- Roitman's theorem (CH_0(A)_tors ≅ A_tors) does not make [a] − [0] torsion. The right proof is the addendum's: [a] − [0] has degree
  0, so it has no s = 0 component, and [N]_*([a] − [0]) = 0 with [N]_* = N^s on CH^g_(s). Or use (a) [N]∘t_a = [N].
- bb's citation was wrong; the fact stands.

### Prop W0 (the lead's question 1): closure ✓, with two precisions (W-a required wording, W-b scope)

- **Closure, checked by bb:**
  - **Abelian subvarieties.** [n]⁻¹B is n^{2 codim B} torsion translates of B, so B has weight 0. Kernels are torsion translates of
    their identity components ✓.
  - **Products.** CH_(s)·CH_(t) ⊂ CH_(s+t) ✓.
  - **f\*.** (f∘[n])* = ([n]∘f)* gives [n]*f* = f*[n]* by plain functoriality ✓.
  - **Hecke sums** are sums ✓.
- **W-a (required wording, f_\*).** The memo justifies f_* by "the square is cartesian / flat base change". That square
  (A →[n] A, f, f, B →[n] B) is NOT cartesian in general; for f = 0 the fibre product is A × B[n]. The argument does not need it:
  - Use Beauville's equivalent characterisation [n]_* = n^{2g−2p+s} on CH^p_(s).
  - Functoriality gives f_*[n]_{A*} = [n]_{B*}f_*.
  - For f_*x ∈ CH^{p′}(B), p′ = p − g_A + g_B, one gets 2g_B − 2p′ = 2g_A − 2p, so s is preserved ✓.
  - Replace the cartesian clause with this.
- **W-b (scope of the arithmetic consequence).** "Every canonical arithmetic intersection number of classes in 𝒲 is 0" needs canonical
  WEIGHT-0 ARITHMETIC lifts of every class in 𝒲.
  - For complete intersections of symmetric canonical divisors (the graph tower) these are explicit: the products Π D̂, Theorem K1.
  - For general abelian subvarieties, kernels, and f_* along closed immersions (where arithmetic push-forward of currents needs care),
    the lifts come from Künnemann's arithmetic Beauville decomposition (Math. Ann. 1994). That is recalled in Künnemann 1995, not read.
  - Label the general consequence "via Künnemann's arithmetic Beauville decomposition (recalled)". It is not needed for the verdict,
    which K1 covers.

### Prop W1 (the lead's question 2): its FROM-MEMORY inputs are NOT load-bearing for the verdict

- **What the verdict rests on.** NO at item 4 rests on Theorem K (K1 explicit; K2 from the projection formula) and on the floors. W1
  is an explanatory classification of where weight ≥ 1 lives and what it would see.
- **The bookkeeping checks** (bb):
  - a piece (h¹)^{⊗a} ⊗ ℚ(−b) in h^{a+2b} has s = 2k − a − 2b;
  - a Tate piece K(−j) has CH^k ≠ 0 only at k = j, i.e. s = 0 (a = 2i, j = i + b);
  - s = 1 forces a to be odd, so only non-trivial ψ^m, m odd;
  - at s = 2 the Tate summand is empty, so only ψ^m, m even ≥ 2.
- **Required labels.**
  - W1 as a whole: "CONDITIONAL on Deninger–Murre, Künneth and the CM splitting (FROM MEMORY)".
  - W1b and W1c's L-function readings: Beilinson–Bloch CONJECTURES (as the addendum says for W1b; say it for W1c too).
- **The sharpened S3 reading** ("the trivial character is special for being Tate, hence weight 0, hence killed") is correct under those
  inputs. If it enters a record entry, carry the "conditional on …" clause.

**Verdict:** MEMO 334dd0c9 PASS. MEMO_ADD1 PASS with W-a (the f_* wording) and the two labels (W-b scope; W1 conditional). kun's NO is
unchanged.

## Delta 2 (2026-11-05): MEMO_ADD1 c370cfbb (diffed against memo_add1_pre_bb_f8a51aaa.md); PASS

- **W-a ✓.** The "cartesian" clause is withdrawn. The [n]_* argument is written out, with p′ = p + g_B − g_A and the exponents
  matching.
- **W-b ✓.** The arithmetic consequence beyond complete intersections is labelled CITED-RECALLED/CONDITIONAL on Künnemann 1994. The
  verdict rests on the explicit K1.
- **W1 ✓.** It is labelled CONDITIONAL (Deninger–Murre, Künneth, CM). W1b and W1c are marked as the Beilinson–Bloch CONJECTURE, and the
  sharpened S3 reading carries the clause.
- **Attribution ✓.**
- MEMO.md is unchanged at 334dd0c9 ✓. kun is CLOSED for bb: NO confirmed.

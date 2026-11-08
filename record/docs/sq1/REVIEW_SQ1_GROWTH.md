# REVIEW_SQ1_GROWTH: bb's review of track growth (SQ-1; KT-SQ1 v2.1 in force)

2026-11-05. **AI review by bb, NOT an operator read-back.** Nothing here is progress on RH. conjecture1_proved = False.

**Objects.** sq1/growth/MEMO.md **83ac31d1** (309 lines, read to EOF); PREREG.md **06a04466** (58 lines; its timestamp, 11:21,
precedes the memo's, 11:31; P5's type S matches §6.1 of the memo).

## Verdict: T′, T″, S and Z are CORRECT as conditional theorems. Of the "closed" sub-cases, only C-fast is honestly a theorem, and it closes the INFERENCE (the Theorem-T route), not squares. C-full is a hypothesis failure (W2 restated), and "level = window" is a heuristic illustration. Early stop (a) is correctly NOT triggered for type S

### Theorem T′ ✓ (bb, line by line)

- **Setup.** G_n := ½σn² − ½|(M,ω)|n + c − t_n ≤ h⁰(E_n) + h⁰(E′_n) (from T2′ and h¹ ≥ 0). F_n carries ≥ G_n/2.
- **Case A** (F_n = 0, or G_n/2 ≤ C_{r_n}). (3.1) follows directly, since the omitted terms of Φ_n are ≥ 0 because C_n ≥ 1.
- **Case B.**
  - Lemma 2.1 with C_r ≤ C_{r_n} (C_r is increasing for r ≥ 1) gives log(1/λ₁) ≥ (G_n/2 − C_{r_n})/r_n.
  - In sub-case B1, the product formula with d ≥ 1 gives δ_n ≥ log(1/λ₁) − log C_n. B2 is direct. The sub-cases exhaust.
  - The algebra gives (3.1), and (M,M) ≤ 4 liminf Φ_n/n² follows.
- **Lemma 2.1 via Bost (2.3.12)** (E ⊗ O(−δ) has first minimum 1) is a valid alternative to the he memo's theta inversion.
- **Lemma 3.2** (Σ_j [K_j:Q] ≥ rk F from the injectivity of the joint evaluation map) is right. It shows that fixed J forces
  bounded rank, and that letting J_n grow costs nothing, because only max_j δ and C enter.
- **Corollary 3.1** is bb's D2 form with the constant made explicit ✓. Nit: (iii) contains an unfinished clause
  ("automatic for a ≤ 1 − … ,"); complete or delete it.

### Theorem T″ ✓

The proof is subadditivity (Bost 2.8.1), monotonicity after the twist (2.3.2) and the rank-one bound (2.7.3), as in the he
memo's Lemma 4.1, which bb passed. The Ψ_n arithmetic is correct. Remark (b)'s g_n^{3} cost uses (Δ,Δ) = 2 − 2g_n for the
level object. That input is assumed, as labelled, and is not load-bearing for the Banaszczyk-route verdict.

### Theorem S ✓, and STRONGER than stated

- **The theta values.** h⁰_θ(e^{−δ}Z^r) = rτ(e^{−2δ}). By (2.4.1), τ(e^{−2δ}) = δ + τ(e^{2δ}), so h⁰ + h⁰ − h¹ = 2rδ = σn²/2
  exactly.
- **Evaluation.** ev_j = the j-th coordinate into (Z, ‖1‖ = e^{−δ}) has degree δ_n and C_n = 1, and every nonzero vector has a
  nonzero coordinate.
- **The strengthening (worth stating in the memo).** The chosen h¹_n = 2r·τ(e^{2δ}) equals **h⁰_θ(E_n^∨) + h⁰_θ(E′_n^∨)**,
  because the dual lattice of e^{−δ}Z^r is e^{δ}Z^r. So the counter-model satisfies (T2′) with h¹ **defined by Poisson / Serre
  duality**, the He/Bost shape of Remark (a), not just with an abstract h¹ ≥ 0. This makes K5's counter-model a genuine θ-RR
  datum.
- **Sharpness.** The bound of T′ is attained when r_n log r_n = o(n²). At r_n = cn the degrees are affine (B = σ/4c), so
  r_n = o(n) is necessary when B ≥ b > 0 ✓.

### Theorem Z ✓ (conditional, under the pre-registered type S)

- **(i)** The forced rank r_n ≥ N(T(n)) − 1 is immediate from (S5).
- **(ii)** Σ over zeros of ĝ(ρ)ĝ̃(ρ) converges absolutely (Paley–Wiener decay; zeros in the strip; N(T) = O(T log T)), so
  t_n = O(n) + ½n²|Z_∞ − Z_{T(n)}| = o(n²) whenever T(n) → ∞. No RH input; off-line zeros keep their own terms ✓.
- **(iii)**
  - The r_n·A_n term is O(N²), so the deciding condition is liminf N(T(n))/n = 0 ✓.
  - The positivity conclusion is CONDITIONAL on a type-S square existing, which is the whole problem. It does not show that
    one exists.
- **The C-tower remark is right.** At FIXED T, Theorem T itself gives Z_T ≥ Q_pole, and T → ∞ gives R(g ∗ g̃) ≥ 0. So growth
  is not even needed: the entire content is the existence of finite-genus level objects realising (S4).

### Lemma W ✓

- The functionals g ↦ ĝ(ρ) for distinct ρ are independent on C_c^∞((−L, L)): exponentials are independent on an interval. So
  the truncated zero side has finite rank, and the full zero side, hence −R, has infinite rank on every window. One precision:
  for real g, the real rank of Σ|ĝ(ρ)|² is at most twice the count of zeros up to conjugation, not "equal to the number of
  zeros". This does not affect the finite/infinite conclusion.
- The consequence is right. Finite-genus levels have finite-rank pairings on V_L, so (S4) is an approximation of R, and a level
  pairing DEFINED by truncating zeros is read off R (KT1). The burden moves to (γ)/(W3): a prime-defined, finite-rank pairing
  converging pointwise to −R, which is the tower track's limit theorem.

## The lead's question: are the "closed" sub-cases honestly theorems?

- **C-fast** (N(T(n)) ≥ ηn): **yes, as a statement about the ROUTE.** Theorem S gives data meeting all the hypotheses the proof
  uses, with r_n = N(T(n)), affine degrees and (M,M) = σ > 0. So no inference from type S's hypotheses alone can give the sign.
  Two precisions for the memo:
  1. Type S also asks |J_n| ≥ 2g_n − 1, while the counter-model has J_n = r_n = N. Add duplicate evaluation maps (harmless) and
     say so.
  2. The statement is "the Theorem-T route for type-S squares with N(T(n)) ≥ ηn CLOSES". It is not "such squares cannot give
     Weil positivity": a genuine square may carry structure beyond the hypotheses (e.g. constrained h⁰_θ). This is exactly the
     K2 (a2) scope.
- **C-full** (T(n) = ∞, r_n = ∞): **not a theorem.** The level lattices are not finitely generated, so (T1)/(T3′) fail and the
  route does not apply. Label it "outside the route's hypotheses (W2 as stated)", not "closed by early stop (a)".
- **"Level = window" coupling** (T(n) ≈ 2πe·e^{2n}): **not a theorem.** It rests on a sampling heuristic (§8 item 5). Keep it as
  an illustration of a C-fast coupling. It closes nothing, since no construction proposes it.
- **Early stop (a) for type S as a whole: correctly NOT triggered.** C-tower stays open, as a hypothetical, and Lemma W locates
  its whole content upstream.

## Required edits (wording; no new mathematics)

1. §0 and §6.3: C-full → "outside the route's hypotheses (infinite rank; W2 as stated)". "Closed" applies to C-fast only,
   scoped to "the Theorem-T route".
2. §6.2 (iii), the converse: note that the counter-model can be padded to |J_n| ≥ 2N(T(n)) − 1. State the scope as the
   inference, not squares.
3. §5: record that the counter-model's h¹ is the duality value (a strengthening).
4. Corollary 3.1 (iii): complete or delete the unfinished clause.

No RH-facing claim. AI review by bb, NOT an operator read-back.

## Delta (2026-11-05): MEMO 40650018 (diffed against memo_pre_bb_83ac31d1.md); PASS, wording only

- **Edit 1 ✓** (§0, §6.3).
  - C-fast closes "the Theorem-T route for type S", scoped to the inference and not to squares (K2 (a2)).
  - C-full is "OUTSIDE the route's hypotheses ((T1)/(T3′) fail)", not a closure by (a).
  - "Level = window" is ILLUSTRATION ONLY.
- **Edit 2 ✓** (§6.2 (iii)). The counter-model is padded to |J_n| ≥ 2N(T(n)) − 1 by ev_j := ev_{j mod r_n}. This leaves
  (T4′)(a)–(c), δ_n and C_n unchanged, and the joint evaluation stays injective.
- **Edit 3 ✓** (§5). h¹_n is the duality value h⁰_θ(E_n^∨) + h⁰_θ(E′_n^∨).
- **Edit 4 ✓** (Cor 3.1 (iii)). The condition r_n n^a + (r_n/2) log r_n = o(n²) is right.
  - For a > 0, r_n = o(n^{2−a}) suffices. For a = 0 it reduces to (ii), and a = 1 agrees with (i).
- **Lemma W ✓.** The new "between #pairs and 2·#pairs" is true.
  - **bb's own correction:** bb's earlier precision was over-cautious, and the original sentence was exact. Count ρ and ρ̄
    separately. Then the rank is exactly the number of distinct non-real zeros with |Im ρ| ≤ T, because Re ĝ(ρ) and Im ĝ(ρ) are
    integrals against e^{βx}cos γx and e^{βx}sin γx, which are independent on any interval.
  - Optional: restore "rank = number of distinct zeros (ρ, ρ̄ counted separately)".

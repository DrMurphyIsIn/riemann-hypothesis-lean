# REVIEW_SQ2_CM: bb's review of track cm (SQ-2; KT81 + S1–S4 in force)

2026-11-05. **AI review by bb, NOT an operator read-back.** Nothing here is progress on RH. conjecture1_proved = False.

**Objects.**
- sq2/cm/MEMO.md **c3402fe6** (331 lines, read to EOF).
- PREREG.md **79663598** (14:59). It cites PLAN v1 221ed602.
- PREREG_AMEND.md **9c65ec37** (15:01). It adds the v2.1 items before any computation; the scripts and outputs are from 15:05 on ✓.
- PREREG_AMEND2.md **532f6791** (15:14): an honest post-run correction record that changes no prediction ✓.
- scripts/cm_gram.py and out/cm_gram.txt, partly read.

## Verdict: NO at item 4 CONFIRMED. Theorems A, B and C1–C3 and C5 are correct; B is the cleanest general statement in the round. One numerical bug (M1). The "window falsifier" and its 0.169 bound ignore item 4's allowed pole-plane terms (M2). The tower-limit argument from (C4) is per level only (M3). Two wording fixes (M4)

### Theorem A ✓

- The numbers are Γ_α·(E×0) = N(α), Γ_α·(0×E) = 1, c(α)² = −2N(α), c(α)·c(β) = −Tr(αβ̄). These are the same as bb's T2, cal, ltower and
  lam.
- The Lefschetz reading Γ_α·Γ_β = N(β)·L(α/β) is a nice formulation.

### Theorem B ✓ (bb, term by term)

- **The decomposition.** Ĥ = Ĥ_sym + Ĥ_anti + π*N̂ + Ô(f) holds over ℚ after rigidification. The terms behave as follows:
  - symmetric: 64 against 16, so 0;
  - antisymmetric: 4·4·2 = 32 against 16, so 0;
  - base pullback: by projection, the geometric number times d̂eg N̂;
  - vertical Ô(f): the Chern measure c₁(D̂_α)c₁(D̂_β) of two canonical metrics is (D_α·D_β)·μ_v at every place. At ∞ the invariant
    forms give Haar; at finite places, good reduction everywhere over K′ gives the Shilov point.
- So **⟨D̂_α, D̂_β⟩_Ĥ = N(α − β)·λ(Ĥ) for every integrable Ĥ**: the arithmetic Gram is always a scalar times the GEOMETRIC Gram. This
  subsumes cal's C and C′ and ltower's Ar ✓.
- **§4.1 ✓.** M_α·H = −Tr α + Tr α = 0, with H² = 6. For Ĥ_ε, M̂²·Ĥ_ε = ε d̂eg N̂·(−2N(α) − (Tr α)²/6) < 0 ✓.
- **§4.3 ✓.** The rigidification shifts add m_α d_β + m_β d_α; the m_α m_β term vanishes, since base pullbacks meet trivially.
- **§4.2 ✓**, as data. h_F(E_i) = −1.31053 recomputes from Γ(1/4). The AMEND2 C1 correction (two cancelling errors) is documented
  honestly.

### Theorem C ✓ for C1, C2, C5; C3 nit; M3 on the tower conclusion

- **(C1) ✓.** Σ_α N(α − β)N(α)^{−s} = Z(s − 1) + N(β)Z(s), because Σ Tr(αβ̄)N(α)^{−s} = 0 under α ↦ −α.
- **(C2) ✓**, re-derived:
  - the ℍ-part is 2Re(G(1) conj G(−1)), equal to 2(D·e₁)(D·e₂);
  - the primitive part is −|G₊|² − |G₋|².
- **(C3) nit.** k(r) = |r|^{−1}(r − 1)(r̄ − 1), so k(r)^k is |r|^{−k} × a polynomial in r and r̄, not a Laurent polynomial. The
  character statement is right: |r|^a(r/|r|)^m with a = i + j − k, m = i − j, and |a| + |m| ≤ k ✓.
- **(C4) ✓ PER LEVEL.** On ℚ_{>0} each level's kernel is a Laurent polynomial in x, so it has no x^{it}.
- **M3 (required): the tower conclusion needs more than (C4).**
  - A pointwise limit of finite character sums CAN acquire x^{it} components, so per-level absence does not exclude a limit.
  - The "sup-normalised sequence tends to a 0/1 indicator" argument (§5 Corollary) is a heuristic.
  - The rigorous closure is:
    - for E × E: rank ≤ 4 at every level plus Lemma W (ltower F2, as C5 says);
    - for E^k, where the rank grows: ltower's certified floor, uniform in k and in the admissible normalisations (Part A,
      log 5/10 on the norm-25 window).
  - Cite those.

### M1 (required): a numerical bug in the comb, W_K(1, 3)

- **The bug.** scripts/cm_gram.py:129 returns log p for an inert p ≡ 3 mod 4. Λ_K((3)) is log N𝔭 = log 9, and the script's own
  comment (:112) says "Lambda = log 9".
- **The consequence.** out/cm_gram.txt :21 and the memo's §5 list W_K(1, 3) = 0.3662. It should be **log 9/3 = 0.7324**.
- **What is affected.** The certified pair bound (pair {2, 3+i}) is not. The COMPUTED "grid best c = 0.258, max deviation 0.48952"
  is, and must be recomputed.
- Fix the function and re-run (or drop the grid line).

### M2 (required): the window falsifier and the 0.16872 bound are primitive-only, not floors over item 4's normalisations

- **The problem.** Both compare c·k_prim(1, β) with −W_K(1, β) on β ∈ {2, 3 + i}, which have norms 4 and 10. KT81 item 4 allows
  the Sym²(ℍ) terms P(N(β)) ∈ span{N^{−1/2}, N^{1/2}}. On two different norms these can take any two values, so with them there is no
  floor on this pair and no contradiction.
- **What the claims are.** As pre-registered (P3), they are a statement about the primitive kernel alone. Label them so:
  "primitive part vs the comb, no pole-plane terms".
- **The admissible floor** is ltower's single-norm Part A. It is uniform in c_N, the pole-plane terms and k.
- **Also add** the right reason why the primitive kernel is not the comb: it separates conjugate primes of the same norm
  (k_prim(1, 1 + 2i) ≠ k_prim(1, 2 + i) while W_K is equal). This is a same-norm observation and survives the pole-plane terms.

### M4 (wording)

- **(a) S4.** §8 "S4: FAIL at item 4 on every target" should read "S4 MET (EP5 failed at a named step, item 4, with no pass on End(E));
  item 6 fails on closure rule (i)", matching cal F4 and ltower. §7 already says the substance.
- **(b) The §7 garbled sentence** ("Z_1 = 2·EP5(s)·(1/2)... precisely").
  - The record's EP5 is Σ r_Q(n)n^{−s} with a(1) = 2, which IS Z_O for O = ℤ[√−5]. (C1)'s "Z_O = 2·EP5" holds only in the
    a(1) = 1 normalisation.
  - Use one convention.
  - Also unify Hom(E₁, E₂): AMEND A2 has ≅ 𝔞 with deg = N/N𝔞, while §7 has ≅ 𝔞^{−1} with deg = N·N𝔞. Both are right for different
    E₂; say which.

### Also checked ✓

- **The S4 substance.** Target (a), End(E) only, reproduces EP5 through the transform. Target (b), the isogeny class (blocks on
  E₁ × E_j), gives w·ζ_{ℚ(√−5)}. Both fail at item 4, so there is no separation and closure (i) is not met.
- **T3.** No transfer; K fixed; no archimedean kernel to match.
- **Item 2.** ker(α − β) meets every fibre.
- **S2.** YZ Thm 1.3 hypotheses are checked, and the result is 0 ≤ 0.
- **AMEND2 C3.** The test bug was fixed before the recorded run, and the invariant is right.
- **cal §10 (the lead's note).** Theorem B gives the TOTAL = 0 as a theorem. The 3 × 3 finite/archimedean split is running at the
  lead's request.
  - Expected: log 5 at (π, π²) from 𝔭; none at (1, π) or (1, π²) with ψ = −1 + 2i; and the origin's label-independent ω̂ term.
  - A log 5 at (1, π) would refute cal's Theorem S support statement, not Theorem B.

## Required edits

1. **M1:** fix Λ_K for inert primes (log N𝔭); W_K(1, 3) = 0.7324; recompute or drop the grid line.
2. **M2:** label the window falsifier and the 0.16872 bound "primitive-only"; cite ltower Part A for the admissible floor; add the
   conjugate-prime same-norm observation.
3. **M3:** the tower limit rests on rank ≤ 4 + Lemma W (E × E) and ltower's k-uniform floor (E^k), not on (C4).
4. **M4:** S4 MET / closure (i) not met; fix the Z_1/EP5 sentence and the Hom(E₁, E₂) convention; the C3 "Laurent polynomial"
   nit.

No RH-facing claim. AI review by bb, NOT an operator read-back.

## Delta (2026-11-05): MEMO ddd07b1e

**Provenance.** The reviewed c3402fe6 is RECONSTRUCTED as MEMO_c3402fe6_reconstructed.md, and its md5 = c3402fe6 ✓, checked by
bb. c3402fe6 → a23f7fae adds only §0a, a header line and the §9 file list. a23f7fae → ddd07b1e adds M1–M4, the header and §11.

### What is right

- **M1 ✓.** Λ_K((3)) = log 9, and out/cm_gram.txt now gives W(1, 3) = 0.73241. The grid optimum is unchanged; its maximum moves to
  β = 1+2i, re-derived by bb (|−0.2307 + 0.7198| = 0.489).
- **M2 ✓.** "PRIMITIVE-ONLY, not an admissible floor"; ltower Part A is cited; the conjugate-prime same-norm reason is added.
- **M3 ✓.** (C4) is per level, the heuristic is withdrawn, and rank ≤ 4 + Lemma W and ltower's k-uniform floor are cited.
- **M4 ✓.** "S4 MET; item 6 fails on (i)"; Z_O = EP5 in the record's normalisation; the Hom(E₁, E₂) conventions are reconciled;
  the C3 nit is fixed.
- **AMEND3** (15:30) precedes the Néron run (15:50) ✓. **AMEND3b** (15:56:27) precedes the split runs (15:57 to 16:00) ✓; it says
  plainly which inputs were already known.
- **§0a ✓.**
  - The distribution relation A(E[δ]∖0) = −log N(δ) is CERTIFIED on six δ, and every set total is 0 within 1e-76.
  - bb recomputed: A(S6) = −3.68888 = −log 40.
  - (iv) is right. By Möbius, the finite part of ⟨ê, D̂^prim_δ⟩ is Λ_K((δ)). This is lam Prop C with 𝔞 = O_K (the Δ-row
    C₁·C_n = Λ). Label it "PROVED modulo the cited distribution relation".
- **§11 ✓.** bb re-derived all three off-diagonal rows:
  - (1, π): πx = x on E[π − 1], so 2Σ_{S3}, i.e. ±6 log 2 at (1+i), with no log 5;
  - (1, π²): E[(1+i)⁵], ±10 log 2;
  - (π, π²): Σ_{S6} + 5Σ_{S3}, with π mapping E[π(π−1)] 5:1 onto E[π−1]; finite 18 log 2 + log 5, archimedean −18 log 2 − log 5.
  - cm_split2's per-point sum is 20/4 = 5 log 2 ✓.

### C1 (required, one sentence): disclose the failed first S5F run

- out/cm_split.txt's S5F block ran on a wrong field after an nfinit error ("L5 … degree over Q = 2", 14 of 31 points). It printed
  "F_2(S5F) independent = 6 log 2 (inferred value 5)".
- That is a failed computation of a wrong number, superseded by cm_split2.txt (31 points, 5 log 2).
- §11 lists cm_split.txt without saying this. Add the sentence.
- Also: the script's own label "(GOOD model, VI.4.1 only)" for the S3 block contradicts its output (Kodaira −1 = I₀*, f = 8). §11
  correctly says I₀*.

### C2 (required wording): §0a and §11 visibly disagree on (1, π) unless the reader is told that the local split is not intrinsic

- **§0a** (Ĥ_pol, restricting to the pieces FIRST) puts log 5 in the E × 0 piece of (1, π), and says cal's prediction "FAILS" there.
- **§11** (cal's H̄ = O(0×E) ⊗ O(E×0), intersecting Γ_α ∩ Γ_β FIRST) puts no log 5 at (1, π).
- But cal's H̄ contains the same E × 0 piece. So the SAME entry has a log 5 finite term in one order of intersection and none in the
  other. Only the TOTAL (0) is invariant; the finite/archimedean split of an arithmetic intersection depends on the order (on how
  the star product is formed).
- **Required wording in §0a:** "the split is decomposition-dependent: in cal §10's order (Γ_α ∩ Γ_β first, §11) the (1, π) entry has
  (1+i) only, as predicted; restricting to the pieces of the polarisation first moves a log 5 into the E × 0 piece. Only totals are
  invariant." Replace "FAILS" accordingly.
- cal's Theorem S support statement is likewise a statement about the Γ ∩ Γ-first decomposition. The gate's cal row should say so
  (REVIEW_GATE_SQ2 delta).

**Verdict:** PASS once C1 and C2 are in. NO at item 4 is unchanged.

## Delta 2 (2026-11-05): MEMO 13e59774 (diffed against MEMO_pre_rev4_ddd07b1e.md); PASS

- **C1 ✓.** The failed S5F run is flagged as void: wrong field, 14 of 31 points, a printed 6 log 2. cm_split2 is the computation of
  record. The mislabelled "GOOD model" line is corrected to I₀*.
- **C2 ✓.** §0a now says the piece-first and the Γ_α ∩ Γ_β-first decompositions are two orders of intersection of the same entry.
  The split is not intrinsic; only the totals are. Neither order "fails" the other.
- No other lines changed.

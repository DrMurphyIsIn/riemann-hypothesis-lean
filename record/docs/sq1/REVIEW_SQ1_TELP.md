# REVIEW_SQ1_TELP: bb's review of track telp (SQ-1; the kernel-checked baseline negative)

2026-11-05. **AI review by bb, NOT an operator read-back.** Nothing here is progress on RH. conjecture1_proved = False.

**Objects.**
- sq1/telp/MEMO.md **77fb2a69** (286 lines, read to EOF).
- PREREG.md **759a5e83** (11:19, before the memo at 11:45).
- kr_sq1/SQ1Telp/Bridge.lean **0cd0a928** (read in full).
- Instance.lean **52f58abf** (read: hker and the theorem).
- RG.lean **af5fbe0f** (= the emitted out/lean/SQ1TelpRG.lean).

## Verdict: PASS. `SQ1Telp.habiro_w12_box_negative` is KERNEL-CHECKED as stated; the seam statement is honest and complete up to one clarification (S1)

### The bridge lemma `neg_form_of_box` ✓ (bb, line by line)

- **Hypotheses.**
  - (hθ) S·ρ·n ≤ θ.
  - (hker) Σ(−M_ij)c_ic_j − θ·Σc_i² > 0, over ℚ, cast to ℝ by `exact_mod_cast`.
  - (hA) |A_ij − M_ij/S| ≤ ρ.
- **Proof.**
  - hsplit: A = M/S + (A − M/S).
  - hM: the midpoint part is −X/S.
  - hE: the error part ≤ ρ(Σ|c_i|)², entrywise via |·| and `sum_mul_sum`.
  - hCS: (Σ|c_i|)² ≤ n·Q (Mathlib `sq_sum_le_card_mul_sum_sq`).
  - hXS: ρnQ < X/S, from X > θQ ≥ SρnQ.
  - Conclusion: −X/S + ρnQ < 0 ✓.
- **Degenerate case.** c = 0 would make hker false (0 > 0), so it cannot occur.
- **Instance.** `hker` is DERIVED from the emitted `SQ1TelpRG.habiro_w12_s004_negative_witness` (simp to Fin-12 sums, then
  `linarith [h.1]`). The Telperion certificate is load-bearing, not decorative ✓. The constants check: θ = 7 ≥ 10¹²·(501/10¹⁵)·12
  = 6.012 ✓.

### The seam (the lead's question) ✓, with S1

- **The kernel's content.** "Every real 12×12 matrix within ρ = 501/10¹⁵ of Mint/10¹² has vᵀAv < 0." That is a statement about a
  rational box, and it is fully kernel-checked: the standard three axioms, a non-empty 62 MB export, nanoda rc 0, and two
  must-rejects (below).
- **What puts the actual object in the box: the Arb ball.**
  - Every entry was checked exactly on its decimal endpoints against [Mint/S ± ρ] (ball domain, §7).
  - The enclosure's integrals, tails and the [0, δ] second-order piece have explicit two-sided bounds (§2.2).
  - This is CERTIFIED, not kernel-checked, as the memo says ✓.
- **S1 (clarification).** The seam has a second, non-numerical part. The object is the record's W2 §4.2 Habiro Gram, transcribed
  from w2_2_harness_witt.py:81–170 (CITED-RECORD), and t2 shows the Arb midpoints equal the record's own float code to 2.1e-16.
  So the theorem is about the record's DEFINITION of that Gram, as coded (prime side with r(m) = φ(m)/m grafted onto Weil's
  archimedean term and poles). Say so in the seam sentence: "seam = (i) the Arb enclosure of (ii) the record's formula; (ii)
  matches the record's code to 2.1e-16". That is all it is, and it is exactly what a baseline must be.
- **Not kernel-checked.** "λ_min(M, G) < 0" is not itself kernel-checked. The kernel shows vᵀMv < 0, which already proves that M is
  not PSD. The generalised eigenproblem with G is used only to find v. Fine as labelled.

### Controls ✓

- **nanoda must-reject.** It planted the certificate's own unique literal 22941627140 (|Mint[0][1]|, which occurs once) as the
  ABSENT 22941627141, giving rc 101 with a def_eq panic at tc.rs:981. That is the type checker, per the planted-digit rule.
- **Lean-source control.** The tampered statement (M₀₀ + 0.2) is kernel-PROVED FALSE (`¬ …` by `norm_num`), not merely "fails to
  build", and the emitter refuses it. That is stronger than a build failure ✓.
- **Hygiene.** No `native_decide`, no sorry, and the axioms of all six declarations are the standard three.

### Scope (§5) ✓, as ESTIMATE

The split into (A) finite-subspace PSD (cheap, says nothing about the window) and (B) full window floor (Y1's design; months of
new Lean) is the right distinction. The hand-off (test any repaired Gram on THIS v first) is a good yardstick for track habiro.

### Minor

- The K = 24 probe (λ_min −0.334091, witness certified, Lean elaboration measured) is compiled but not exported or replayed by
  nanoda. Label it "Lean-elaborated; second kernel not run" if cited.
- §1 reads PLAN at 1dad7f4f (v1). Harmless for a baseline track with no KT verdict.

No RH-facing claim. AI review by bb, NOT an operator read-back.

## Delta (2026-11-05): MEMO 2c5a37e2 (diffed against MEMO_pre_S1.md = 77fb2a69); PASS, wording only

- **S1 ✓.** The seam now has two parts in §0.1 and §4: (i) the Arb enclosure of (ii) the record's W2 §4.2 formula as coded
  (t2: 2.1e-16).
  - "vᵀAv < 0 on the box is the whole claim; λ_min = −0.2243 COMPUTED, only to find v" ✓.
- **K = 24 probe ✓.** It is labelled "Lean-elaborated only (no nanoda, no export, no must-reject, no bridge instance)" in the
  text and in both file rows.
- **Revision note ✓.** It is present, with the pre-edit md5.
- No other lines changed.

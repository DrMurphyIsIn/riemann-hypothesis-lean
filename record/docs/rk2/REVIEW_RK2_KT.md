# REVIEW_RK2_KT: bb's check of the RK-2 plan and KT-RK2 (DRAFT)

2026-11-06. **AI review by bb, NOT an operator read-back.** Nothing here is progress on RH. conjecture1_proved = False.

**Object.** rk2/PLAN.md **ca9eb861** (126 lines, read to EOF).

Sources checked:
- dq1/W1/W1C_memo.md c810a8ca (:10, :15, :50, :88–89);
- rk1/MEMO.md (the margins table, near :405);
- CORE v18.4 (:30, :63, :64).

The asymptotics below are bb's own **HEURISTIC** estimates, offered to shape the PREREG. They are not derivations.

## Verdict: the plan is FIT once three edits to KT-RK2 are made (K-1 to K-3). Answers to the lead's three questions are below

### Q1. Is "both ~ log log|D|" plausible enough to pre-register? Yes for the ORDER, and it must be split by η

Convention: as in W1C, L is the half-support of g, and the form is evaluated on h = g∗g̃, so h lives on (−2L, 2L).

- **Certification (prime side, trivial; HEURISTIC).**
  - The conductor term gives +log(|D|/π)·‖g‖².
  - The pole pair gives ≥ −(sinh L/(½) − 2L)·‖g‖² ≈ −e^L‖g‖².
  - The primes give ≤ Σ_{n ≤ e^{2L}} 2Λ(n)/√n · ‖g‖² ≈ 4e^L‖g‖².
  - So R_K ≥ 0 while about 5e^L ≲ log|D|, and **L_cert ≈ log log|D| − log 5 + o(1)**. That is coefficient 1 in this convention. The
    plan's "e^L ≲ c log|D|" agrees.
- **Detection (zero side, W1C-type; HEURISTIC).**
  - The pair β, 1 − β with β = ½ + η contributes 2ĝ(iη)ĝ(−iη). Over unit g on (−L, L) this reaches −(sinh(2ηL)/η − 2L), about
    −e^{2ηL}/η.
  - That must beat the on-line mass, which is about log|D|·‖g‖² (density log|D|/2π, by Plancherel, after a smooth cutoff).
  - So **L_det ≈ (1/2η)·log log|D| + O_η(1)**. This matches W1C's ηL_iso = ½ log log γ₀ + 0.77 with γ₀ → |D|.
  - At height 0 the zero side has no pole term. The pole sits on the prime side and nearly equals the zero pair when β → 1.
- **Consequence.**
  - **The leading coefficients are 1 vs 1/(2η). They agree only as η → ½ (β → 1).**
  - For β ≤ 1 − δ₀ the gap grows like (1/(2η) − 1)·log log|D|. Early stop (b) is then the expected outcome and is cheap to prove.
  - Only in the Siegel regime (1 − β = δ ≍ 1/log|D|) does A2 become an O(1) race of constants, as the plan says. bb's crude
    constants give a gap of about log 2.5 in favour of detection. An overlap there would be an EFFECTIVE exclusion of exceptional zeros,
    far beyond the state of the art, so it must be treated as a presumptive error (item 6).
- **Pre-register it as:**
  - (A2a) the coefficient comparison as a function of η (prediction: 1 < 1/(2η) for every η < ½);
  - (A2b) the O(1) comparison in the Siegel regime, with both constants explicit (prediction: gap > 0);
  - the window convention, fixed explicitly. A factor 2 hides between "support of h" and "half-support of g".
- **Nit.** Quote W1C at source: "ηL ≥ max{2, ½ log(4.69·log(γ₀/2π) + 33)}". The plan has 4.7 and 33.1.

### Q2. Does item 3 capture the circularity? Not yet; make it operational (K-1)

"Not equivalent to the conclusion" is too weak and not checkable. bb proposes three clauses:

- **(3a) Length.** At the lengths in play, x ≤ e^{2L} ≈ (log|D|)^{O(1)}, no unconditional sub-trivial bound on Σ_{p≤x} χ_D(p)w(p) uniform in
  D is known.
  - Burgess needs x ≥ |D|^{1/4+ε} and sums over integers, not primes.
  - Prime-sum cancellation is zero-free-region information, which in the Siegel regime IS the conclusion.
  - So any input beyond |χ_D(p)| ≤ 1 and exact identities must be an unconditional theorem valid at that length, read at source.
    Otherwise it FAILS.
- **(3b) Realisability (the checkable form).**
  - By CRT and quadratic reciprocity, every pattern (χ_D(p))_{p≤P} ∈ {−1, 0, 1} is realised by fundamental discriminants with
    |D| ≤ e^{(1+o(1))P}.
  - So for primes p ≲ log|D| (that is, n ≤ e^L), the D-uniform law must hold for every pattern, including the Siegel pattern
    χ_D(p) = −1.
  - This makes the trivial bound sharp on that range, which is a concrete lemma for early stop (a).
  - The exact "pattern-min" law is a finite optimisation for small L and can be CERTIFIED.
- **(3c) Euler product.** The input |Λ_K| ≤ 2Λ uses the Euler product. Fine, but it must be named as the step that separates ζ_K from
  the counterfeits (Q3).

### Q3. Is the planted-zero counterfeit well defined? Only once it is specified (K-2)

"A synthetic L-function with FE and a planted real zero" is underdetermined: a rational factor can plant a zero and break the
growth and zero-count inputs, which makes the test vacuous. bb proposes the Epstein family at the ζ_K level:
- **The object.**
  - F_t = (1−t)ζ_{Q₁} + tζ_{Q₂}, with Q₁, Q₂ reduced forms of the same discriminant D (h ≥ 2).
  - It has ζ_K's Γ_ℂ, conductor |D| and root number 1, and the same simple pole (every form of discriminant D has the same residue
    at s = 1). Its coefficients are real, and ≥ 0 for t ∈ [0, 1].
  - F_t(β) is affine in t, so a real zero is planted at any β with ζ_{Q₁}(β) ≠ ζ_{Q₂}(β). It must be certified by an Arb sign
    change.
- **Natural instances.**
  - A single-form Epstein zeta x² + ky² with large k has a real zero in (½, 1), near 1. Bateman–Grosswald 1964, threshold
    k > 7.0067: **FROM MEMORY, read at source**.
  - EP5 is the k = 5 member. It is below that threshold, and its off-line zeros are not real.
- **Why the ζ_K level.** There is no degree-1 family with χ_D's functional equation and a free parameter: the real primitive character
  of conductor |D| is unique, and Davenport–Heilbronn combinations have κ fixed by the FE.
- **What it calibrates.**
  1. **Detection** uses only the FE, the zero count and the far-field hypotheses, all of which F_t shares. So L_det MUST fire on it
     (a positive control).
  2. **Certification** must REFUSE it at the input |Λ_F| ≤ 2Λ: −F′/F has no Euler-product bound. If the certification law
     "certifies" F_t past L_det, it has used no Euler-product information. That is closure rule (i)/(iv), and the test failing by
     success that 6′(b) asks for.

### Required edits to KT-RK2

- **K-1 (item 3).** Replace it with (3a) to (3c) above.
- **K-2 (item 5).** Specify the counterfeit as above (F_t and/or x² + ky²). State both roles: it must fire detection at L_det, and it
  must be refused by certification at the Euler-product input.
- **K-3 (item 4, the far field).** W1C Theorem A is (Iso)-conditional (all other zeros on the line). Theorem A′ assumes the other
  off-line zeros have displacement ≤ η, are ≥ 1 away in height, and have S_far ≤ (0.228 − 16η²/γ₀²)/(16.01η²). W1C-B1, "S_far needs
  an explicit zero-density theorem", is still open (memo :89).
  - These are hypotheses on unknown zeros, not a zero COUNT. At height 0 the "≥ 1 away" clause is not free: Deuring–Heilbronn
    repulsion may supply part of it, but only if cited at source.
  - Item 4 must read: detection is unconditional in the other zeros, OR its hypotheses are written into item 0. In that case a
    resulting exclusion is CONDITIONAL and is scored as such, never as a two-scale exclusion.

### Checked ✓ and nits

- **§0.**
  - The margins match rk1/MEMO.md: 8.9e−8 < 4.6e−6 < 6.7e−2, 2.6e−1 at L = 1.0. Note that RK-1 HAS now reported (MEMO.md 12:04);
    bb's review of it is next.
  - The CORE anchors exist (:30 CI, :63 DH, :64 Two scales). Anchor them by item name in the PREREG, as the CORE-anchor rule asks.
- **§3.** "One joint Schur bound" and the EP5 / L* = 1.493945 soundness control ✓. The trivial uniform bound is joint
  (|Λ_K| ≤ 2Λ), which is consistent with it.
- **Items 2 and 6 and the early stops ✓.** Add to item 6: any overlap claim must show that its certification step does NOT apply to the
  F_t counterfeit.
- **Disk.** Free is 47.4 GB now (65.1 after the 11-06 sweep). C's Lean phase must estimate first; the floor is 40 GB.

AI review by bb, NOT an operator read-back. Nothing leaves the team without the user's word.

## Delta (2026-11-06): PLAN v1.1 c3265e2e and the current PLAN 56fe8890 (status header only); kept copy PLAN_v1_ca9eb861.md verified; PASS

- **Q1 ✓.** The η split is quoted as bb HEURISTIC, with the window convention (half-support of g) in §0. A2 is pre-registered as A2a
  (coefficients against η) and A2b (Siegel-regime constants).
- **K-1 ✓.** (3a) length, (3b) CRT realisability including the Siegel pattern, (3c) the Euler-product step named.
- **K-2 ✓.** The F_t Epstein counterfeit, or x² + ky² (FROM MEMORY until read), with both roles: detection must fire, and
  certification must refuse at |Λ| ≤ 2Λ.
- **K-3 ✓.** The far field is PROVED at height 0, OR written into item 0 and scored CONDITIONAL. W1C-B1 is named.
- **The current PLAN** differs from v1.1 only in the status (KT IN FORCE, user-approved 2026-11-06; A0 runs; B and C wait for RK-1,
  which is now reviewed: REVIEW_RK1 5c85672a) ✓.
- **Nit, still open.** §0 :21–22 still quotes W1C as "4.7 log(γ₀/2π) + 33.1". Item 4 says it is quoted verbatim (4.69, 33), but §0
  is the text the A0 agent reads, so fix it there too.
- **Optional (from the first pass, not applied).** Item 6: any overlap claim must show that its certification step does NOT apply
  to F_t. It is largely covered by K-2's "refuse at the Euler-product input".
- rk2/RULES.md (13:27) was not part of this review.

AI review by bb, NOT an operator read-back.

## Correction by bb (2026-11-06): the W1C-constants nit is RETRACTED; PLAN 7dba0289 (pre-edit PLAN_56fe8890.md) checked

- bb's nit "quote W1C verbatim (4.69, 33)" (first pass Q1, and the delta's open nit) was **wrong**. bb's own REVIEW_W1C
  (dq1/REVIEW_W1C.md aee8db6e :37–44) found that the memo's 4.69 is BELOW the true coefficient 4.69057, and REQUIRED the
  outward-rounded statement **ηL ≥ max{2, ½ log(4.7 log(γ₀/2π) + 33.1)}**. The plan's original 4.7 and 33.1 were that corrected
  form. bb missed this in the first pass.
- PLAN 7dba0289 now quotes the memo verbatim and names bb's outward-rounded fix, which is acceptable.
- It should say which form A0 uses: **the valid statement is the outward-rounded 4.7 / 33.1**, and 4.69 / 33 is only the memo's
  printed text. Please relay that to rk2-A0.
- Nothing else changes. KT-RK2's delta stays PASS.

AI review by bb, NOT an operator read-back.

## Correction by bb (2026-11-06, after REVIEW_RK2_B): the Bateman–Grosswald suggestion in K-2 was wrong

K-2 suggested "x² + ky² with k > 7.0067 (Bateman–Grosswald, FROM MEMORY)" as natural real-zero counterfeits. Track B's certified scan
refutes it as stated:
- x² + 13y² (Im τ = 3.61) has NO real zero in (½, 1);
- real zeros appear only for Im τ ≳ 7.6 (D = −232: x² + 58y², and beyond), i.e. k ≳ 58 for x² + ky².

The memory was wrong, or misapplied (the threshold is plausibly on Im τ, not on k). It was labelled FROM MEMORY and never load-bearing.
The F_t family and B's certified real-zero pairs (D = −232, −235, −403, −427) supersede it.

AI review by bb, NOT an operator read-back.

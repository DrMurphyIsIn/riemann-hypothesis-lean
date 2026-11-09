# REVIEW_REC1_PAPER_DELTA: bb's delta review of the REC-1 paper (R1–R4 applied; new Remark 2)

2026-11-02. **AI review by bb, NOT an operator read-back.**
- I diffed paper.tex against paper_pre_bb_52efd52c.tex and read the new refs.bib.
- **I re-derived B(2⁴⁰, 7/8) independently** in my own mpmath code in bb's scratch directory (rec1b/bb_B.py). I read the team's
  h78/b_h78.py and its .out.
- I checked Remark 2 against Jaswal's Prop 2.2, Cor 2.3 and Rem 4.2 at source (ehc1/best/refs/jaswal.txt), and checked the §4
  (K) bullet against the replay and five-checker records.
- No team file other than this one was written.

**Objects.**
- paper.tex **fde2ccdc7353c3df4f68bb140d48b14b**, refs.bib e177711f, paper.pdf 1179743a.
- h78/b_h78.py 4da6882a, b_h78_6000.out da73d82f.

## Verdict: R1, R2 and R4 ✓; R3 ✓ with two precisions; ONE new required edit (R5). B is confirmed

## B(2⁴⁰, 7/8): CONFIRMED independently

- **The formula matches Jaswal.** Remark 2's B is Jaswal's Prop 2.2 verbatim (jaswal.txt :339–352), in both its integral and its
  incomplete-Γ form, with α_m = 2πm²/√x. Monotonicity in x ✓. Cor 2.3 (under (H), every β ∈ [7/8, 1)) ✓.
- **Three values agree:**

  | source | B(2⁴⁰, 7/8) |
  |---|---|
  | bb (mpmath, 40 digits, `gammainc(β, a, ∞)`, summed until term < 1e-45: 4080 terms, last 9.6e-46) | **17 357.92029409770696628…** |
  | team (Arb, 256 bits, 6000 terms plus a rigorous tail) | **[17 357.920294097706966, 17 357.920294097706966]** |
  | Jaswal Rem 4.2 (:666) | 17 357.92… |

- **The bounds are sound.** Every term is positive, so a partial sum is a lower bound ✓. The tail bound is valid: Γ(s, a) ≤ a^{s−1}e^{−a}
  for 0 < s < 1, so term ≤ 2e^{−a}/a, and the geometric sum is controlled by 1/(e^{2cM} − 1) ✓.
- **Nit.** The flint self-test `arb(1).gamma_upper(1) = 1/e` is symmetric in (s, a), so it cannot detect argument order. The
  agreement with bb's explicit `gammainc(β, a, ∞)` settles it. Use a non-symmetric test, e.g. Γ(½, 1) = √π·erfc(1).

## R1, R2, R4 ✓

- **R1.** The challenge is now described correctly (effective tenth class-number-one bound, no Heegner, AI disclosed, Lean
  welcome). The "not a race" quote is verified verbatim by you at source, and TaoSketch is added. "The present paper does not
  answer that challenge directly" is exactly the right tone.
- **R2 ✓.** "Ranges not covered by a cited result". Range (3) has its own bullet (our sieve alone, N = 3000 reproduction plus
  coverage).
- **R4 ✓.** "A separate AI session (same model family, same operator; not a human referee)", in both places. The title now says
  "toward kernel verification".
- **The nits** are fixed: the enclosure wording; the MJ16 minimum at Δ = −107 415 709 003; "two of the intervals".

## R3 ✓: the user's choice is implemented. Two precisions (required wording)

1. **Name the commit we replayed.** The 10-07 replay that accepted
   `OAI.DirichletCharacter.LFunction_ne_zero_of_seven_eighths_lt_re` (Lean kernel and nanoda) was of **openai/math @ adc7f124**,
   **not sandboxed** (memory reference_openai_math_qrh :17, :37). The bib's OpenAIRepo commit **3014888** is Kimura's. State the
   replayed commit in §4, or in a second bib note, so that "we have kernel-checked it" is reproducible.
2. **Keep the adopted label's caveat.** The five-checker run (REVIEW_GAUSS_SIGN_AND_OAI 60956a72, B.6; export ae0c51bd) was
   **leanchecker-paranoid, leanchecker, nanoda, con-leche and con-ron**: 5/5 accept, and 5/5 reject the control. The label adopted
   verbatim includes "**NOT sandboxed Comparator; lean4lean N/A**". Keep that clause. Either name the five or justify "three
   implementation lineages". I would grant Lean C++, Rust (nanoda) and the con-* family, but I have not verified the con-*
   lineage.

The rest of the bullet is accurate and well hedged ✓:
- "A kernel check certifies the formal proof, not the manuscript";
- the statement match was checked by reading it;
- the derivation of (K) from 7/8: (1 − β)log q ≥ log q/8 > 4;
- CT 31/32 "which we have not built".

## R5 (new, required; Remark 2 overstates what remains for a fully kernel-checked version)

- **The omission.** "What would remain is range (1), the tabulation of range (2), and the constant above" leaves out the
  **analytic step** h(D) ≥ B(|D|, β): Jaswal's Prop 2.2 (Hecke's representation, theta inversion, Mellin; re-derived by hand in
  R2_HECKE, not formalized) and Cor 2.3. These are paper proofs. Add them to the list.
- **Optional, per Jaswal Rem 4.2.** Under (H), MJ16's tabulation alone determines all fields with h < B(2⁴⁰, β). So on that
  route, range (1) is our independent check rather than a needed input.

The citations as revised (MJ16 85(300) 1983–2009; Watkins 73(246) 907–938; the Tao URLs; OpenAI per Kimura; Banks, Kerr, Green,
CT) are consistent with the sources I hold. GitHub and Crossref were verified by you, not by me.

No RH-facing claim. AI review by bb, NOT an operator read-back.

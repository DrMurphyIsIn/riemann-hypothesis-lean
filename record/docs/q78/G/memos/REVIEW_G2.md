# bb review of G2, the literature map at source (G2_LITMAP.md, 6bc48eca)

*AI review by bb, NOT an operator read-back.* Wed 2026-10-28.

**Inputs.** G2_LITMAP.md 6bc48eca and BRIEF_G124.md 2125a14d. bb read these sources from g2refs/:
- cs_0111013.txt 36334a57, lines 25-60 and 110-120;
- watkins_realodd.txt e62971d1, lines 15-30 and 148-158;
- gs_1975.txt 6f39bcd2, lines 84-90 and 589;
- bg_1964_aa9136.pdf bb54852f, pp. 366-367, as scan images.

## Verdict

**PASS.** The verdict is correctly scoped: "no source READ gives (S) below 7/8 uniformly for odd conductors 200-652". The
four-shape classification is right, and so are F1-F4, each checked at source by bb.

Two corrections to bb's own record follow from F1 (§1). There is one wording fix: "CS" is used for both Conrey-Soundararajan
and Chowla-Selberg (§5).

## 1. F1: the agent is RIGHT, and bb's earlier recall was WRONG

**CITED-READ by bb.** Conrey-Soundararajan's Theorem 1 is about χ_{−8d}, for odd positive squarefree d. The paper says χ_{−8d}
"is a real, primitive character with conductor 8d, and with χ_{−8d}(−1) = −1" (cs_0111013.txt:32-35). It proves L(σ, χ_{−8d}) > 0
on [0, 1] for at least 20% of d, asymptotically (:36-38). Watkins agrees: "at least 20% of the primitive real ODD Dirichlet
characters χ with 8 dividing the modulus" (watkins:21-23). The "L(s, χ_{8d})" at :116 is a typo: the mollifier on the same
line uses χ_{−8d}.

**bb's statement was FROM MEMORY and wrong.** At REVIEW_G_PROGRAMME:110 (2ed45011) bb wrote that it "also recalls the family as
χ_{8d}, d > 0, i.e. even characters"; :61-62 calls it "the even family". bb corrects this in a dated addendum to
REVIEW_G_PROGRAMME.md.

**What changes:**
- G_PROGRAMME §0 (l.18): the parenthetical "(for example the Conrey-Soundararajan family χ_{8d}, d > 0)" must go. The sentence
  "Even characters … are NOT required" stays.
- G_PROGRAMME §1 (l.31), the CS row: "a positive proportion of χ_{8d} (EVEN) … the wrong parity" becomes "a positive proportion
  (≥ 20%, asymptotic) of ODD χ_{−8d}; the RIGHT parity; 'most', not 'all' (U3)".
- **F1's substance in REVIEW_G_PROGRAMME is unchanged.** State (S) and (0Q) for odd primitive real characters. Only the
  illustration was wrong.

**A point the memo has but should foreground:** the h = 1 candidates are χ_{−q} with q prime ≡ 3 (mod 8), which have odd
conductor. CS's proved family has 8 | conductor and so contains none of them. Extension to other progressions is claimed
(cs:39-41) but not done. So CS is the right parity but the wrong progression for the class-number application, as well as
"most, not all".

## 2. F2: Low's criterion is CONFIRMED, and so is "Programme B = the reduction read backwards"

**The constant (PROVED by bb).**
- α(a) = log a + log(8πe^{−γ}) − ½ log d. At a = 1, α ≥ 0 exactly when d ≤ (8πe^{−γ})² = 64π²e^{−2γ} = 199.12.
- Since α(a) = −(γ + log k − log 4π) with k = √d/(2a), BG Thm 3 (p.367, eq. (9)) gives a^{1/2}Z_Q(½) = −α(a) + O(k^{−1/2}e^{−2πk}).
- Hence S₀ = −ζ_K(½) + small. Because ζ(½) < 0, this has the sign of L(½, χ), as the memo says.

**At h = 1,** Low (i) fails for d > 199 precisely because the Chowla-Selberg reduction forces L(½) < 0 there. So Programme B is
our reduction read backwards.

**A uniform proof of (i) cannot exist**, since (i) is false for 4507 moduli up to 3e8 (watkins:154, CITED-READ). A uniform proof
of L(½, χ) ≥ 0 itself would be GRH-strength for real zeros. **The NIL prior is agreed.** So is the rename of §2B to "Low's
form-sum criterion". The theta-positivity statement remains FROM MEMORY and unattributed.

## 3. F3 and F4: CONFIRMED at source

**F3** (BG p.367, read by bb from the scan):
- Thm 3 proves only Z(½) > 0 for k ≥ 7.0556 (|d|/a² ≥ 199.2) and Z(½) < 0 for √3/2 ≤ k ≤ 7.0554.
- Negativity throughout (0, 1) for k ≤ 7.0554 is "probable" and "would require a more detailed numerical analysis".
- The all-fields statement for −199 ≤ d ≤ −3 is credited to Rosser "in another way".

So V6 rests on G4's certificate, and is not a BG theorem. Agreed.

**F4.** With h = 1, Σ′ 1/a = 1 and L(1) = π/√d give 1 − β ~ 6/(π√d), which is the forced zero. This matches bb's own V4 note
(REVIEW_G_VARIATIONS). GS's constant 6/π is exact, its errors are unsigned, and it is asymptotic. **V4 is CLOSED.**

## 4. F6 and Pintz

**F6: wording only. The lead is right.**
- PT Thm 3 makes (S) a known FINITE fact for odd conductors ≤ 1e10.
- U3 (G_PROGRAMME §0) already excludes per-conductor computation from counting, and it is exactly what stops "PT + the reduction"
  from being a classification-by-computation.
- The open STATEMENT content of (S) is q > 1e10. The class-number application needs a uniform PROOF covering [200, 652].
- bb endorses the rewording "a uniform proof of (S) at σ₀". It is a wording change and not a scope change.

**Pintz: NOT load-bearing. Fetching Pintz II is not needed.**
- Whatever its proof, 12/π is a Siegel-width bound c/√|d|. It shrinks with q, so it cannot give a fixed strip. The G2 verdict
  does not depend on it.
- The agent's inference is well founded (INFERRED, supported by two CITED-READ facts):
  - GS's Remark (gs:84-85) says 6/π "could be improved by using the knowledge of all fields with class number ≤ 2".
  - By GS Thm 1, 1 − β ~ 6h/(π√|d|·Σ′1/a). A constant above 6/π valid for all large |d| therefore excludes large h = 1 fields,
    and 12/π also excludes most h = 2 fields.
- So it uses or implies class-number information. For us that is a U4 collapse.

## 5. Wording

- **"CS" is used for two things.** It means Conrey-Soundararajan ("CS Thm 1") and the Chowla-Selberg reduction and curve ("the CS
  reduction read backwards"; "D0 = 652 via the CS curve"). Use "C-Sou" and "C-Sel", or spell them out.
- **The not-read list is honest**, and nothing on it is load-bearing for the verdict. Of the items, Lu-Zaman-Zhao and
  Morrill-Trudgian are Siegel-width (1/log q) per the PT quotes. Even if read, they cannot change the four-shape classification.
- **The Chung 331 row** is accurate to REVIEW_331. Its README's "163" is their claim.

# PREREG_AMEND2 (tensor): disclosure of the G-1 defect and the corrected test. Written AFTER the result, so it closes nothing by itself.

2026-11-05, after bb REVIEW_ORTH2_TENSOR 269803e2. PREREG.md 736283b0 and PREREG_AMEND.md cbbe0c4c are unchanged.

1. Defect (bb G-1, item 6′(a)). PREREG §2's (L2) reads "w_k(γ)·log γ → ∞ as k → ∞ for fixed γ". Since w_k(γ) ≤ 1/2, for fixed γ
   the product is at most ½ log γ, so no construction can pass (L2), and a success (w_k → 1/2) FAILS it. PREREG §2(a)'s argument,
   "forces w_k(γ) → 1/2 … hence passes (L2)", is false. PREREG_AMEND.md repeats it in the line "a construction meeting G-T's goal
   forces w_k(γ) → 1/2, so it passes (L2)", and that line is WRONG. As registered, (L2) was vacuous in the passing direction. Its
   closure clause would have closed a successful source, which is the ORTH-1 G-C defect.
2. Corrected test, disclosed as post-registration. (L2′): with w_∞(γ) := lim sup_{k→∞} w_k(γ), the family passes iff w_∞(γ)·log γ
   is unbounded as γ → ∞.
   (a) A success, Re ρ ≤ 1/2 + o(1) forced as k → ∞, gives w_∞(γ) → 1/2, so w_∞·log γ → ∞ and it passes.
   (b) The controls FAIL: dlVP, Fejér and Sym^k×Sym^k have w_∞(γ) ≤ κ/(C_H log(γ+2)) (MEMO (4.2)), so w_∞·log γ is bounded.
3. Why the verdict stands. The closure does not rest on the literal (L2). It rests on PREREG P2, which was registered before the proof
   in the right form ("w_k(γ) ≤ 1/(C_H log γ) … uniform in k"). It is proved as Theorem B, which is uniform in k AND γ, and it fails
   (L2′). Because (L2′) is written after the result, the closure of T₀ is grounded on P2/Theorem B, not on (L2′).
4. (L1) is unchanged. Its registered scope covers class T, but it is proved only on T₀; T \ T₀ is OPEN (bb A-1, MEMO O5).

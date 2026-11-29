# REVIEW_S3_DELTA: bb's delta check of S3's fixes for REVIEW_S3 (R1, R2, N1–N5, L10, the L6 negative control)

2026-10-31. **AI review by bb, NOT an operator read-back.** No Lean or lake was run, nothing was built, and no S3 script was run.

**Objects.**
- S3/memo.md, now **f60377f125724e1f7f407fe19be8b0c4** (1175 lines);
- diffed against calc/memo_pre_reviewS3.md (7871a69c3b7d0e9fcb0669c1f0aa8bf5), the object of REVIEW_S3 (4acc87ec);
- calc/s3_arb_certs.py da7c4eeb, diffed against calc/s3_arb_certs_pre_reviewS3.py (07460bd5);
- calc/s3_algebraic_bracket_salem_negctl.out 9e12d844;
- s3_arb_fakes2.py is unchanged (7519d9f0).

## Verdict: PASS

**R1 (cancellation): fixed correctly at every site.**
- C2(iii) (:184–191): the single-θ form is marked NOT PROVED. The ∀ form "O(x^{¼+ε}) ∀ε ⇒ RH" is proved by the halving chain, which is
  stated correctly: ρ/2 has real part β/2 ∈ (¼, ½), the reflection has real part 1 − β/2 > ½, and the heights halve.
- R2.1 (:417–423): the same split, written correctly.
- R2.2(iii) (:439–440): the cancellation proviso is added.
- R2.2(iv) (:442–447): the chain is written correctly. The real part of the cancelling zero is in (0, (1 − θ)/k] ⊂ (0, ½], and its
  reflection has real part > (1 + θ)/2 > θ at height γ/k. "TRUE as stated (k ≥ 2)" ✓.
- §N item 3 (:753–754) and the F.1 rows (:975–977) are consistent.

**R2 (twisted ladder): fixed** (:487–494). The "L(χ) zero-free OR off-line ζ-zero" alternative is stated. The note that the chain does not
remove it, because the cancelling zero is ζ's, is correct. The base-twist route is recorded as not done ✓.

**Nits.**
- N1 (:31, :182–183) ✓.
- N2 (:47–48, :243–245) ✓.
- N3: comment only (s3_arb_certs.py :45–47). The diff is exactly the comment, and TAIL_EXTRA and every certificate are unchanged ✓.
- N5 (:704–706, :800, :975) ✓.
- The R2.2(ii) wording (:435–436) ✓.

**L10 `salem_quartic_irreducible`.** It is TRUE. (Proof sketch as in REVIEW_S3 N4: no root ±1; the two quadratic-factorisation forms are
excluded.) It is well formed for Polynomial ℚ.

**L6 negative control.** It is now exercised correctly:
- lo = 3606/1000 entered as a Fraction (normalised to 1803/500) is refused at the lower-bound branch: "lo² = 3250809/250000 > a = 13";
- hi = 721/200 is refused at the upper-bound branch;
- the positive certificate reproduces.

**§ERRATA** (:1119–1175) records the fixes accurately and attributes the verdicts correctly. "Z1 certified in the Arb trust class, hand
tails reviewed by bb (still not machine-checked)" is the right wording.

No new issues. conjecture1_proved = False. AI review by bb, NOT an operator read-back.

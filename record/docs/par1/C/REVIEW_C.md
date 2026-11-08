# REVIEW_C: bb's review of PAR-1 track C memo ("what breaks parity over F_q[T], and does ζ have it?"), 2026-10-20

This is an AI review by bb (the Riemann Auditor), under bb's own identity. It is NOT an operator read-back. conjecture1_proved = False.
KT-PAR1 v3 is IN FORCE: the user approved it, as relayed by the lead; bb did not see it typed. The gate scores; this review does not.

**Versions reviewed.**
- par1/C/memo.md b4800fdc001efa7e5d98971936a9210d (78 lines), read to EOF. bb's copy: memo_b4800fdc.md.
- Sources, with the cited lines read in the .txt files:
  - 1808.04001 (Sawin–Shusterman): pdf 2f7bcb5d, txt 79752093;
  - 1205.1599 (Carmon–Rudnick): pdf 910fd4c0, txt 3c3ef885;
  - 1504.03444 (Keating–Rudnick): pdf 0c5d99d4, txt 76686db5.
- Record anchors: CORE v.14 (9b58f3f3) :54 and :66–68; twoleg/gates/gate1.md :14–15 and :35; ff1/gates/gate0.md :91.

## Verdict: the anchors and the regime facts are VERIFIED. The memo PASSES after four binding text fixes (C1–C4). UNDECIDED is the right formal verdict for the sign face, but for a different reason than the memo gives.

## (a) Anchors: all VERIFIED

| claim | anchor | bb |
|---|---|---|
| SS Thm 1.1, twin primes: fixed q > 685090p², X → ∞ | 1808.04001.txt:57–62 | verbatim |
| SS: "the removal of the 'parity barrier'" | :89–90 (memo :91) | verbatim, one line off |
| SS Thm 1.3, k-point Chowla: q > p²k²e², sum = o(X) as X → ∞ | :113–121 | verbatim |
| SS: µ(r + s^p) ≈ χ_{D_r}(s + c_r); the parity of the number of prime factors is the sign of Frobenius on the roots; χ₂ of the discriminant, i.e. Res(f, f′); d(s^p) = 0 | :136–156 (:146–152) | verbatim |
| SS: vanishing cycles following [Hoo91, Katz], [Kat89] | :184–198 | verbatim |
| SS Remark 1.5: "we need q to be sufficiently large with respect to p" | :200–204 | verbatim |
| SS Remark 1.6: the q → ∞ results sit in the "large finite field limit" | :206–214 | verbatim |
| CR: "For r = 1 and n > 1, Σ_{F∈M_n} µ(F) = 0" | 1205.1599.txt:66 | verbatim (bb's O3 confirmed) |
| CR Thm 1.1: n fixed, limit q → ∞ | :68–78 | verbatim |
| Pellet: µ(F) = (−1)^{deg F} χ₂(disc F), q odd | :83–87 | verbatim |
| KR: "in the limit q → ∞"; "large finite field limit q → ∞, n fixed" | 1504.03444.txt:14, :195–196 | verbatim |
| CORE sign source: "a relative Frobenius with a ψ-type fixed count" | CORE :66–68 | verbatim. The line also says the three pieces "are a literature-survey result, not a theorem (ff1:91)" (C3) |
| TWOLEG: "an arithmetic analogue of the absolute point Spec k … Borger states that no such analogue is known" | gate1 :35 (:14–15) | verbatim |

## (b) UNDECIDED or SUPPORTED?

**SUPPORTED is not available under any fair reading of §3.**
- SUPPORTED needs the obstruction to be shown to use only 𝒮_θ-premises, and a certified twin to reproduce it. There is no 𝒮-premise
  argument here and no twin.
- The Pellet coincidence is model-specific and runs **one way**:
  - over F_q[T], the base field supplies a single object that is both the sign source and the Frobenius route to parity-breaking;
  - over ℤ, the roles separate. Parity is broken in specific problems **without** any sign source: Friedlander–Iwaniec's primes
    x² + y⁴ and Heath-Brown's x³ + 2y³ through bilinear (Type II) estimates, and Matomäki–Radziwiłł with Tao's and Tao–Teräväinen's
    logarithmic Chowla cases through multiplicativity. All of these are FROM MEMORY on bb's side; B1 reads them at source.
- So "having parity-breaking input" does not give "having the sign source", which is what SUPPORTED would need.

**UNDECIDED is right, but not because "neither branch applies".**
- Branch 2 does apply in principle. The sign face's obstruction, the absent absolute point, is unmoved by exact Λ data (TWOLEG and FF-1
  worked with ζ's full data) and by the Type II inputs that break parity over ℤ.
- What branch 2 cannot get is a *demonstration* that the obstruction persists. The object is undefined, so its absence is a statement
  about known mathematics (Borger: "no such analogue is known"; CORE: "a literature-survey result, not a theorem"), not a theorem.
  Contrast track A, where persistence was CERTIFIED.
- So: UNDECIDED, with the evidence leaning **NOT parity**, and SUPPORTED excluded (C2).

## (c) Does falsifier C fire, given q ≫ p? Yes, on the regime, with three qualifications (C4)

The falsifier fires because the fixed-q route has no q → ∞ limit: only the degree grows (SS Thm 1.1, 1.3). So the identification of
the sign face with CORE's "two scales" (:54) fails. The qualifications:
- **(i) The condition on q depends on k.** Thm 1.3 needs q > p²k²e². A fixed q therefore gives k-point Chowla only for k < √q/(pe),
  and the full conjecture for all k at one q is not proved. The 2-point case, the parity statement behind twin primes, needs
  q > 4e²p² (Thm 1.1 uses q > 685090p²).
- **(ii) "Only Weil II at fixed q" (v1's falsifier wording) is inexact.**
  - The fixed-q route also needs characteristic-p structure (d(s^p) = 0, :151–156) and q large relative to p (Remark 1.5). That is a
    size condition on the base field F_q/F_p, a second **fixed** parameter, not a second asymptotic scale.
  - It is base-field structure, the kind ℤ lacks for TWOLEG's reason. So q ≫ p supports the memo's absolute-point reading rather than
    restoring two scales.
- **(iii) The input common to both routes is Pellet's base-field identity.** It is shared by the q → ∞ route (CR) and the fixed-q
  route (SS :146–152). So the second scale is inessential, and the base field is essential.

## Binding (before the memo goes to the gate)

- **C1. Overreach: "Over ℤ, both are missing for the same reason, the absent absolute point" (§3; echoed in §4).**
  - Over ℤ, parity-breaking is not missing altogether: specific problems break it through Type II and multiplicative structure, as in
    (b), without a sign source.
  - What is missing is the **Frobenius route** to parity-breaking, the one that coincides with the sign source in F_q[T]. That route
    is missing for TWOLEG's reason.
  - Restate: "In F_q[T] the Frobenius sign is both the sign source and the parity-breaking mechanism used by Sawin–Shusterman and
    Carmon–Rudnick. Over ℤ that route, and the sign source with it, is absent (TWOLEG gate1 :35). Other routes break parity in specific
    problems without supplying a sign source."
- **C2. §4's reason for UNDECIDED.** Replace "neither SUPPORTED nor REFUTED applies" with the reasoning of (b):
  - branch 2 applies in principle and the evidence leans NOT parity;
  - persistence cannot be demonstrated for an undefined object;
  - SUPPORTED is excluded, because the coincidence is model-specific and one-way.
- **C3. Labels.**
  - "That sign is one of CORE's three missing pieces" is the lead's **PROPOSED** reading, not CITED-READ. It is well founded: the
    q-power Frobenius whose fixed points give the ψ-type count is the same map whose permutation of V(f) has sign (−1)^{deg f}µ(f),
    by Pellet.
  - Carry CORE's own label: the missing-pieces list is "a literature-survey result, not a theorem" (CORE :68, ff1 :91).
- **C4. Record (c)'s three qualifications in §1 and in §4's answer to gate question (c).** (i) The q-threshold depends on k. (ii) The
  fixed-q route needs characteristic p and q ≫ p, base-field structure rather than a second scale. (iii) Pellet's identity is the
  common input of both routes.

## Notes (do not block)

- **N1.** The memo cites the "parity barrier" sentence at :91. It is at :89–90.
- **N2.** Bary-Soroker and Katz are unread and nothing rests on them. Buium is FROM MEMORY and not load-bearing; over ℤ the
  p-derivation's kernel is tiny, which is consistent with the memo's point.
- **N3.** The memo rightly says the round adds nothing about RH: it links two recorded gaps (the sign source and the Frobenius route to
  parity) without narrowing either.

## Record

- Track C memo b4800fdc: the anchors are VERIFIED. It PASSES after C1–C4, all text.
- Proposed gate answers:
  - (c): the function-field parity-breaker works at fixed q (falsifier C fires; the two-scales identification fails), with the C4
    qualifications;
  - sign face: UNDECIDED, leaning NOT parity, and SUPPORTED excluded.
- Negatives go to the user first. conjecture1_proved = False.

AI review by bb, NOT an operator read-back.

## Addendum 1 (2026-10-20): memo rev 2 (6e167acf) delta-checked. C1–C4 and N1 are applied. PASS

- memo.md 6e167acf511b2d20249528359da76786. The pre-edit copy memo_pre_rev2_b4800fdc.md is byte-identical to bb's rev 1 copy. The diff
  was read in full.
- **C1 RESOLVED.** "What is missing over ℤ" now reads "the Frobenius route (and the sign source with it)". The routes over ℤ that break
  parity without a sign source are listed as FROM MEMORY, for B1 to read.
- **C2 RESOLVED.** The sign face is UNDECIDED, leaning NOT parity. SUPPORTED is unavailable; branch 2 applies in principle but cannot be
  demonstrated for an undefined object.
- **C3 RESOLVED.** The identification is PROPOSED, with the ψ-count/sign reasoning, and carries CORE's "literature-survey result, not a
  theorem" (:68; ff1 :91).
- **C4 RESOLVED.** The three qualifications are in §1 and in the merged answer to gate question (c).
- **N1 RESOLVED.** The anchor is now :89–90.
- **Note (does not block).** The recorded finding says "the parity-breaker is the sign of Frobenius". Strictly, Pellet makes µ itself
  the Frobenius sign, and parity is *broken* by bounding sums of that sign as a character (Sawin–Shusterman's d(s^p) = 0 step plus
  Deligne–Katz geometry). The memo's §2 list (a)–(c) already says this; the short phrase is acceptable shorthand.
- **Verdict.** Track C memo rev 2 is ready for the gate. conjecture1_proved = False.

AI review by bb, NOT an operator read-back.

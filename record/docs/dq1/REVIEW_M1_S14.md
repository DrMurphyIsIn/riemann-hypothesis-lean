# REVIEW_M1_S14: bb's check of M1 §14 (Connes 1999, math/9811068)

2026-11-01. **AI review by bb, NOT an operator read-back.** I read Connes 1999 at source (alphaXiv full text): §VII Thm 4,
§VIII (Lemma 1, Cor 2, Thm 5 and its proof (22)–(25), the number-field paragraph after Lemma 3), and the introduction. No team
file other than this one was written.

**Object.** M1/memo.md **7aa8625df376f93203df9eafa5b8bad1**, §14.

**Later version of the memo.** The on-disk memo is now **d39f97c2bbb49cb83e57677477953ef6** (22:16). That version is a pure append
of §15: `head -n 360` of it has md5 7aa8625d, so §14 is unchanged. I did not review §15. Its archimedean picture (the Sonin
compression and the prolate correction ε, with K's eigenvalue > 1 to be conditioned away, as in CC 2006.13771) is consistent with
R1 below. But §14's headline still claims a free sign.

## Verdict: FAITHFUL in positive characteristic. One required edit (R1, load-bearing): over ℚ the sign is not free

## 1. What is faithful

- **The a ⇒ b proof.** The proof of Thm 5 runs E(B_{Λ,0}) ⊂ S_Λ, then (23) Q′_{Λ,0} ≤ S_Λ, then (24) Δ_Λ(f) =
  Trace((S_Λ − Q′_{Λ,0})V(f)), then (25) Δ_Λ(f ∗ f*) ≥ 0, and finally Δ_Λ → the Weil distribution. The memo reports all of this
  correctly ✓.
- **The statement of Thm 5.** It is stated for "a global field of positive characteristic" ✓.
- **The abstract.** It does say "This reduces the Riemann hypothesis to the validity of the trace formula" ✓.
- **Where the formula is proved.**
  - Cor 2 is the S-local formula on L²(X_S), for h of compact support ✓.
  - On (16), Connes writes: "We can prove directly that (16) holds when h is supported by C_{k,1} but are not able to prove (16)
    directly for arbitrary h (even though the right hand side … only contains finitely many nonzero terms)" ✓.
- **The S-locality framing.** The framing is right, and it is Connes's own. His introduction says: "The validity of the trace
  formula for any finite set of places follows from theorem 4 … but in the global case is left open". His remark on (16) is that
  the RHS is local while the LHS's Q_Λ is global. Two further points are consistent with the paper:
  - Λ = e^L matches the |g| ∈ [Λ⁻¹, Λ] window of S_Λ;
  - the memo claims no equivalence with RR-square ✓.

## 2. R1 (required; load-bearing for §14's headline): the projection inequality is exact only in positive characteristic

- **Over ℚ, the sharp B_Λ is {0}.** The sharp space is span{f : f and f̂ vanish for |x| > Λ}. At the archimedean place, no nonzero
  f ∈ S(ℝ) has both f and f̂ compactly supported. Reducing over cosets of NẐ (the finite part is locally constant) shows that
  every adelic f in the span is 0.
- **Connes's substitute.** Connes says so implicitly in §VIII. After Lemma 3 he *defines* the archimedean "analogue of the
  subspace B_Λ of lemma 1" as the linear span of the prolate functions ψ_n, n ≤ 4Λ² ([LPS]). He extends it by ψ ↦ ψ ⊗ 1, using
  even functions for ζ. He then writes "This gives the analogue of Lemma 1, Theorem 5, and Lemma 3". That is asserted; no proof is
  written.
- **What the prolate span changes.** The ψ_n lie in Im P_Λ. So E(f)(g) = 0 for |g| > Λ still holds exactly. The other end,
  |g| < Λ⁻¹, came from f̂'s support via Poisson summation. Under the prolate span it holds only approximately, since f̂ is only
  concentrated.
- **So, over ℚ:**
  - E(B_{Λ,0}) ⊄ S_Λ exactly;
  - (23) Q′_{Λ,0} ≤ S_Λ fails as an operator inequality;
  - Δ_Λ is not of positive type unconditionally.
- **The size of the leakage.** In Connes's own description, the LPS eigenvalues fall from ≈ 1 to ≈ 0 over an index band of
  length ≈ log Λ. That is the same order as the main term 2h(1) log′ Λ. So the leakage is not negligible a priori.
- **Required edit.** Change "A SIGN SOURCE EXISTS" and "the sign is FREE here" to say the following.
  - The projection inequality, and with it the unconditional positivity of Δ_Λ, is exact in positive characteristic, where RH is
    already Weil's theorem.
  - Over ℚ the sharp cutoff space is {0}. Connes's prolate substitute satisfies E(B_{Λ,0}) ⊂ S_Λ only up to archimedean leakage
    at |g| ~ Λ⁻¹.
  - So over ℚ there are **two located gaps**:
    1. the archimedean leakage (the sign side);
    2. the S-locality of the global cutoff (the analytic side, as the memo states).
  - The memo's "precise analytic target" (|Trace(Q_Λ U(h)) − Trace(Q^{S_L}_Λ U(h))| ≤ ε) needs Q_Λ to be the prolate-span
    projection. It must also be paired with a leakage bound before it yields Weil positivity on the window.
  - A cross-reference to §15 (C1)–(C3) would do this. That section already states that the archimedean sign comes from the
    Sonin compression plus a conditioned prolate correction, not from a free projection inequality.

## 3. Nits (non-blocking)

- **N1.** "Connes proves the analogue of B^S_Λ ↦ B_Λ for large S … (Lemma 1 / Cor 2)" needs two corrections.
  - §VIII Lemma 1 says something else: for a fixed finite S, P̂_Λ and P_Λ commute on each character subspace L²_{χ0} of L²(X_S)
    once Λ is large enough. That is what yields Cor 2. It is not an S → global comparison.
  - Connes asserts the ℚ analogue (the prolate sketch) rather than leaving it out.
- **N2.** Thm 5's (b) is RH for **all L-functions with Grössencharakter** on k. Only the even-function ζ specialisation (§VIII,
  number fields) is ζ alone.
- **N3.** The D term (the nuance between B_Λ and B_{Λ,0}) enters the limit Δ_Λ → Δ. One clause in the first bullet would say so.

No RH-facing claim: §14 is a reading of Connes's reduction, not progress. conjecture1_proved = False. AI review by bb, NOT an
operator read-back.

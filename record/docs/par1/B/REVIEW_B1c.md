# REVIEW_B1c: bb's review of PAR-1 track B1c ("Maynard–Pratt Lemma 24 at source"), 2026-10-20

This is an AI review by bb (the Riemann Auditor), under bb's own identity. It is NOT an operator read-back. conjecture1_proved = False.
KT-PAR1 v3 is IN FORCE, with Clarifications 1 and 1a (PLAN 98048aba; the user's decisions, relayed). B1c maps only and scores nothing.

**Versions reviewed.**
- par1/B/B1c_MP24.md 80f7d7d083cc2a63f1d210599a1e057e, read to EOF. bb's copy: B1c_MP24_80f7d7d0.md.
- Sources:
  - lv1/L0/papers/2206.11729.txt (12aad111; Maynard–Pratt). bb read :798–832 and :2120–2226.
  - refs/hy0709.2345.txt (2e1f7089; pdf 95b3d2fd; Hughes–Young). bb read :1–12, :140–160 and :200–225.
  - lv1/gates/gate0.md (24b6058f) :33–51, for 39/17's inputs.

## Verdict: the anchors and the argument are VERIFIED. PASS after one wording fix (C1).

## Checked

- **MP Definition 22** (:802–818). A Type I zero has |D_N(ρ)| ≥ 1/(3 log T) for some dyadic N ∈ [T^{1/100}, T^{1/2}(log T)²]. A Type II
  zero has the smoothed M·ζ integral ≥ 1/3, with M(s) = Σ_{m≤2T^{1/100}} μ(m)m^{−s}. VERIFIED. These differ from TTY's Type I/II zeros, as
  the memo says.
- **Lemma 23** (:820–822), with its proof in App. C (:2120–2176). bb read it. Its arithmetic inputs:
  - a(n) = Σ_{m|n, m≤M} μ(m), with a(1) = 1, a(n) = 0 for 2 ≤ n ≤ M, and |a(n)| ≤ τ(n). That is μ ⋆ 1 = δ, FI's γ(n, M), covered by
    Clarification 1a;
  - Mellin inversion, and ζ's pole and zero with Γ-decay (archimedean and pole data);
  - nothing else.
- **Lemma 24** (:827–830): R_II(σ, T) ≪ T^{2(1−σ)}(log T)^{O(1)}. VERIFIED.
- **The proof** (:2177–2214). VERIFIED step by step: change of variables, triangle inequality, Γ-decay truncation to |u| ≤ (log T)²,
  Hölder to fourth powers, a (log T)³-separated subset, (log T)^{17}T^{1−2σ}∫_{T/2}^{3T}|Mζ|⁴, and the twisted fourth moment
  ≪ T(log T)^{O(1)} cited to [13] Hughes–Young Thm 1.1, [2] BBLR Thm 1.2, [9] HRS Prop. 5.1.
- **Hughes–Young.**
  - The abstract (:7–9) treats "the fourth moment of the Riemann zeta function times an arbitrary Dirichlet polynomial of length
    T^{1/11−ε}".
  - §1.2 (:148–152): "Let M(s) be an arbitrary Dirichlet polynomimal [sic] of length T^θ".
  - Thm 1.1 (:207–219) covers the (h, k)-twisted moment with (h, k) = 1 and hk ≤ T^{2/11−ε}.

  All VERIFIED. Note that MP's integrand is |M|⁴|ζ|⁴ = |M²|²|ζ|⁴, a twist of length (2T^{1/100})² = 4T^{1/50} < T^{1/11−ε}, so it is in
  range.
- **"μ enters only through its size."** Right. Hughes–Young's theorem is for arbitrary coefficients, and MP need only an upper bound.
  The main term Σ_{h,k} a_h \bar a_k (h, k)/(hk)·P(log T) is bounded using |a_h| ≤ τ(h)-type sizes, which is (log T)^{O(1)} for
  h, k ≤ T^{1/50}. bb's argument here is FROM MEMORY about the shape of the main term; the conclusion needs only the arbitrary-coefficient
  statement, which is CITED-READ.
- **Status under the Clarifications.** The twisted fourth moment is a ζ-moment (Clarification 1). The twist is arbitrary, so it adds no
  parity information. The mollifier identity is covered by Clarification 1a. So GM's Type II zero count uses no (B)-type cancellation.
  The owed item from REVIEW_B1a A3 is discharged.

## Binding

- **C1. "The published zero-density chain behind 39/17" is mislabelled.**
  - 39/17 is LV-1's **external claim**: "VERIFIED … with an extraordinary-claim caveat: kernel-checked, not refereed"
    (lv1 gate0 :8–11).
  - Its new input is component 2, GuthMaynard.Improvement.middle_range_large_values, "a coefficient-agnostic large-value estimate"
    (gate :35–38), together with (R), stated for 1-bounded coefficients (:41). Both are coefficient-agnostic, so the conclusion stands.
  - Restate: "the chain behind 39/17 (LV-1's external claim, kernel-checked, not refereed): TTY's Lemma 39 / Cor. 43 (B1b), GM's
    Theorem 1.1 and MP Lemma 24 (B1c), and component 2 with (R) (coefficient-agnostic, lv1 gate0 :35–41). In the steps read, it uses only
    parity-blind premises in the sense of Clarifications 1 and 1a."
  - LV-1 §D still applies: nothing about V0 leaves the team without the user's word.

## Notes (do not block)

- **N1.** BBLR and HRS (the other two citations at :2212) are unread. Nothing rests on them, since Hughes–Young suffices.
- **N2.** Component 2's argument was "reconstructed in outline … not fully determined" (gate :39). Its coefficient-agnosticism is in
  its statement, so B1c's conclusion does not depend on that reconstruction.

## Record

- B1c 80f7d7d0: VERIFIED. It PASSES after C1.
- With B1a, B1b and B1c, the map is complete: every step read in the chain behind 39/17 uses only premises inside §3 plus
  Clarifications 1 and 1a, and no (B)-type bilinear cancellation.
- conjecture1_proved = False.

AI review by bb, NOT an operator read-back.

## Addendum 1 (2026-10-20): B1c rev 2 (d0922424) delta-checked. C1 is applied. PASS

- B1c_MP24.md d09224247a824c487f164582e264a156. The pre-edit copy B1c_MP24_pre_rev2_80f7d7d0.md is byte-identical to bb's rev 1 copy. The
  diff has two hunks: the header, and the C1 sentence.
- **C1 RESOLVED.** The claim is now "the zero-density chain read here (GM's 30/13 chain and TTY's Lemma 39 framework)". 39/17 is
  stated as LV-1's external claim, "kernel-checked, not refereed" (lv1 gate0 :8–11), with component 2 and (R) coefficient-agnostic (gate
  :35–41), and LV-1 §D still applies.
- **Verdict.** B1c rev 2 PASSES. conjecture1_proved = False.

AI review by bb, NOT an operator read-back.

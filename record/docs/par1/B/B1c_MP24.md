# PAR-1 track B1c: Maynard–Pratt Lemma 24 at source (lead, 2026-10-20; rev 2: bb's REVIEW_B1c fbcefa5f VERIFIED, C1 applied; pre-edit copy B1c_MP24_pre_rev2_80f7d7d0.md)

conjecture1_proved = False. AI work, for bb's review. This discharges the owed item that bb's REVIEW_B1a A3 and REVIEW_B1b placed on
the claim "the chain uses no (B)-type bilinear cancellation": GM's Type II zero count rests on Maynard–Pratt Lemma 24.

**Source.** J. Maynard and K. Pratt, "Half-isolated zeros and zero-density estimates", arXiv:2206.11729v2 (IMRN 2024), already on disk
from LV-1: lv1/L0/papers/2206.11729.pdf (md5 030e4e5f), text 2206.11729.txt (12aad111). It is GM's [MP] (GM 2405.20552.txt:3355).

**Definitions (CITED-READ, :800–819).**
- MP's Type I and Type II zeros (Definition 22) are not TTY's.
- A Type I zero has |D_N(ρ)| ≥ 1/(3 log T) for some dyadic N ∈ [T^{1/100}, T^{1/2}(log T)²] (18).
- A Type II zero has the smoothed mollified ζ near ρ of size at least 1/3 (19), with M(s) = Σ_{m≤2T^{1/100}} μ(m) m^{−s}.
- Lemma 23 (:821–823): every zero is one or the other.

**Lemma 24 (CITED-READ, :829–831): R_II(σ, T) ≪ T^{2(1−σ)} (log T)^{O(1)}.** The proof, in Appendix C (:2177–2224):
- The triangle inequality and Γ-decay reduce each Type II zero to T^{σ/2−1/4}/log T ≪ ∫_{|u|≤(log T)²} |M(½+iγ+iu) ζ(½+iγ+iu)| du.
- Hölder's inequality takes fourth powers, and a choice of (log T)³-separated zeros gives
  R_II ≪ (log T)^{17} T^{1−2σ} ∫_{T/2}^{3T} |M(½+it) ζ(½+it)|⁴ dt.
- **The only arithmetic input is the twisted fourth moment** ∫_{T/2}^{3T} |M ζ(½+it)|⁴ dt ≪ T (log T)^{O(1)}. It is cited to
  Hughes–Young (J. reine angew. Math. 641 (2010), Thm 1.1), Bettin–Bui–Li–Radziwiłł (JEMS 2020, Thm 1.2) and Heap–Radziwiłł–
  Soundararajan (Q. J. Math. 2019, Prop. 5.1) (:2211–2214). Hughes–Young was then read at source (below); the other two are not read.

**Bearing on PAR-1 (PROPOSED).**
- The input is a ζ-moment (the fourth moment) twisted by a short Dirichlet polynomial, here the Möbius mollifier of length
  T^{1/100}.
- Under KT-PAR1 v3 Clarifications 1 and 1a (PLAN 98048aba), ζ's moments and the mollifier's Möbius/factorization structure are
  parity-blind premises.
- **Hughes–Young, at source** (arXiv:0709.2345v2; refs/hy0709.2345.pdf md5 95b3d2fd, txt 2e1f7089):
  - The abstract (:7–9) treats "the fourth moment of the Riemann zeta function times an arbitrary Dirichlet polynomial of length
    T^{1/11−ε}".
  - §1.2 (:148–152): "Let M(s) be an arbitrary Dirichlet polynomial of length T^θ".
  - Theorem 1.1 (:207–219) needs hk ≤ T^{2/11−ε}.

  MP's mollifier has length 2T^{1/100} < T^{1/11}, so the twist's coefficients enter only through their size: the μ in the mollifier is
  not used for cancellation (CITED-READ).
- So the GM Type II zero count uses no (B)-type bilinear cancellation. With B1a and B1b, **the zero-density chain read here (GM's
  30/13 chain and TTY's Lemma 39 framework) uses only parity-blind premises in the sense of Clarifications 1 and 1a** (C1). The bound
  39/17 itself is LV-1's external claim, "kernel-checked, not refereed" (lv1 gate0 :8–11). Its new input, component 2 together with
  (R), is coefficient-agnostic (gate :35–41), so the conclusion extends to it; LV-1 §D still applies. The twist's coefficient generality is now
  CITED-READ (Hughes–Young above).
- **Not scored.** This is a map statement, not a face verdict. The face is scored in B3, by whether a gain past 39/17 needs anything
  outside that premise set.

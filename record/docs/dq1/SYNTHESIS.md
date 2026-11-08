# DQ-1 research dive: synthesis (lead, 2026-10-31; v2 applies bb's REVIEW_DQ1_DIVE 079d10c5)

**Status note (v2).** §4's "close NO" is SUPERSEDED by the user's later directions of 2026-10-31: a positive mindset; attempt a way
around every obstruction; combine the rounds. DQ-1 stays OPEN, via dive 2 (S1–S4), the repair wave (P1–P5) and the combination
wave (X0–X4). The three-way reason below is, in bb's words, "a faithful summary of this dive's failures, not a theorem". R1 C4 failed
a fourth way: it was false.

Inputs:
- bb's plan review REVIEW_PLAN_DQ1.md (1edd7c26);
- the dive brief RESEARCH_DIVE.md (9febf88e);
- the four memos, R1 9b8b7c3d, R2 7db5a160, R3 8953356b and R4 ee94b4ab.

Every memo claim below is UNREVIEWED by bb unless stated. conjecture1_proved = False. This is not progress on RH.

## 1. Verdict
All four orthogonal directions are dead as RH routes, each for a structural reason that is now written down:

| Dir | Idea | Kills it | Filter line |
|---|---|---|---|
| R1 | the chirp (Riemann–Siegel θ(t)) breaks Kronecker–Hurwitz | it escapes only through the finite window; at fixed N, off-line zeros track torus zeros (twist-invariant). Freezing the chirp makes the archimedean phase one more torus coordinate (ACV Cor 3.3). Heat on a chirp = Polymath15's shift. The plain RS real-rootedness C4 is FALSE (Spira pair; the 7005 zero); the corrected C4′ is Turing/Gram verification | F1, F5, F7 |
| R2 | Dyson's programme in the exponential-growth class | the classification EXISTS (Gonçalves 2312.11185; Vedana 2608.10121, CITED-READ), but for a pole-free L, membership ⇔ GRH; the strip class contains DH | F3, F6, F7 |
| R3 | ζ-specific monotone quantity along the zero flow | Lemma U: H_0 is fixed by its zeros and the flow is linear, so every kernel follows the same zeros→zeros map. ζ-specificity is only the t = 0 value. Calogero–Moser invariants are unsigned. The log-coefficient cone's falsifier fired (ζ(s)ζ(s+0.1) passes) | F1, F5, F6 |
| R4 | archimedean / Jensen / Pólya-frequency positivity | archimedean-only positivity holds for DH (same Γ-factor); semilocal routes reach RH only through a limit step that is RH. DH's Jensen polynomials are hyperbolic despite its off-line zero; the PF falsifier fired | F6, F7 |

**The common reason, stated once.** Every quasicrystal, real-rootedness or positivity property tried here is decided by one of three
things, and none carries the sign:
- (a) a torus-wide property, which is twist-invariant (Kronecker–Hurwitz);
- (b) the archimedean factor alone, which is shared with DH;
- (c) the value at t = 0 itself, which is RH.

The Λ_χ paper's machinery is a post-processor (R4 Lemma L0: strip contraction gives Λ ≤ 0 only from D = 0). It turns a zero-free
region into a Λ bound, and can never be the sign source.

## 2. Positive outputs (to record, pending bb)
1. **Kronecker–Hurwitz lemma** (bb, PROVED; lead re-checked). Real-rootedness of a log-n-frequency sum is twist-invariant.
   **Numbered KT74** (KT_INDEX v.9, the user's approval 2026-10-31; defining text REVIEW_DQ1_DIVE §6).
2. **De-crystallisation under heat** (R2 C1; bb's wording of record, REVIEW_DQ1_DIVE §1.2).
   - For 0 < t ≤ 1/2 with t ≥ Λ, the zero measure of H_t, minus any compensator ~ (1/4π)log(|x|/4π), is in no Gonçalves class-G pair. Its Bragg terms
     are damped by n^{−(t/4)log(x/4π)}. The 0.2% match holds for n = 2 and 3.
   - The genuinely instant form is for a pole-free real primitive L(s, χ) under GRH, 3 ≤ m ≤ 4·10⁵: class G at t = 0, and in no
     class-G pair for t ∈ (0, 1/2].
   - ζ itself is in class G at no t, because of the pole. This is not ζ-specific (F6); it is the FS-class form of E3 / KKL.
3. **R4 Lemma L0:** strip contraction is never a sign source.
4. **R3 Lemma U** (bb's wording, REVIEW_DQ1_DIVE §3): no monotone real-forcing flow functional proves RH; the zero flow is a bijection on configurations. (Rodgers–Tao use the flow as a device, so "the dynamics contributes nothing" overstates it.)
5. **R1 lemmas** (bb's wording, REVIEW_DQ1_DIVE §4): L2, fixed-N chirped Kronecker–Hurwitz, stated for the limiting real-part set rather than individual zeros; L5, Λ = +∞ for the truncated theta kernel, holds for any kinked kernel.
6. **The closed form** (bb; ERRATUM of record, REVIEW_DQ1_DIVE §7): Λ(cos z + a cos 2z) = ⅓ log(1/|a|) for every a ≠ 0 (negative for |a| > 1). The earlier max(0, ·) was wrong under PLAN's definition.

## 3. One non-RH lead worth a decision (R3 C2)
- **Claim:** trivial zero strip plus collective contraction (Planat; Hakimoglu-Brown; both unrefereed) gives an UNCONDITIONAL bound
  for real primitive χ of conductor m:
  - Λ_χ ≪ log log m / log m;
  - it does not use OpenAI's 7/8;
  - it beats the paper's 9/32 at large m.
- **Status:** the falsifier passes at t = 0 and on the imaginary axis. The infimum over all x at t > 0 is unchecked; the uniform
  proof is not done; and it may be known (FGMPS did not have it, in the parts R3 read).
- **Why it matters:** it is natural follow-up work for the published paper (a v2, or a companion result), and it stays within the
  "not RH" frame.
- **Cheapest next step (corrected by bb, REVIEW_DQ1_DIVE §5):** the x-infimum over ALL x and t ∈ [0, T(m)]. For m ≤ 10⁶,
  T(m) is 0.31–0.43 (q₀ = 1) or 0.22–0.24 (q₀ = 9/16), so t ≤ 0.2 is not enough.
- **Proof obligations:**
  - P1: a uniform floor for all x and t, by a saddle-point estimate of FGMPS (4.1);
  - P2: finiteness and confinement of the non-real zeros for every m, with constants depending on m.
- **bb's verdict:** sound in principle, not proved. Its value is asymptotic (it beats 9/32 only for m ≳ 10⁷). P(new) ≈ 0.5.

## 4. Recommendation
- **Close DQ-1's RH question NO.** Record outputs 1–6, add KT74 after bb's review, and update CORE's standing obstructions with the
  three-way reason in §1.
- **Optionally open a separate, non-RH mini-round for R3 C2.** It would be the unconditional large-conductor Λ_χ bound, with
  literature first.

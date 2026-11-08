# FF-1 gate 0: the function-field route, Bombieri–Stepanov over Spec Z (lead, session e4, 2026-10-17)

conjecture1_proved = False. All the work is AI work. Nothing here is progress on RH. Reviews are AI reviews by bb (the Riemann
Auditor), NOT operator read-backs; several were done by bb alone without referees (account weekly agent limit), and are scoped
as stated in each record.

## Verdict

**NO.** No candidate mechanism passes KT-FF1 v2. Both stop rules fire:
- **The user's condition** ("The candidate must reproduce Weil's theorem for curves. It must also fail on the Davenport–Heilbronn
  fake at a named step ... If it can't do both, we stop early and write up why"): no candidate passes items 1 and 2.
- **The lead's screen** (items 4 and 5): no candidate passes item 5, because none has 5b (a genus unbounded and e^{o(log x)}
  along the scales, proved without the zeros). E's Frobenius-free residue has 5a (E rev 3 :211–213); RR-square has the 5a shape
  but is not a candidate.
- **Independently**, item 0 fails for every Bombieri–Stepanov-shaped candidate: for those that state a ψ-conclusion, a bounded
  genus contradicts Littlewood; Gillet–Soulé fails item 0 because no ψ-conclusion is stated at all.

## The core (CORE.md v2026-10-15.11, md5 263fc7da, lines 8–36, verbatim)

> Under QRH(0.6) assumed for ζ only (the base object of every fake; never for ζ_K), the mechanisms not yet calibrated by any fake
> are those using integer multiplicities with (F) at θ ≤ 1/3 if (F) enters only through the Dirichlet series (continuation and
> growth of ζ_P, which mean-square (F) already gives; KT64), or with pointwise (x-space) (F) at θ ≤ (5 − √17)/2 ≈ 0.4385 (in
> particular θ = 0), or lying beyond Prop D's controlled-ratio class, or using a Γ-type functional equation not covered by KT30 /
> Theorem A. Jointly: P* = an Euler product
> over the actual primes with non-negative integer local data + a Γ-type functional equation + a simple pole at s = 1 and no
> other singularity + Ramanujan.
>
> P* ⊆ S: the subclass of the Selberg class with a simple pole and non-negative integer local data, strictly smaller than "S
> with a pole" (ζ·L(s, χ) with χ complex is in S with a pole but not in P*, Lemma R1); the growth axiom follows from
> non-negativity + Ramanujan, and the Γ-FE is read as Selberg-type (Re μ_j ≥ 0, finite order). In degree 1, P* = {ζ}
> (Kaczorowski–Perelli 1999, CITED-SECOND via Perelli 2016 and Soundararajan 2003 READ), so the degree-1 calibration set is
> EMPTY BY THEOREM. In degree 2 the nameable P* objects are the quadratic ζ_K (Lemma R1, PROVED); their candidate off-line zeros
> are zeros of ζ off the line (below Re s = 0.6, the only ones QRH(0.6) leaves) or GRH-violating zeros of L(s, χ_D), of which the exceptional (Siegel) zero, real and near 1, is the one the classical
> zero-free region leaves open; none has ever been found. Any proof of RH from P* is therefore a proof about ζ alone (naming the
> d = 1 step it uses: Γ_R(s) alone, Λ_F = Λ, a(n) ≡ 1, conductor 1) or a proof of GRH for every quadratic ζ_K, which settles the
> Siegel-zero problem on the way.
>
> The arithmetic clause by itself (integrality-only, θ = 0) is capped: the one-variable Gelfond–Schnirelman method cannot give
> ψ(x) ≥ c x for any c > 0.86441 (theorem); in the several-variable method each FIXED weight has B(w) < 1, proved only through
> Littlewood's oscillation of ∫ψ − x²/2 (the zeros, not integrality), which also forbids error terms below the oscillation; the
> method's supremum sup_w B(w) = 1 is OPEN, and even then only lim inf ψ/x ≥ 1/2 pointwise. The one literature instance of "near-coincidence lower bound ⇒ off-line exclusion"
> (Conrey–Iwaniec: a count ≫ T (log T)^{4/5} of on-line gaps of ζ below ½(1 − 1/√log γ) of the mean, for every T ≥ 2001, gives
> L(1, χ_{−q}) ≫ (log q)^{−90} effectively, i.e. 1 − β ≫ (log q)^{−92} for any real zero β; bounded-quality exceptional zeros
> are not excluded) trades two scales (conductor q against height T), excludes a zero of a different object, and runs in
> the repulsion direction; every UNCONDITIONAL near-coincidence statement about on-line zeros gives Λ ≥, never Λ ≤. Over ℕ-support both
> θ-clauses contain the ideal systems of the quadratic ζ_K (each at Landau's θ = 1/3, which gives pointwise and hence mean-square
> (F) at 1/3), so the ℕ-form of D-arith is Siegel-hard; the
> strict ℙ-form contains no Dedekind instance with θ < 1/2.

## Closure rule (CORE.md :40–44, verbatim)

A mechanism "passes the calibration set" iff (i) run on each zoo fake it FAILS at exactly the axiom that fake breaks, with the
failing step named (DH, EP5/EPQ2: no Euler product; TW: FE + continuation; G: single pole + Ramanujan; N8/ζ_A: real weights;
BDR-deletion, PT2: no FE / support), and (ii) run on the quadratic ζ_K it is consistent with the verified zeros (Platt 2016;
Watkins 2004; Lu–Zaman–Zhao 2026). An empty calibration set is never "passed". A gate's verdict is NO unless a kill test is
passed by a mechanism that also passes the calibration set.

## Kill test of record

KT-FF1 v2: ff1/PLAN.md Addendum 5 (heading to the line before Addendum 6, md5 aed1ae9f) as corrected by Addendum 6
(errata E1, E2; heading to the line before Addendum 7, md5 2897533b). Both user-approved 2026-10-17. Recorded by bb:
[auditor's tree]/review_ff1/REVIEW_KTFF1.md (md5 98bb4cfe). The original section :32–63 (md5 52b37c0d) stands above them as
written. Provisional label KT-FF1; to be numbered KT65 at the next KT index cut.

## Memos of record

| Track | Memo (md5, lines) | Record (bb) |
|---|---|---|
| A anatomy | A/anatomy.md e80a62f2, 348 | REVIEW_A.md 6b85eecc |
| B ingredients | B/ingredients.md 870b074a, 521 | REVIEW_B.md 79343ee0 |
| C harness | C/harness.md 4216a609, 522 | REVIEW_C.md 8d0bae71 |
| D comparison | D/compare.md ba6b653e, 392; D/lemma_s_step2.md 1ef30aef, 289 | REVIEW_D.md a4095ec3 |
| E Lemma Z over Z | E/lemma_z.md 526ecad6, 275 | REVIEW_E.md 9ece4c8a |

## What the round established (the written negative)

1. **Where Bombieri–Stepanov uses positivity (A, CITED-READ from Bombieri, Sém. Bourbaki 430).** One principle, L(E) = 0 for
   deg E < 0, used three times: the independence lemma (S4), the target upper bound in the dimension count (S6), and the final
   zeros = poles count (S8), which is irremovable. BS uses quadratic growth of sections on C×C restricted to the Frobenius graph,
   but needs neither Riemann–Roch on C×C nor the Hodge index. Its direct output is an upper bound; the lower bound needs covers or
   a substitute excluding a real eigenvalue with α² > q. Computed in BS's regime on three elliptic curves over F_25, the genus-2
   curve G2F5 over F_625 and a genus-2 Carlitz curve over F_729 (P¹ as a sanity check; the two genus-2 curves over F_49 lie below
   BS's threshold).
2. **The positivity step transfers to Z; it does not point the right way (E, PROVED / CITED-READ).** On Spec Z-bar, Lemma Z
   specialises (one way) to "a non-zero integer divisible by N has |·| ≥ N", and to WALL-7 I's (L0-b) (E rev 3 :19, :55, :64).
   Transcribed faithfully (counted points ↔ primes ≤ x, x₀ ↔ ∞; an ANALOGY that is load-bearing), the three uses become a
   vanishing statement, a tautological dimension count, and an UPPER bound kθ(x) ≤ a in Chebyshev's direction; S10 becomes either
   circular or, matching Chebyshev only loosely, his level-1 identity (lim inf ψ/x ≥ 0.92129). **The lead's Addendum-4 conjecture is refuted as to the cap,
   relative to the faithful dictionary: nothing in BS-minus-Frobenius, faithfully transcribed, is capped by CORE :26–27.** The
   one-variable, level-0 cap applies only to the swapped construction, which is Gelfond–Schnirelman's own.
3. **The missing pieces over Z (B, a literature survey result, not a theorem).** No construction on record supplies together
   (i) a Riemann–Roch at a scale where it bounds ψ, with degree separate from scale, (ii) a Frobenius whose RELATIVE fixed set
   carries a ψ-type count, and (iii) a non-circular genus unbounded and e^{o(log x)} along the scales. The only theorem nearby,
   Borger's Non-example 2.9 (no Λ-structure on a smooth proper curve of genus ≥ 1 over Z[1/M] with lifts at every p ∤ M), reaches
   none of the Connes–Consani or Arakelov objects. In E's terms the escape steps are S5+S7 (Frobenius vanishing; OPEN, no candidate
   on record), S10 with an exact total independent of π(x), and S11 (amplification). Over Z a one-sided bound already reaches zeros for ζ
   by Landau's theorem (E rev 3 :174, :181; bb's N4), so S11 is not the only route to zero positions there; S10's role over Z is
   the Siegel problem.
4. **The comparison route (D).** RR-square shares BS's sign mechanism but neither implies the other; under KT-FF1 v2 it "has the
   5a shape; 5b does not apply; not a KT-FF1 candidate". Lemma S step 2: no character twist of the single orbit keeps g8's span
   Cartier (PROVED in D's memo, supports in general position; NOT verified by bb); on the compact models the graph classes become
   parallel fibres (checked by bb), so the form is degenerate and ζ-blind, confirming the 2026-10-12 prediction. It cannot separate ζ from DH.
5. **Calibration (C).** On genuine curves, Weil and BS hold on every pair checked; the FF fake breaks BS's own bound inside BS's
   regime (N₈ = 8964 > 6967, N₁₂ = 734670 > 535087, exact); any transcribed ψ-bound fails on DH and EP5 automatically, which names no
   step (EPQ2 is zero side only, COMPUTED and unvalidated).

## Calibration "kills no theorem" (KT-FF1 v2 as corrected by Addendum 6 E2; recorded by the lead)

- **On BS for curves: run on paper in A/anatomy.md §7 (:302–328), with C's exact witnesses.** Item 1: the three positivity uses are
  named (S4, S6, S8) and the lower bound comes from covers or the real-eigenvalue substitute. Item 2, function-field reading: the
  FF fake breaks BS's own bound in BS's regime (C: N₈ = 8964 > 6967, failing on 17 of 18 regime pairs to m = 40); A predicts the
  failing step as S1/S4 or S2, i.e. a step that uses the curve itself. Item 3, curve pair (genus-2 curve over F_3, FF fake): S8's
  truth value differs over F_{3^8}, and S1's definedness differs. Item 4: the genus is an exhibited input (S6, S9). Item 5a: the
  degrees are free at each scale. Item 5b's curve form: the genus is fixed along F_{q^m}. **BS passes every function-field item:
  the test kills no theorem.**
- **On Weil's Hodge-index proof: partly run.** Items 1 and 2 (function-field reading) on paper in B/ingredients.md's Weil-square
  rows (the FF fake fails at the X×X / Frobenius-graph step). Items 3, 4 and 5a for curves were not separately written; recorded
  as not run.

## Not verified (owed after the agent limit resets, 2026-10-21)

Lemma S step 2 §3 (monodromy argument) and §5 (Künneth bound, the [1, (1+1/p)²] range), per REVIEW_D's scoping; the Weil's-proof
calibration items 3, 4, 5a. Nothing in the verdict rests on them.

## What would change the verdict

A construction over Z with a relative-Frobenius-type operator whose fixed set carries a ψ-type count, a Riemann–Roch at the scale
where ψ is bounded with degree separate from that scale, and a genus that grows without bound but subexponentially in log x,
defined without the zeros; or an exact total independent of π(x) for S10. None is on record.

## Process notes

Kill-test amendments were shown to the user before use (Addenda 5, 6). Inherited files from the closed geometry and e9 sessions
were changed only as track D's §8 rows, by dated, append-only addenda with pre-edit copies, under Addenda 1–3 (Addendum 7 is the
PLAN note), verified in REVIEW_D. One intermediate revision (B a81e7ad9) lacks its own pre-edit copy; superseded, recorded.

Revision 1 of this gate applies bb's REVIEW_GATE0 (md5 a0a3e1cf) GF1–GF5 and GW1–GW5; pre-edit copy out/gate0_pre_rev1.md.

# WW-1 gate 0: Weil positivity window by window (lead, session e4, 2026-10-17) — DRAFT rev 1 (bb's REVIEW_GATE0 973b1e4d GW1–GW9 applied); rev 2 (2026-10-17, lead): W1 row moved to its new version of record dbdd71d9, item 5(a) scored; pre-edit copy gates/out/gate0_pre_rev2.md (e289bac7); rev 3: bb's delta-check fixes 1–2 (REVIEW_GATE0 76045c89), pre-edit copy gates/out/gate0_pre_rev3.md (cdbcb8e7). The verdict is unchanged

conjecture1_proved = False. All the work is AI work. Nothing here is progress on RH. Reviews are AI reviews by bb (the Riemann
Auditor), NOT operator read-backs, done by bb alone (account weekly agent limit) and scoped as each record states.

## Verdict

**NO.** No candidate inductive step passes KT-WW1 v2. The stop rule (lead's design choice) fires: no candidate passes items 0, 1, 2,
3 and 6 jointly on paper (W2 §6b). The common failure is item 3. The verdict rests on W2 §6b's on-paper scoring. W2's tolerance law (the window
pins the old prime comb to relative precision m(L+δ)/O(1)) is COMPUTED and unreviewed and is offered only as the reason item 3 fails,
not as a basis for the verdict.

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

KT-WW1 v2: ww1/PLAN.md (file md5 3ccd8fee) Addendum 2 (heading "## Addendum 2 (2026-10-17, lead): KT-WW1" to the line before Addendum 3, md5
ec956c56) as corrected by Addendum 3 (erratum Ew1; heading to EOF, md5 78e02a7e). Both user-approved 2026-10-17; recorded by bb
(REVIEW_KTWW1.md 46a9f272). The original section :48–72 (md5 e027b674) stands above them as written. Provisional label KT-WW1; to be
numbered at the next KT index cut.

## Memos of record

| Track | Memo of record (md5) | Record (bb) |
|---|---|---|
| W1 crossings | crossings.md dbdd71d9 (541 lines), recorded 2026-10-17. It carries the 79b2715d content (preserved at W1/out/crossings_pre_v3.md) plus §10, the certified ζ upper bounds for item 5(a) (43 rows, rounded up; the W1-6 row at L = 0.346573 bounds λ_min(log 2/2)), and T16. Line citations below (:48–49, :104–107) are unchanged between the two versions (checked by the lead) | REVIEW_W1.md 0f32c50f, scoped: the 79b2715d content as recorded; §10's round-up column, all 43 rows against their balls; the witnesses at L = 0.5, 1.0, 0.346573 re-certified by bb at 2048 bits; T16 |
| W2 the Hecke step | W2/hecke_step.md 5902abd8, 483 | REVIEW_W2.md 902f9fb2, scoped |
| W3 the margin's law | W3/margin.md 57e5a0df, 524 | REVIEW_W3.md c16ccc89, scoped |
| W4 bank the next window | W4/window.md d1887560 (certification engineering; not judged by the kill test; same-session claims) | not reviewed, not granted |

## What the round established (the written negative)

1. **Where each fake breaks (W1; 27 CERTIFIED negative Rayleigh quotients, upper bounds on the crossing).** TW 0.358, EPQ2 0.4139,
   G's two Weil-form readings (Gdiv, the full-divisor form, at its single-pole step 0.5531; H, the zeros-only form, at its Ramanujan
   step 1.1295; crossings.md :48–49, :104–107), EP5 1.4939, Davenport–Heilbronn 1.75 (−7.17e−21, gate 3's
   vector re-certified; gate 3's onset 1.710–1.715 is COMPUTED). COMPUTED and unverified: five of the six cross at a
   low-frequency minimiser where one wrong-size coefficient enters, while DH alone crosses when its off-line zero near 85.7 becomes
   visible; and a "positive" value is trustworthy against a zero at height γ only if the basis size N ≳ γL.
2. **The perturbative method fails early (W3 Theorem W3.1).** The archimedean side plus the pole is positive only to about L = 0.3716
   (a float bisection, COMPUTED); it is CERTIFIED negative at L = 0.377 (bb re-ran the certificate: −0.0146); no "archimedean dominates the primes" inequality gives positivity past it. The prime part's operator
   norm is exactly √2·log 2/2 on the one-prime window (PROVED). By W3's account, the only perturbative Hecke cancellation is the identity
   POLE = MEAN + MFORM, with MEAN the prime number theorem's main term (W3; read by bb, not re-derived); what remains is the fluctuation
   ψ(x) − x.
3. **The margin lies below a doubly exponential envelope at every computed L (W3 Theorem W3.2; for all L, a sketch).** λ_min(L) ≤ W(h_L)/‖Φ_L‖² unconditionally (PROVED modulo
   admissibility of Φ and h_L), at most 16π⁴e^{9L}e^{−2πe^{2L}} at every computed L (PROVED as a sketch for all L; constant chase
   owed). The fitted law ln λ_min ≈ −(9 ± 1)·L e^{2L} is COMPUTED and CONJECTURED; the earlier exp(−57L²) and exp(−57.4L) are local
   tangents of it. ζ's margin at L = 1.5 is at most 2.3e−81: gate 3 §2's CERTIFIED Ritz value at N = 192, which W3 cites (margin.md :285–286)
   and nobody re-ran in this round; it extends to every L ≥ 1.5 by nesting (W2 Lemma 1).
4. **No inductive step (W2).** The larger window's form contains the smaller one exactly (Lemma 1, verified by bb); its new block is
   two prime-free windows coupled by the fluctuation dE, E(u) = 4 sinh(u/2) − Ψ(u). The Schur-complement route is an exact relabelling
   (Lemma 2, verified); the explicit −C(L) route is legitimate and content-free (verified); the C-shifted route fails at
   ‖B_pole‖ ≈ e^L√δ (closed form verified); the pole-absorbed route reduces to a uniform odd pole–comb cross bound, which forces E
   bounded only weakly against the boundary cross-correlations, the smoothed statement of RH strength (E itself is unbounded
   unconditionally, by Littlewood).

## Statuses

- Item 5(a) is scored on the record (rev 2). The test: a candidate's margin m(L) must not exceed W1's certified ζ upper bound (crossings.md
  dbdd71d9 §10, last column; e.g. m(log 2/2) ≤ 1.329321e−3, m(1/2) ≤ 9.334165e−7, m(1) ≤ 6.282776e−30). Per W2's table (hecke_step.md
  5902abd8, row 5): S_c′, S_c″ and S_C(L) pass 5(a) trivially (their m is −1 or −C(L) < 0); S_a′, S_sieve and S_b′ produce no m, so
  5(a) is n/a. S_b/S_K (W2's row: "pending W1 … class-against-class") has two readings. Read as a full-form margin, its m FAILS
  5(a) at every compared point: W2's own class values (out/grid_zeta.log, N = 40+2×10; 48+2×10 at 0.85) all exceed W1's
  certified upper bounds, 1.621e−5 > 1.615225e−5 at L = 0.45, 9.377e−7 > 9.334165e−7 at 0.50, 5.251e−20 > 4.285610e−20 at 0.85.
  Read as W2 defines it (the Ritz value of its own smaller class), it is not a full-form margin and 5(a) has no content for it.
  Either way no candidate is killed or rescued by 5(a), and no v2 verdict in W2's table changes (S_b/S_K is a relabelling, failing
  3, 6 and 7). Its role
  is the one Addendum 3 gives it: with Theorem W3.2 it rules out m(L) = C·e^{−cL} for all L.
- Logged, not blocking (for the owed W2 pass): W2 :72 says its inner block reproduces "the ladder's/HODGE-1's m(L) to 4 digits".
  The quoted values are W2's own m_A at N = 40+2×10 (grid_zeta.log :5), matching nothing in hodge1/ or the ladder (bb), and the claim
  fails at all three quoted points against gate 0 §2's N = 96 values: 1.621e−5 vs 1.6163e−5 at L = 0.45 and 9.377e−7 vs 9.3423e−7 at
  0.50 (third digit), 5.251e−20 vs 4.2856e−20 at 0.85 (22 %). Each W2 value lies above W1's certified bound, as a smaller class's
  Ritz value should, so nothing above depends on it; the anchor claim is owed to the W2 pass.
- The calibration set is NOT PASSED: W2 §6b ran none of its controls (TW, G, TWI-type, G-weight, the (L(s, χ_5), DH) pair, the hybrid), so
  calibration (i) is not established for any candidate.

## Not verified (owed after the agent limit resets, 2026-10-21)

- W1: the other 26 certificates; the λ_min scans; the zero-side splits; the resolution rule N ≳ γL; the perturbed-weight controls; its
  non-§10 additions in dbdd71d9 beyond bb's scope above.
- W2: the κ values, the tolerance law and the fake runs (no κ number is quoted here); the 4-digit anchor reproduction; Lemma 3
  term by term (item 4's "two prime-free windows coupled by dE" is Lemma 3).
- W3: Theorem W3.2's constant chase and the law fits; the γ₁ test; the scans and step-cost logs; the admissibility assumption in the
  radical bound; the POLE = MEAN + MFORM derivation (read, not re-derived).
- Gate 3's Ritz values (including the 2.3e−81 at L = 1.5).

## What would change the verdict

An inequality on Λ over [1, e^{2L+2δ}], from multiplicativity and integrality alone, controlling the boundary coupling
∫(g_in ⋆ w̃) dE to relative precision of the size of ζ's margin, with a margin defined without the zeros (W2, W3). The size
exp(−c·L e^{2L}) rests on W3's fitted law, which is COMPUTED and CONJECTURED; the unconditional fact is the radical bound. Any such step
must still pass KT-WW1 v2 items 0–7 and the calibration set. None is on record.

## Window extension (outside the kill test)

W4 (certification engineering; by the recorded 2026-10-11 decision it carries no information about the zeros): a staged pipeline
re-proves KWin2's L = 1/2 window at 9.3 GB instead of 19 GB, and reports a new kernel-checked full-class window 2L ≤ 1.05 (a
same-session claim, not reviewed, not granted); 2L ≤ 1.07 and 2L ≤ 1.098 are in progress. Local commits on lean/kwin3-window-log3. The
governing decision is gates/kwin2_one_prime_decision.md (2026-10-11).

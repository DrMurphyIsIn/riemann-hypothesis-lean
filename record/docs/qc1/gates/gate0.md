# QC-1 gate 0: the toric smooth-number model (lead, session e4, 2026-10-17) — RECORDED by bb at babd3fd6 (REVIEW_GATE0.md 14add722), verdict NO; revision history: rev 2 (rev 1 filled Q1 in, pre-edit copy gates/out/gate0_DRAFT_pre_q1.md, 8cf578fd; rev 2 applies bb's REVIEW_GATE0 c1e956ac G2–G8, pre-edit copy gates/out/gate0_DRAFT_pre_rev2.md, eed30c7c; rev 3 cites Q1 revision 1 (G1), pre-edit copy gates/out/gate0_DRAFT_pre_rev3.md, fcef2d79; rev 4 applies G9 and erratum Eq2, pre-edit copy gates/out/gate0_DRAFT_pre_rev4.md, f64624fd; rev 5 cites Q1 revision 2, pre-edit copy gates/out/gate0_DRAFT_pre_rev5.md, 0ea87872; rev 6 G1's record cell and the x = 3989 scope note, pre-edit copy gates/out/gate0_DRAFT_pre_rev6.md, 8a390722)

conjecture1_proved = False. All the work is AI work. Nothing here is progress on RH. Reviews are AI reviews by bb (the Riemann
Auditor), NOT operator read-backs, done by bb alone (account weekly agent limit) and scoped as each record states.

## Verdict

**NO.** No candidate passes KT-QC1 v2. The stop rule (lead's design choice; no user stop condition) fires through QC-0: no
candidate states a conclusion for ζ with anything PROVED about M_x → ζ. The stage-0 screen clause also fires (Q1 screen.md §6): no
primes-only truncation on the simplex passes the Lee–Yang screen (T1–T3 by theorem, QL2 and LY-1 Thm B, with a CERTIFIED
reproduction; T4/T5 fail whole-line real-rootedness at T = x by CERTIFIED far mirror-pair witnesses, and are real-rooted on the whole
strip only for x < Q). Where QC-b(iii) holds (the box models B1/B4; T4 at x < Q), no model's scale family passes QC-c on every window
tested; where QC-c's letter is met, it is met on short windows by a thin margin, at Gram-plus-a-few-primes accuracy (Riemann–Siegel
main-sum ceiling 0.01–0.07 where its zero counts agree with ζ's). QC-c is read with erratum Eq2 (PLAN.md Addendum 3, user-approved,
superseding Eq1): zeros matched in order, the parenthetical deleted, |N − N_M| a diagnostic only.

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

KT-QC1 v2: qc1/PLAN.md (file md5 ca4d871a) Addendum 1 (heading "## Addendum 1 (2026-10-17, lead): KT-QC1" to the line before
Addendum 2, md5 d1e74373; to EOF of the earlier file 28c7bbf1 it was 0c05da6a), user-approved 2026-10-17, recorded by bb
(REVIEW_KTQC1.md 8cbfaca3), as corrected by Addendum 3 (erratum Eq2: QC-c's matched-zero error with zeros matched in order, the
parenthetical deleted; heading to EOF, md5 03541ed4; the user's "Apply Eq2", 2026-10-18; bb's own error, REVIEW_KTQC1 a92f84e7), which
supersedes Addendum 2 (erratum Eq1, heading to the line before Addendum 3, md5 efc6ccf5; the user's "Replace it", 2026-10-17). The original section :47–76 (md5 19be03d0) stands above them as written.
Provisional label KT-QC1; to be numbered at the next KT index cut.

## Memos of record

| Track | Memo (md5, lines) | Record (bb) |
|---|---|---|
| Q1 screen | Q1/screen.md 8dd2d1d7, 594 (revision 2 on bb's REVIEW_Q1 b5685c2b and erratum Eq2, pre-edit copy out/screen_pre_rev2.md cdcd5a5a; revision 1 on REVIEW_Q1 7d3a75c3, pre-edit copy out/screen_pre_rev1.md f03f7774; pre-final copy out/screen_pre_final.md 7c4a485b; the supplementary zeta_y2 rows are PARTIAL, 10⁶ T4/T5 still running, stated not to affect the decisive reading; 10⁵–10⁶ T4/T5 real counts COMPUTED) | REVIEW_Q1.md 26fb9b45 (Q1 8dd2d1d7 recorded) |
| Q2 toric combinatorics | Q2/toric.md 607bf54f, 440 | REVIEW_Q2.md 988de355 |
| Q3 theory and mechanism | Q3/theory.md 72985910, 569 | REVIEW_Q3.md 2e0dc809 (errata R1–R4) |
| Q4 density and product step | Q4/density_product.md bc450fee, 535 | REVIEW_Q4.md 00718e14 (errata R1–R2) |

## What the round established (the written negative)

1. **The design's two halves are two different objects (Q3, Q4; PROVED, elementary).** A Kurasov–Sarnak functional equation
   forces the polynomial's support into a divisor box: every supported n divides one top integer n_top (Q4 Prop 2; Q3 Lemma 1(b);
   bb's QL1 independently, unrefereed). So the design's simplex P_{x,y} (all y-smooth n ≤ x) admits no Kurasov–Sarnak pair for
   x, y ≥ 3, and QC-b reading (i) is refuted on the design's own polytope. The Riemann–Roch / genus polytope and the Lee–Yang
   polytope are different polynomials' supports, and no Bombieri–Stepanov-shaped mechanism can take one from each (Q3 §3.2: one
   support per polynomial; the only zeros ≤ poles on the model is the saturated KS count; the genus belongs to the actual
   hypersurface; the box is pinned to the scale). QC-b reading (ii) rests on LY-1's Thm B and ACV Cor 3.3, with bb's QL2
   (unrefereed) for the general Dirichlet-polynomial statement (Q1 §1.5 re-proves QL2's statement independently: a second
   derivation, not a referee audit); reading (iii) is not a quasicrystal.
2. **The Lee–Yang regime and the regime that resembles ζ are disjoint (Q3 Lemma 1, PROVED).** Kurasov–Sarnak shape needs
   log lcm(supp) ≤ log(t/2π), i.e. t/2π ≥ x^{π(y)}e^{−θ(y)} for the smooth support; approximating ζ at height t needs about
   √(t/2π) terms (AFE). The three
   boundaries on record (y ≲ log t; LY-1 Thm C's (log t)²/16; Gonek–Hughes–Keating's (log T)^{2−ε}) agree only up to a power of log t.
3. **Density and fluctuation (Q4, PROVED).** A Kurasov–Sarnak model's line count is log(n_top)·T/2π plus a bounded term for
   self-dual pairs ((S_F + S_G)/2 for general pairs; a bound only without an FE), with no T log T term; matching ζ needs a family
   x(T) ≍ T/2π, which is in-sample under QC-a, and the Γ-factor terms are fitted, not derived, in the KS-shaped variant (Q3 R1: the
   Hardy form with χ derives them). Q4 Lemma 3: the prime content of any such model at height T is at most log log log T + O(1),
   against the log log T variance of S(T) (Selberg, FROM MEMORY): every Kurasov–Sarnak-pair model misses ζ's fluctuations (the comparison is bb's sketch, Selberg FROM MEMORY; Lemma 3 itself is
   PROVED and bounds only the prime content).
4. **The product step exists and is RH-blind (Q4, Q3).** "The archimedean-free part is multiplicative" fails for
   Davenport–Heilbronn (a(2)a(3) = −κ² ≠ a(6) = 1) and EP5, holds for L(s, χ) with DH's own character (χ(2) = i), and G fails at its
   own axiom. But products of Euler factors are Lee–Yang only on Re s = 0, a truncation's zeros are cancellation zeros at the step
   that destroys the product, and the step holds only where the model does not resemble ζ: QC-d fails v2's same-regime clause.
5. **The toric ingredients (Q2, Q3).** Borger gives commuting Frobenius lifts but no fixed set counting primes; on the Kronecker
   line ψ_p is t ↦ pt. The smooth-number polytope has an irrational fan: no toric variety, no Riemann–Roch; its lattice hull has
   toric Riemann–Roch but L_Q(m) ≠ Ψ(x^m, y), so degree is tied to scale (FF-1's piece (i) again). De Bruijn's constant for
   Ψ(x, log x) is log 4 (PROVED from Hildebrand–Tenenbaum Thm 1.4, CITED-READ). For y = c·log x with c < 1, the interior-point count
   grows like e^{(H(c)+o(1)) log x / log log x}: a count in FF-1's window, proved without the zeros, new on the record. But it is not
   the genus of M's own Riemann–Roch, and the invariant a Weil-type bound counts, the middle Betti number, is about n!V(Q) = x^{c−o(1)}
   (Khovanskii Thm 2, READ): the genus that fits the window is the wrong invariant. At c = 1 the count oscillates (via Littlewood,
   which uses the zeros); for c > 1 it vanishes. Item 5b FAILS at every c.

6. **The stage-0 screen (Q1; CERTIFIED where stated, unreviewed until bb records it).** On the simplex S_{x,y}, x = 10³–10⁶:
   T1–T3 have 0 zeros on σ = 1/2 in all 24 ζ windows and 72 control windows (CERTIFIED, Arb), every zero off-axis, counts
   (b − a)W/2π within 1. The Riemann–Siegel-phase models T4/T5 are real-rooted near the line for ζ at every scale at y = ⌊log x⌋ (no
   off-axis zero with |σ − 1/2| < 1.4; at y = ⌊2 log x⌋ there are off-axis zeros at 1.08–1.34) but carry (H/2π) log(x/Q) far mirror pairs at T = x (CERTIFIED witnesses, e.g. 1.9575 + 1004.149i). For
   x < Q, T4 is real-rooted on its whole strip (CERTIFIED on every window tried) and matches ζ's zeros at 0.18–0.23 mean / 0.41–0.76
   max spacings by nearest-neighbour error (in order, per Eq2: 0.416–0.758, the letter met on 1 of 4 windows; the nearest-neighbour
   0.414 at x = 1000 was an artefact, 0.560 in order), against Gram's 0.22–0.26 / 0.65–0.83 and the Riemann–Siegel main sum's 0.01
   (where its counts agree with ζ's). So QC-c's
   letter (max below 1/2, zeros matched in order per Eq2) is met on some short windows by a thin margin: each T4 family at T = x
   (y = ⌊c log x⌋, c = 1, 2, 3) passes 5 of 7 windows in bb's in-order check, and every family fails at A 10⁴, where the models
   carry 1–4 extra zeros (REVIEW_Q1 b5685c2b; reproduced by Q1's own q1_inorder.py on all 35 entries to three decimals); in order the
   box models meet the letter on 0 of 8 windows (B1) and 2 of 8 (B4), and T4 at x < Q on 1 of 4 (ζ only; these in-order values are
   Q1's, not re-checked by bb; at AFE x = 3989, T₀ = 10⁸, the reference is the uncertified RS main sum, 51 zeros against T4's 52
   and Gram's 53, possibly a reference miss, so x < Q is 1 of 3 determined windows plus 1 undetermined). No scale family passes on every window tested, and the accuracy is
   Gram-plus-a-few-primes, not ζ-level. Primes ≤ y explain 36–45 % of Var S(t), and QC-c worsens with x at y = log x, as QL4 (bb's
   unrefereed sketch) predicts. The controls χ₅ and χ₅odd behave exactly as ζ
   (twist-blind); DH and EP5 have near-line off-axis zeros. That separation comes from Lemma 1 (the single Euler product keeps D₁
   zero-free right of 3/4), which is LY-1's Theorem C, not a named step of a Lee–Yang argument on the simplex. The box model B1
   separates ζ from its own twist χ₅odd (6 off-axis at M = 1584, 0 for ζ): a positive-coefficient effect, the opposite of QC-e.

**Calibration set: NOT PASSED.** No mechanism on record runs on the zoo; Q1 did not run G, EPQ2, TW or the FE-less fakes.

## Errata carried from the records (no verdict moves)

- Q3 R1: QC-a per variant (Hardy form met; KS monomial variant NOT met). R2: KT40's reason is Thm C's criterion S_3 = 6.348 >
  log(t/2π) = 5.090. R3: TW's first failure is at M3 (wrong axiom). R4: Thm B is proved for partial sums F_N; its argument
  transfers to smooth truncations but is not written; the KS lasso fails before its Lee–Yang step.
- Q4 R1: TW's first failing step is stated two ways (LY2's self-dual clause, the wrong axiom, versus LY5, the FE step); the lead
  reads it at the earlier step, LY2 (a local-root condition, the wrong axiom), consistent with Q3 R3. R2: citation lines :144–146 / :177 and :181–182.

## The design's corrections, on the record

D1–D5 of KT-QC1 v2 (Borger part (a) only; density about π(y)·log x/2π; "group", not "lattice"; read sources in LY-1 A; the Bohr
lift diverges on the critical torus), and Q3's C1–C7, including that the density coincidence was tautological.

## Not verified (owed after the agent limit resets, 2026-10-21)

bb's QL1 and QL2 (bb's own lemmas; independent referee needed); Q1's certification post-pass for the 10⁵–10⁶ T4/T5 real counts
(q1_certify_sc.py written, not run) and the remaining zeta_y2 rows; Q1 did not run G, EPQ2, TW or the FE-less fakes (§7); Q1's Arb
certificates, checked in-session only (bb spot-checked one witness root and one float sample); the QC-c reference zeros above 2·10⁶
(Riemann–Siegel main sum) and the unmatched zero at 10⁸; QL2's second, independently written proof (Q1 §1.5), which is not a referee; the Selberg-variance comparison in Q4 Lemma 3's reading;
Khovanskii's genus formula details beyond Thm 2 as READ by Q2.

## What would change the verdict

A model defined from primes and archimedean data only whose Lee–Yang property and resemblance to ζ hold in the same scale regime,
with a stated, proved convergence M_x → ζ; or a toric invariant that both fits FF-1's window and is the one a Weil-type bound counts.
None is on record.

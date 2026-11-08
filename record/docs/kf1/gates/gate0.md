# KF-1 gate 0: the Krein layer flow (lead, [session id], 2026-10-18) — RECORDED by bb at 4b2c9313 (REVIEW_GATE0_KF1.md d4e3a651), verdict NO; revision history: rev 2 (rev 1 filled K1 v3 in, pre-edit copy out/gate0_DRAFT_pre_k1v3.md, aeb18bb4; rev 2 applies bb's REVIEW_GATE0_KF1 82dd1049 GK1–GK4, pre-edit copy out/gate0_DRAFT_pre_rev2.md, 8c78a48d)

conjecture1_proved = False. All the work is AI work. Nothing here is progress on RH. Reviews are AI reviews by bb (the Riemann
Auditor), NOT operator read-backs, scoped as each record states.

## Verdict

**NO.** No candidate passes KT-KF1 v2. K1's fourteen natural invariant regions each fail a named item on paper (item 8 below),
and K1(f) shows that any kick-step invariant needs the data at the precision of S_K's tolerance law (item 5). The round stops on K1, by the user's ruling of 2026-10-18
(option (A), "Stop now on K1", on bb's recommendation, REVIEW_K1.md 7f255cbe): stop clause (b) fires for the natural invariants
that fail item 3 (relabellings), and clause (d), included by the user, is reached in substance — K1(f) shows the flow's relative
conditioning with respect to the data is 1/λ_min (PROVED, F2), so a kick step needs the atoms at the relative precision of S_K's
tolerance law, W2 §3's wall. Clause (a) did NOT fire: the kick is localised, exactly at the touched entries (K1 K3). No K0 was run
(optional under (A)); K1's v1 step-class reflection coefficients belong to an unconverged relaxation and are not evidence about
flow coordinates (bb's K1-B1).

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

KT-KF1 v2: kf1/PLAN.md (file md5 7241041a) Addendum 1 (heading "## Addendum 1 (2026-10-18, lead): KT-KF1 v2" to EOF,
md5 b527e998; in-force text out/KTKF1_v2_in_force.md 2c06229f), user-approved 2026-10-18 with clause (d) included, recorded by bb
(REVIEW_KTKF1.md 78130fde). The original §1–§4 (v1, f9bda9f2) stand above it as written. Provisional label KT-KF1; to be numbered at
the next KT index cut.

## Memos of record

| Track | Memo (md5, lines) | Record (bb) |
|---|---|---|
| K1 literature and derivation | K1/theory.md 3173ddec, 791 (v3: bb's K1-B1, K1-B2, labels, wording, row map; pre-edit copies out/theory_pre_v3.md = v2 da5b16b5, out/theory_pre_v2.md = v1 5f5d059a) | REVIEW_K1.md c60ea740 (K1 3173ddec recorded) |
| K0 measurement | not run (optional under the user's ruling (A)) | — |
| K2 candidates | not run; K1's invariant table is the candidate list on paper | — |

## What the round established (the written negative)

1. **The record already held the discrete object (KT-KF1 v2 §A).** The bump-translate Gram is exactly Toeplitz, and Levinson's
   recursion on it is W2 §3's S_K (Krein / Carathéodory–Fejér form), "not a mechanism; the right coordinates for the barrier". The
   function-field analogue is e9's Krein positions filter (866a6eba). KF-1's possible additions were a propagated invariant and
   continuum canonical-system coordinates.
2. **The frame (K1 E5; PROVED in W1's normalisation, with Suzuki CITED-READ).** W is not a Krein accelerant: its archimedean kernel is
   −1/(2|u|) in the finite-part sense (K(u) = 1/u + 1/2 + O(u)), Fourier transform ~ log|t|, and ζ's screw function is
   g ~ ½|t| log|t| (Suzuki 2606.09096 (2.2)). The applicable continuum frame is Krein's screw-function class and de Branges chains:
   POS(L) ⇔ the chain exists to type L (Suzuki 2206.03682 Thm 1.3, Prop 3.1, with K1's one-line mean-zero lemma).
3. **The kick is a kink (K1 K2; PROVED under a simple bottom eigenvalue, through the dilation per bb's K1-B2).** λ_L is continuous
   across L = (log m)/2 (Suzuki 2606 Thm 1.3; Bombieri Thm 5); the atom changes the slope by −4Λ(m)m^{−1/2} g(L)g(−L)/‖g‖², lowering
   the even sector and raising the odd. In the Toeplitz discretisation the kick is exactly Verblunsky's formula, i.e. S_K's CF
   interval (K3; to all printed digits); its normalised size shrinks like 1/log(1/h) (c₀ ~ log(1/h) PROVED; ε ~ log(1/h) COMPUTED).
   Fakes cross 1–13 steps after an atom's entry, never at it: an offset-against-excess law, not a jump (KF-B7).
4. **Between kicks (K1 A4).** The prime-free (archimedean + pole) flow leaves positivity at 2L ≈ 0.743 (W3; K1 0.740); with the
   kicks received, ζ stays positive between kicks. The p = 2 kick, which raises the odd sector, carries positivity there.
5. **The precision law in flow coordinates (K1(f), the deciding answer).** PROVED: v_edge² ≤ λ_min/ε (F1); dε_n/dt = −ã^T Σ ã with
   ‖ã‖² ≤ ε/λ_min, so the radius's relative conditioning is ‖Σ‖/λ_min (F2); room/sensitivity is the λ_min tolerance at first order
   (F3). COMPUTED (h-scaled B-splines, exactly Toeplitz, mpmath 50–60 digits): the CF radius is tame and decays only geometrically
   (2.3e−3 to 9.6e−5 for L = 0.54–0.80) while m(L) collapses doubly exponentially; the conditioning bound is attained within a
   factor 1.8–2.6 at every window where the class is within 4× of the certified margin (L ≤ 0.75); the exact class tolerances (Λ(2): 2.0e−5, 2.4e−7, 5.0e−11 relative at L = 0.54, 0.60, 0.70)
   match X3's CERTIFIED tolerances to within the class factor 3–4 (h = 0.02) and 2–3 (h = 0.01). X3's certified combs (Λ ≥ 0, prime-power support, exact
   positions and every pointwise PNT bound kept, by Lemma P) run normally to the penultimate step and blow up at the last one with
   no precursor (κ = 1.001–1.008). So "the coefficient stays finite" is POS(L) itself and is decided at precision τ(L).
6. **Knock-out (K1 F4; PROVED as a structural statement: items 5 and 7 read literally, not a theorem about arbitrary R).** An R preserved by the evolution and the later kicks can eject a
   perturbed control only at that control's own kick step, where its state differs from ζ's by O(t × overlap/ε) → 0 at onset; R's
   margin there must be at most τ of a FUTURE window — a look-ahead (item 3(i)). The only look-ahead-free R ejecting all of X3's
   combs is the exact ζ data, with zero margin.
7. **Negative squares (K1 N1).** κ_L ≤ N_off, with equality for large L when N_off is finite (Bombieri); "κ_L(ζ) = 0 for all L" is
   RH (the conclusion), and it is the same statement as e9's function-field filter, modulo Krein–Langer (FROM MEMORY).
8. **The invariant table (K1 (e), 14 rows; each scored on paper against KT-KF1 v2, bb's mapping).** K1 v3's row map (bb's mapping): item 3(i)/(ii) for #1,
   #2, #5, #6, #12; #4: item 3(ii) at the kick, 6(c) uniformly; #7: item 6 / 3(ii); #8, #13: item 3(iv); item 0 for #2′, #9, #11,
   #14; #3: item 0 at fixed h, 3(iv) in the limit; #10: item 0. Every row is a relabelling, automatic
   (the continuum Krein state space has no boundary; Denisov Lemma 3.6, Thms 4.1–4.2), false for ζ, or RH-strength. The one
   explicit flow, Suzuki's Ψ(t) = ∫₀ᵗ E_W2 + archimedean terms, has Ψ ≥ 0 ⇔ RH (Suzuki Thm 1.7): a one-sided integrated PNT bound at
   the √x scale; as an R it fails item 0 (one direction; only its global form is RH).

## Statuses

- Stop clause (a): did NOT fire. Clause (b): fires for the item-3 rows. Clause (c): not reached formally (K2 not run); the item-0
  rows (#2′, #3, #9, #10, #11, #14) are covered by clause (c)'s content on paper, with K1's table as the candidate list, which the
  user's ruling (A) accepts. Clause (d):
  reached in substance through K1(f) (F2, F3, F4); K1's data do not show it in the v1 step class, which is a relaxation.
- **Calibration set: NOT PASSED.** No mechanism exists to run on it.

## Not verified (owed after the agent limit resets, 2026-10-21)

K1's de Branges chain axioms (not written out); the simple-bottom-eigenvalue hypothesis of K2 beyond small L; the K4 Hamiltonian
jump outside Suzuki's range; Krein–Langer's indefinite continuation theorem (FROM MEMORY; paywalled); Lagarias 2006 (not obtained);
K1(f)'s spline numbers and the comb spline flows (mpmath COMPUTED, not Arb); K1's class-against-class comparison with X3 (now reviewed
by bb; COMPUTED, not certified); the Suzuki citations (sampled by bb from K1's extracts); the h = 0.01 refinement (done: at L = 0.75 the conditioning factor is 2.5 and the class within 3× of X3's certified tolerance; at
L = 0.80 the class is still 42× from U_L and the factor widens to 75, so F2's "attained within 1.8–2.6" is stated for L ≤ 0.75 only).

## What would change the verdict

An a-priori bound on the canonical-system (de Branges) coefficient that prevents blow-up and is provable from arithmetic data at
moderate precision. K1(f) shows the flow's conditioning is 1/λ_min, and X3's certified combs blow up with no precursor, so any such
bound must use the atoms' exact values and positions to the precision τ(L) (KT-KF1 v2 item 4) — the number W2 could not produce
without the zeros. None is on record.

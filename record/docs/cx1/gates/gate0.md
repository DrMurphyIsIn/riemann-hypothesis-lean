# CX-1 gate 0: the WW-1 crux, attacked directly (lead, [session id], 2026-10-18) — DRAFT rev 2 (rev 1 filled X4 v8 in, pre-edit copy out/gate0_DRAFT_pre_x4v8.md, 01552d67; rev 2 applies bb's REVIEW_GATE0_CX1 0a1e8186 G-B1–G-B3 and wording, pre-edit copy out/gate0_DRAFT_pre_rev2.md, 5bf9d759)

conjecture1_proved = False. All the work is AI work. Nothing here is progress on RH. Reviews are AI reviews by bb (the Riemann
Auditor), NOT operator read-backs, scoped as each record states.

## Verdict

**NO.** No Type (A) class theorem over a non-collapsing class and no Type (B) uniform ζ-only inequality, with 2L₁ in T1, T1b or T2,
passes KT-CX1 v2. The stop rule fires (X2, RECORDED): no candidate passes items 0–6 and 8 jointly on paper, including item 5 and the
calibration run, and the round's output is X4's obstruction, in the class form only. The common failures are item 0 (banking), 1, 5
and 6; items 1 and 6 fail by absence of an argument, not by a proof of impossibility (X2 §7).

**Scope sentence (KT-CX1 v2, PLAN.md :206–209, user-approved, quoted verbatim):**

> **Scope sentence (CXK3; approved by the user, 2026-10-17).** The barrier method refutes only arguments whose premises a certified fake
> satisfies. It cannot refute an inequality that uses ζ's exact data (a(n) ≡ 1, Λ), which no fake satisfies. So CX-1 can deliver
> "no inequality whose premises are properties shared by a certified fake in C_P reaches past B(P)", and it can NOT deliver the
> unqualified "no multiplicative or integrality inequality can". The gate will not report the class form as the unqualified one.

**The full obstruction of §D is NOT reached.** Nine lattice nodes keeping Λ ≥ 0 and the Γ-FE have no fake on record and no collapse
theorem read (X1b, X4 §5.6); the obstruction branch's item (d) is therefore not met for "every structural P", and this gate does not
claim it.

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

KT-CX1 v2: cx1/PLAN.md (file md5 e45cf3fa) Addendum 1 (heading "## Addendum 1 (2026-10-17, lead): KT-CX1 v2" to the line
before Addendum 2, md5 b9c75b57), user-approved 2026-10-17 and recorded by bb (REVIEW_KTCX1.md); with Addendum 2 (errata approval,
md5 47be4bc2), Addendum 3 (erratum Ec1: c* is the two-sided interval I_L = [c_lo, c_hi]; md5 ec46f0ed, with the unapproved sentence
struck) and Addendum 4 (erratum Ec2: "Ramanujan" is a(n) ≪ n^ε per CORE, the growth clause is not a lattice property; heading to EOF,
md5 7f2147d6), each user-approved and recorded (REVIEW_KTCX1.md 3e5405a1). The original §1–§5 stand above them as written. The early
start of X1a/X1b/X3 before the QC-1 gate was user-confirmed and is noted in REVIEW_KTCX1. Provisional label KT-CX1; to be numbered at
the next KT index cut.

## Memos of record

| Track | Memo (md5, lines) | Record (bb) |
|---|---|---|
| X1a one-prime interval and two-prime region | X1a/cstar.md 4cd6221f, 560 | REVIEW_X1a.md c3334050 (with a post-record note) |
| X1b membership table and lattice | X1b/lattice.md 04279fc6, 460 | REVIEW_X1b.md ba7e4e2f (with a post-record note) |
| X3 precision ledger | X3/ledger.md 69be69f9, 405 | REVIEW_X3.md 2de8754c |
| X5 admissible comb body and rigidity | X5/rigidity.md b579e2c9, 646 | REVIEW_X5.md 248662d2 |
| X2 candidates and paper scoring | X2/scoring.md 73bd2984, 520 | REVIEW_X2.md 36fe23d0, now af52f6a8 (with a post-record note) |
| X4 obstruction | X4/obstruction.md 97f38c8d, 1040 (v8: bb's X4-B1–B6 and wording; pre-edit copy out/obstruction_pre_v8.md = v7 c0f5cd1c) | REVIEW_X4.md fadc3a31 (X4 97f38c8d recorded) |
| bb's arb re-certifications | [auditor's tree]/review_cx1/recert/RECERT_CX1.md ae836a7c | (bb's own record) |

## What the round established (the written negative, class form only)

1. **The reading (PLAN §2; KT-CX1 v2 §C).** Certifying ζ's form at one window is banking (KT-WW1 v2 item 6). The contentful reading of
   "an inequality that beats the radical bound beyond 2L = 1.07" is a class theorem CT_P(L₁), or a ζ-only argument uniform in L. The
   reach lemma (PROVED, trivial): a certified fake in C_P crossing at L_F bars CT_P(L₁) for L₁ ≥ L_F.
2. **The binding precision (X3, RECORDED).** It is ζ's certified margin U_L (W1 §10), which is 10⁷–10¹⁶ times smaller than W3's
   radical envelope on the T2 grid: beating the radical bound is necessary and far from sufficient. Positivity pins Λ(2) upward to a relative
   tolerance of at most 6.3e−6 at L = 0.54, falling to 1.2e−28 at 2L = 2 (CERTIFIED upper bounds, X3 Table 2, not re-run by bb; bb
   re-certified certificate (a) at 0.54/0.549 and X1a's pinning at both T1 ends, RECERT_CX1). The downward room is 18–26 times larger.
3. **Theorem T1 (X1a, X3, W3 C1; RECORDED; both ends re-certified by bb).** At T1 the admissible set of c(2) is an interval (Ec1); in
   ζ's frame it collapses onto log 2: log 2 + [−1.19e−4, +6.5e−6] at 2L = 1.07 and log 2 + [−5.6e−5, +2.15e−6] at 2L = log 3 (outer
   bounds CERTIFIED; the ends at L = 0.535 and 0.5493 re-certified). Arch + pole alone is indefinite on the odd block from L = 0.38, so
   c_lo > 0. Any class theorem at T1 containing ζ is POS_ζ(L₁) in ζ's frame (banking: integrality and "unramified at 2" pin the image to
   ζ's point) plus positivity statements over other frames that say nothing about ζ (window GRH for Dirichlet characters, outcome D(3);
   "degree 1 + Ramanujan + Γ-FE" is not even a positive class at T1 below the COMPUTED thresholds q ≈ 8.75 (even) / 5.15 (odd),
   with CERTIFIED sign exclusions). The Ramanujan class without "unramified at 2" is FALSE at T1 (c(2) = 0 gives A_L, CERTIFIED indefinite from L = 0.377).
4. **Theorem P (X3, RECORDED; T1 windows re-certified).** No inequality whose premises admit the comb Λ + 2^{−k}δ_{log 2} proves POS(L) at
   any L ≥ 0.4. Lemma P (PROVED, constant-free): every pointwise PNT bound valid for ζ on [1, e^{2L}), 2L ≤ 2.07, admits Λ + tδ_{log 2}
   for 0 ≤ t ≤ 5 − log 60 = 0.9057. Brun–Titchmarsh and Selberg's sieve admit Λ(2) = 2 log 2; the large sieve and Montgomery–Vaughan are
   sign-blind. Gaps from 10⁵ (T1) to 10²⁹ (2L = 2). The only inputs below the margin are exact (unramified at 2, Λ(4) = Λ(2), Λ(6) = 0),
   and they reduce dimension, not precision; the first is banking.
5. **Theorem Λ, the barrier map (X1b, RECORDED, under Ec2; barred nodes re-certified by bb).** The Γ-FE is read per CORE :13/:18 (Selberg-type, singularities left to S): 9 undetermined nodes, 8
   under X1b §1's divergent wording (no erratum). Every node dropping Λ ≥ 0 is barred at
   L ≤ 0.3467188 (2L = 0.69344) by F_z = ζ(s)(1 + z·2^{−s} + 2·4^{−s}), z ∈ ℤ, |z| ≥ 3, z ≠ −3, which fails exactly one lattice property
   under Ec2, with infimum exactly log 2/2 (PROVED both sides). Every node dropping the Γ-FE is barred at L ≤ 0.363125 (2L = 0.72625) by
   F₂ = ζ(s)(1 + 2^{−s}) through I_L's upper end, and at L ≤ 0.377 by F₀ = ζ(s)(1 − 2^{−s}) through its lower end (X2; both in ζ's frame,
   frame-convention-dependent). {S, R} is barred at L ≤ 0.352344 (2L = 0.70469) in the full-divisor convention, and in the zeros-only
   convention at 1.129493 (2L = 2.259) by Gdiv's zeros-only form (= H's form). Degree 1 collapses to ζ for P* and {I} (Soundararajan
   2003, READ by X1b, checked by bb). For the nodes keeping E, Γ, S and R (P*, {I}, {N}, {N, I}), a degree-1 class theorem is about ζ
   alone or reaches at most 2L = 0.69344.
6. **What is open.** Nine nodes are UNDETERMINED: {E}, {S}, {R}, {E, U}, {E, I}, {E, S}, {E, R}, {I, S}, {I, R} (no fake on record, no
   collapse theorem read). Degree 2 is open fake-free (quadratic ζ_K: a GRH-type, Siegel-routed statement, D(3)) or undetermined.
7. **The candidates (X2, RECORDED).** Type (A): A1 (T1, node {E}), A2 (T1b, P* in degree ≤ 2), A3 (T2) each decompose frame by frame into
   POS_ζ (banking) plus frame-positivity over unknown members or over ζ_K (D(3)); Lemma M (PROVED): in degree ≤ 2, E + N + integrality +
   the local-root bound (derived inside E + N + R, PROVED-sketch, X2 §7) give a finite window image at p = 2. Type (B): transport across log 4 via Λ(4) = Λ(2)
   collapses (a comb satisfying the identity, inside X1a's needle, is CERTIFIED indefinite at 2L = 1.40 via X5's recorded d₂₄ chord);
   X5's radical functions give an upper bound, not an inequality, and are not a ζ-only input (they hold for any FE object); the sieve
   identity is W2's S_sieve, vacuous. Calibration (i) is passed by none.
8. **The positive content: rigidity (X5, RECORDED).** The admissible comb body S_L = {w : arch + pole − Σ w_n·atom_n ⪰ 0} is closed and
   convex, and nests in L. Near ζ's weights it is a thin slab across the Λ(2) direction, bounded by the even and odd ground states'
   half-spaces (COMPUTED; 226 CERTIFIED outer bounds). **Theorem (PROVED-sketch modulo W3.2's admissibility; unconditional; not
   ζ-specific):** (∩_L S_L) ∩ (w^ζ + c₀₀) ⊆ {w^ζ}, with equality iff RH: no finite perturbation of ζ's prime weights is positive on every
   window. The proof uses radical test functions with transform Ξ·p, which vanish at every zero wherever it lies; the density step is
   PROVED (bb). It holds for any object with a functional equation. It turns RH into an existence question; it bars no argument and it
   is not progress on RH.

## Statuses

- **Stop rule: FIRES** (X2, as worded: no candidate passes items 0–6 and 8 jointly on paper, including item 5 and the calibration run).
- **Obstruction branch (KT-CX1 v2 §E):** (a) P and C_P stated for every barred node; (b) membership PROVED property by property for F_z,
  F₂, F₀ and the full-divisor {S, R} member; for Gdiv, N rests on Lemma G0 (WALL-6 dictionary §4.2, CITED-READ by X1b, checked to
  k = 40); (c) met strictly (bb's arb re-runs, RECERT_CX1 ae836a7c) for Theorem T1 (both ends), Theorem Λ's barred
  nodes and Theorem P at the two T1 windows; NOT re-run: Gdiv/H at 1.129493, X3's other twelve windows, X1a's two-prime needle, X5's
  226 bounds, the remaining X1b witnesses; (d) NOT met (nine undetermined nodes).
- **Calibration set: NOT PASSED.** No mechanism exists to run on it.

## Not verified (owed after the agent limit resets, 2026-10-21)

The T1b/T2 certificates (track-certified, bb COMPUTED cross-checks only); X1a's two-prime needle; the conductor thresholds (COMPUTED,
class-restricted); Hamburger (read only via Perelli by X1b); Kaczorowski–Perelli (CITED-SECOND); X5's ν_n limit (CONJECTURED) and its
two-half-space model (COMPUTED at eight windows); Lemma B's admissibility step; Weil's criterion (CITED); the degree-2 lattice; Lemma G0 beyond k = 40; X2's degree-2 conductor
thresholds (COMPUTED); X1a's ball-Cholesky class-PD (class-restricted); TW's pole (ARB); bb's post-record notes on X1a, X1b and X2
(REVIEW_X1a c3334050, REVIEW_X1b ba7e4e2f, REVIEW_X2 af52f6a8), which leave those records standing.

## What would change the verdict

A class theorem over one of the nine undetermined nodes or over degree-2 ζ_K-type classes with 2L₁ past the target, passing items 0–6
and 8 and the calibration set; or a ζ-only argument, uniform in L, that uses ζ's exact data at the precision of ζ's certified margin U_L (X3) in both parity
ground states (X5) — which is what the scope sentence says this method cannot refute. None is on record.

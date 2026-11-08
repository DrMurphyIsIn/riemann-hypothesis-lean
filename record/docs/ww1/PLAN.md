# WW-1: Weil positivity window by window (lead, session e4, opened 2026-10-17)

Opened on the user's word, 2026-10-17: "What would you do next to prove RH. I want real progress toward the crux." and then
"Steps 1, 2, 3, and 4", approving the lead's four steps:
1. Find exactly where each fake's Weil form first goes negative.
2. Attack the step from one window to the next (the Hecke step).
3. Prove the margin's scaling law.
4. Kernel-check every window we win.

conjecture1_proved = False. All the work is AI work. Nothing here is progress on RH unless the gate says so, and the default
verdict is NO (CORE.md closure rule, quoted below).

## The object

Weil's criterion: RH holds iff Re W(g * g̃) ≥ 0 for every Weil test function g (on main: RvMBridge5 forward,
RvMBridge6–8 converse; rh_iff_poleFree_weil_semibounded, PFSemibounded.lean, #732). Restrict g to support in [−L, L] (u = log
scale). Q_L(g) := Re W(g * g̃) splits as archimedean part + pole terms − prime part, the prime part being the sum over
prime powers n ≤ e^{2L} of Λ(n) n^{−1/2} (g*g̃)(±log n). Positivity on window L, POS(L), is a theorem for each L we can
certify; RH is POS(L) for all L.

## Where we start (do not redo; cite and build on)

- **Prime-free window, full class with pole terms**: `KWin_Bridge.weil_positivity_prime_free_window`, 2L ≤ log 2 (main,
  3cd7a0877; node MM_weil_positivity_prime_free_window proved).
- **Past p = 2, full class**: `KWin2_BridgeHeavy.weil_positivity_window_half`, 2L ≤ 1 (fed5a6159; floors 4.5e−6 at L = 9/20,
  3.5e−7 at L = 1/2). Modules telperion/examples/rvm_bridge/lean/KWin2_*.lean.
- **Pole-free class to L = 5493/10000** (HODGE-1 1b-B, PR #710; ~19 GB per sector).
- **HODGE-1** (hodge1/, memory project_hodge1_one_prime): a structural proof of FULL positivity is NO-GO; the pole
  Schur scalar margin decays like exp(−57 L²) (1.2e−3 → 4.3e−8); Sonin route reaches only 0.39–0.42 (‖P_S θ(2) P_S‖ = 1,
  PROVED); on ĝ(i/2) = 0, positivity past L = 0.3716 needs p = 2's cross-sector help; exact one-prime identity
  re_weilForm_eq_archW_sub_prime for 2L ≤ log 3.
- **The margin is the zero sum** (memory project_prime_free_window): at 2L = log 2 the full-class minimum eigenvalue
  +0.00133‖g‖² equals the minimiser's Σ_ρ |ĝ(γ_ρ)|² (0.00130‖g‖² over 200 pairs). Exact u-space identity:
  Q(g) = poles + (ψ(1/4) − log π)‖g‖² + (1/2)∫∫|g(v) − g(w)|² k(v − w), k(u) = e^{3|u|/2}/(e^{2|u|} − 1).
- **Semibounded / semilocal** (#732): RH ⇔ the pole-free Weil form is bounded below; semilocal finite-S forms.
- **Krein positions filter** ([auditor's tree]/krein_filter/, inherited, FF-1 Addendum 3): fakes keep positive "delay" until an
  off-line zero is within ~0.05–0.1 of the line; DH delay +0.96 / +1.70 on lines 0.60 / 0.55; negative squares of the B_d
  Schur kernel = number of zeros right of σ (Krein–Langer, exact in 30 cases).
- **Fakes** (wall6/Q1/dictionary.md; ff1/C/harness.md and out/; external/berzai_dh/ certified DH zeros:
  84 off-line pairs to height 2000, census max σ = 0.89775 at t ≈ 2442.53; first 0.8085171825 + 85.69934849i).
- CORE.md v2026-10-15.11 and KT_INDEX.md v.7.

**A fact that shapes the round.** On a finite window, under RH, Q_L(g) = Σ_ρ |ĝ(γ_ρ)|² ≥ 0; an off-line zero contributes an
indefinite pair term. So POS(L) for a single L is roughly "no off-line zero detectable at resolution L", a zero-verification
statement. Steps 1, 3 and 4 measure and bank windows; **the crux content is step 2, an inductive mechanism that uses the
Euler product to carry positivity from L to L + δ for every L.** The gate judges step 2.

## The kill test (FIXED before any track starts; provisional label KT-WW1)

A candidate inductive step S, "POS(L) with margin m(L) ⇒ POS(L + δ) with margin m(L + δ)" (or any statement that propagates
Weil positivity to larger windows), PASSES KT-WW1 iff, in writing and before any claim about ζ:

1. **Explicit.** S is an explicit inequality: δ, m(·) and every constant are explicit functions, not existence claims.
2. **Non-circular.** m(L) and every hypothesis of S are defined, and their needed bounds proved, without the zeros of ζ and
   without any input of RH strength (a margin defined as the minimum zero sum, or "POS on all larger windows", is circular).
   Explicit-formula identities evaluable unconditionally on both sides are not circular.
3. **Uses the Euler product at a named step.** The step that carries positivity across the new prime powers uses the Euler
   product over the actual primes with non-negative integer local data (Hecke multiplicativity, prime-power support,
   Λ ≥ 0, integrality; NOT Ramanujan, which is G's axiom).
4. **Fails on the fakes where they break.** Run on DH, EP5 and EPQ2, S fails at that named step: the FIRST step whose
   statement is false (or construction undefined) for the fake, all premises true, shown by a certified or COMPUTED witness.
   Its failure is consistent with track W1's computed first-indefinite window L*_F for each fake (S must not "prove"
   POS(L) for a fake at any L ≥ L*_F). G control: S is defined on G and fails at its pole or Ramanujan step.
5. **Consistent with ζ and with every proved window.** S's hypotheses and conclusion hold on every window track W1 computes
   for ζ, and S does not contradict KWin, KWin2 or #710. "Kills no theorem."
6. **Not RH by relabelling.** S's iteration from the base window must not reduce to "RH ⇔ RH": the proof must not use
   positivity on any window larger than its conclusion.

PASS = all six, and the calibration set (below). PASS says nothing about correctness. **Stop rule:** if, at the first gate, no
candidate step passes items 1–3 on paper, the round stops and writes up the barrier, with track W3's scaling law as its
quantitative form. Changes to this section after 2026-10-17 are made only by a dated addendum, shown to the user first.

## Calibration (CORE.md :40–44, verbatim, v2026-10-15.11, md5 263fc7da)

> A mechanism "passes the calibration set" iff (i) run on each zoo fake it FAILS at exactly the axiom that fake breaks, with
> the failing step named (DH, EP5/EPQ2: no Euler product; TW: FE + continuation; G: single pole + Ramanujan; N8/ζ_A: real
> weights; BDR-deletion, PT2: no FE / support), and (ii) run on the quadratic ζ_K it is consistent with the verified zeros
> (Platt 2016; Watkins 2004; Lu–Zaman–Zhao 2026). An empty calibration set is never "passed". A gate's verdict is NO unless a
> kill test is passed by a mechanism that also passes the calibration set.

## Tracks (one agent each; memos under ww1/<X>/)

- **W1 (crossings).** For ζ and for the fakes DH, EP5, EPQ2, TW (and G if its Weil form is defined), compute the smallest
  eigenvalue λ_min(L) of Q_L on window [−L, L] as L grows, with the same discretisation for all, until each fake's form is
  indefinite. Report L*_F (first window where λ_min < 0) per fake, with a rigorous bracket where feasible (ball arithmetic or
  a certified Rayleigh-quotient witness for "indefinite at L"; a certified lower bound for "positive at L" where cheap). At
  each crossing, the minimising eigenvector and the decomposition of Q into archimedean / pole / per-prime-power terms:
  which n push it negative. For ζ, λ_min(L) on the same grid, its relation to the zero-sum floor, and the margin's decay.
  Deliverable W1/crossings.md + out/.
- **W2 (the Hecke step).** Formulate and attack an inductive step in the sense of KT-WW1. Investigate at least: (a) the
  Hecke operators T_p acting on window functions (translation by log p compressed to the window) and whether the Euler
  product makes the new prime term at window L + δ controllable by Q_L; (b) a Schur-complement / block form of Q_{L+δ} over
  Q_L and its new boundary sector (HODGE-1's hyperplane-plus-Schur reduction), and what the Euler product says about the
  Schur complement; (c) the semibounded criterion (#732) as a target: a uniform lower bound −C‖g‖² is RH, so an inductive
  bound with C independent of L would suffice. For each, KT-WW1 items 1–6 on paper, and a numerical test of the candidate on
  ζ vs DH using W1's machinery. Literature to READ where used: Yoshida (ASPM 21, 1992); Connes–Consani, Weil positivity and
  trace formula (Selecta 27, 2021, arXiv:2006.13771) and later; Bombieri, Remarks on Weil's quadratic functional (2000);
  Burnol; Lagarias on de Branges spaces. Deliverable W2/hecke_step.md.
- **W3 (the margin's scaling law).** For ζ: the lowest eigenvalue of the archimedean part on the window (prolate / Sonin
  machinery, CC) and the operator norm of the prime part, as functions of L, rigorously where possible; compare with the
  computed λ_min(L) and the exp(−57L²) pole-Schur law; decide whether a perturbative margin (arch_min − ‖prime‖) closes at a
  finite L* (state it as a theorem if so) or whether the prime terms cancel with Hecke structure (identify it). Also the
  sampling-theory view: under RH, λ_min(L) = min over Paley–Wiener functions of type L of Σ|ĝ(γ)|²/‖g‖²; what is known
  (Beurling–Landau densities, Kadets-type) about its decay, and what that implies for m(L). Deliverable W3/margin.md.
- **W4 (bank the next window).** Extend the full-class kernel-checked window from 2L ≤ 1 (KWin2) toward 2L ≤ log 3 (the
  first window where p = 3 would enter; target a rational just below log 3, e.g. 2L ≤ 1098/1000), reusing KWin2's certificate
  pipeline. First a feasibility plan (expected floor ~5e−8 at L ≈ 0.549; KWin2's L = 1/2 certificate cost 19 GB and 50
  CPU-minutes); then the certificate generator and a small-scale build; the full build only when the Lean slot is free.
  Worktree: create a fresh one off main for this (the lead does it; see the brief). Deliverable W4/window.md + local commits.

## Rules for every agent

- conjecture1_proved = False. Label every claim PROVED / COMPUTED / CERTIFIED / CITED-READ / CITED-ABS / FROM MEMORY. Never
  present a conditional as proved. Numbers final before they go in a memo.
- Read first: this file; CORE.md; the "Where we start" items your track names.
- No pushes to any git remote. No edits outside ww1/<X>/ (W4: also its own worktree). Inherited files under
  [Arda checkout] and [local path] auditor's tree (non-review_*) are read-only for agents.
- Lean builds only via `ARDA_LEAN_SLOTS=1 leanlock`; `df -g /` before each, stop below 40 GB. Only W4 builds.
- Revisions after submission: copy the memo to out/<memo>_pre_<edit>.md first and report the new md5.
- Finish with a one-screen summary to the lead and stop.

## Closure

bb (Riemann Auditor) reviews each memo; the gate is ww1/gates/gate0.md, quoting CORE verbatim. Verdict NO unless a
candidate step passes KT-WW1 and the calibration set. If the stop rule fires, the gate is a written barrier.

## Addendum 1 (2026-10-17, lead): corrections to "Where we start"; prior results the tracks must use

From the contrarian session (cloud [session id]), citations checked by the lead. The kill-test section
is unchanged by this addendum; any change to it waits for bb's KT-WW1 review and the user.
- **Correction.** The HODGE-1 line above says the pole-Schur margin "decays like exp(−57 L²)". Wrong transcription. ζ's floor
  decays like exp(−57.4 L) on [0.50, 0.549] and like exp(−69.6 L) once the prime 3 enters
  (telperion/research/weil_positivity/one_prime/ONE_PRIME_WINDOW_2026-10-11.md :134–137).
- **DH's crossing is already bracketed** (WEIL_POSITIVITY_SEARCH_2026-10-11.md :405–422, same tree): spline basis
  h ≈ π/150, 30–40 digits; DH λ_min = +1.3e−16 at a = 1.75 and −0.640 at a = 2; the negative eigenvector's transform peaks at
  t = 84.5, by the off-line zero 0.8085… + 85.699…i; ζ +2.1e−17 in the same basis. W1 reproduces it as its control.
- **Recorded decision** (gates/kwin2_one_prime_decision.md, 2026-10-11): no monolithic certificate at 2L ≤ 1.098;
  rungs below L ≈ 1.86 cannot separate ζ from DH. W4 is redirected to that decision's split-form probe at L = 1/2 first.
  W4's output is certification engineering and carries no information about the zeros.
- **Scale.** Extrapolated, ζ's margin at L ≈ 1.86 (the first window separating ζ from DH) is about 1e−40 against DH's −0.64,
  so a useful inductive step must control RELATIVE, not absolute, error.
- **Route (c)** (a uniform-in-L lower bound) is PFSemibounded ⇔ RH; it is scored separately as a restatement, never as a step.

## Addendum 2 (2026-10-17, lead): KT-WW1 v2, approved by the user

The user approved this amendment on 2026-10-17 ("Approve as drafted"), after seeing bb's review
[auditor's tree]/review_ww1/REVIEW_KTWW1.md (md5 3130a3cd). It supersedes the kill-test section above (:48–72, section md5
e027b6741fae49a4a4718259243e8ff3), which stays as written, and it corrects Addendum 1 where stated. Text follows, from
KTWW1_v2_PROPOSED.md (header line adjusted: now IN FORCE).

### KT-WW1 v2 (IN FORCE from 2026-10-17, user-approved)

Amends the kill test at ww1/PLAN.md :48–72 (section md5 e027b6741fae49a4a4718259243e8ff3, range :48–72 including its
trailing blank line), on bb's review [auditor's tree]/review_ww1/REVIEW_KTWW1.md (md5 3130a3cd; AI review, NOT an operator
read-back), items T1–T17, all accepted. Once approved, it is appended to PLAN.md as Addendum 2 and the original section stays as
written. conjecture1_proved = False. PASS says nothing about correctness.

### Corrections to Addendum 1 (T11, T12)

- **Withdrawn:** Addendum 1's "wrong transcription" bullet. HODGE-1 gate0.md:23 says "roughly like exp(−57 L²)" for its margin, and the
  plan transcribed it faithfully. ONE_PRIME_WINDOW :134–137's exp(−57.4 L) / exp(−69.6 L) fit a different quantity, the λ_min floor,
  on a sub-range. The gate-0 ladder gives exp(−(60–80) L²) for L ≤ 1. W3's ln λ_min ≈ −(9 ± 1)·L e^{2L} (COMPUTED fit, CONJECTURED law)
  subsumes all of these as local tangents.
- **Withdrawn:** the 1e−40 scale. W3: ζ's margin is ≤ 2.3e−81 at L ≥ 1.5, unconditionally.
- **Withdrawn:** DH's bracket (1.75, 2] and the 1.86 figure. Gate 3 (g3_near_kernel.md:129–133) puts DH's bottom eigenvalue first
  negative between L = 1.710 and 1.715 (COMPUTED). W1 certifies −7.17e−21 ± 7e−42 at L = 1.75.

### Additions to "Where we start" (T3, T16)

- The gate-0 ladder (gate0/weil_ladder.md): ζ's λ_min to L = 2; "no collapse at prime entries"; the detection horizon
  L_c = ½ log(qγ/2π).
- Gate 3 (g3_near_kernel.md): DH's crossing at 1.713.
- PFConverseC.weil_positivity_poleFree_implies_rh (pole-free positivity for all L ⇒ RH); Hodge1.rh_iff_poleFree2_outside_window5493.
- Lean names (wording): "E6Bridge5–8 (namespaces RvMBridge5–8): full-class criterion"; "PFConverseC.weil_positivity_poleFree_implies_rh:
  pole-free criterion"; "PFSemibounded (#732): semibounded variant"; "PoleFree2, floor 1/2000 at L = 5493/10000".
- The shaping fact (T1) is kept, with its basis: the prime side alone gives Q_L(g) ≥ (1/2π)∫|ĝ|² w_L with w_L > 0 above
  R(L) ≈ 2π exp(4 sinh L + B(L)), B(L) = 2Σ_{n ≤ e^{2L}} Λ(n) n^{−1/2} (PROVED; R = 135 at L = ½, 2.4e5 at 1, 4.8e12 at 1.713, COMPUTED).
  So POS(L) is a finite-resolution zero exclusion whose content lies below R(L).

### The test

A candidate S propagates a bound Q_L(g) ≥ m(L)‖g‖² (m of either sign) from a proved base window to larger windows. S PASSES KT-WW1 iff,
in writing and before any claim about ζ, it does items 0–7:

0. **Class, base and reach (T2, T3).** S declares its class and base window, either {full class, 2L ≤ 1 (KWin2)} or {PoleFree2,
   L ≤ 5493/10000 (#710)}. It states its domain of validity, and either that Σδ diverges along its orbit from the base window, or that δ
   is continuous and > 0 on [L0, ∞). A finite reach is recorded as "window extension", not as an inductive step.
1. **Explicit.** δ, m(·) and every constant are explicit functions, not existence claims.
2. **Non-circular.** m(L) and every hypothesis of S are defined, and their needed bounds proved, without the zeros of ζ and without any
   input of RH strength. A margin defined as the minimum zero sum, or "POS on all larger windows", is circular. Explicit-formula
   identities evaluable unconditionally on both sides are not circular. Per W3 §5.6, a non-circular m(L) cannot be C·e^{−cL}: it must
   track the zero density N(T) up to T* = 2πe^{2L}, from the primes alone.
3. **Uses the Euler product, non-vacuously (T6, T13(i)).** The step that carries positivity uses the Euler product over the actual
   primes with non-negative integer local data. The admissible consequences are integrality and prime-power support (Λ(n) = 0 at
   composites), NOT Λ ≥ 0 alone (which holds on N8 and ζ_A) and NOT Ramanujan (G's axiom). "Hecke multiplicativity" means
   multiplicativity of a(n), not of compressed shifts. S names the exact property of the finite weight vector (Λ_F(n) n^{−1/2})_{n ≤ e^{2L}}
   that its step uses, and shows that window data with that property but an indefinite Q_L cannot occur. This is tested on
   integral-weight controls (TWI-type, m_p ∈ {0, 1, 2}), on G's weights at 3^k, and on W1's perturbed-weight ζ controls.
4. **Where the step acts, and where it fails on the fakes (T7, T8, T12, T13(ii)).**
   - The step controls the boundary sector H_{L+δ} ⊖ H_L, on which the archimedean, pole and OLD prime terms act, not only the new prime
     powers. S names where it uses prime-power support.
   - Run S on DH, EP5, EPQ2, TW and G, each with its own Γ factor, conductor and pole terms, plus the same-data pair (L(s, χ_5), DH),
     which share a Γ factor, and the hybrid control (ζ's archimedean and pole terms with the fake's coefficients). For FE-less fakes (TW,
     BDR-deletion, PT2), S says how its form is defined; being undefined at the FE step counts for them. It does not count for N8/ζ_A,
     whose axiom is real weights: for N8 only a failure at an integrality step counts, and a prime-power-support failure is recorded
     but does not satisfy calibration (i) (lead's ruling on T6).
   - The failing step is the FIRST step whose statement is false (or construction undefined) for the fake, all premises true, shown by
     a certified or COMPUTED witness.
   - L*_F is the smallest L at which W1 holds a certified negative Rayleigh quotient (an upper bound on the true crossing; ≥ 2048 bits
     near the crossing). For each fake, record where S fails relative to L*_F. A failure below L*_F at a coefficient-property step is
     detection for the fakes whose crossing is coefficient-driven (TW, EPQ2, G, H, EP5 per W1). For DH it is recorded as
     "EP-separating, not detection". A PASS needs S's step to be non-vacuous in the sense of item 3.
   - G control: S is defined on G and fails at its single-pole or Ramanujan step.
5. **Falsification against ζ and a real crossing (T9).** (a) m(L) ≤ a certified Rayleigh-quotient UPPER bound for ζ at each W1 grid
   point. (b) Kills no theorem over Q: S's iteration from the proved base must carry positivity across n = 2, from 2L = log 2 to
   2L ≤ 1 (KWin2, the only proved crossing of a prime power). Since λ_min(L) → 0 under RH (PROVED by dilation, Σγ^{−2} < ∞), any S
   with inf m(L) > 0 is refuted on paper.
6. **Not RH by relabelling (T3, T14).** The proof uses no positivity on any window larger than its conclusion. No hypothesis of the
   step L → L+δ may be equivalent, given POS(L), to POS(L+δ). (Given Q_LL > 0, "Schur complement of the new sector ≥ 0" IS POS(L+δ).)
   Every hypothesis is proved for all L in S's range by one argument; a certificate per window is banking, not induction. A step that
   ASSUMES a uniform −C is a restatement of PFSemibounded and cannot PASS; a step that PROPAGATES an explicit C(L) is admissible, and
   its RH content is liminf m(L) > −∞ (uniform semiboundedness is RH in both classes).
7. **Dedekind / Siegel routing (T4).** S declares in KT60's vocabulary its d = 1 step (KT53(a)) or its effective Siegel-excluding step
   (KT53(b)). A step using only item 3's consequences plus an FE runs on quadratic ζ_K (Λ_K(p^k) = (1 + χ_D(p)^k) log p ≥ 0, integral);
   if it is uniform in D it proves GRH for every quadratic ζ_K, i.e. KT53(b). For WW-1 the admissible d = 1 step must be one G satisfies
   (Γ_ℝ(s) alone), since three of KT53(a)'s d = 1 steps are false on G. Hypothesis scope: QRH(0.6) for ζ only.

**Route (a), restated (T15).** For tsupp g ⊂ [−L, L] the new prime term at L+δ vanishes on Q_L's domain
(RvMBridge31.primeSide_autocorr_eq_zero), and compressed shifts do not compose (P S_a P S_{−a} P ≠ P, PROVED). So route (a) is
scored only in block form, i.e. as route (b); cite KREIN_POSITIONS_FILTER :85–100 Addendum (b) and gate 3's FE-not-EP verdict.

### Stop rule (T5)

There is no user stop condition for WW-1; the stop rule is the lead's design choice. The round stops at the first gate if no candidate
passes items 0, 1, 2, 3 and 6 on paper (item 6 is checkable on paper: a proof of POS(L+δ) that uses POS(L+2δ) passes item 2 and fails
item 6).

### Calibration

CORE.md :40–44 verbatim, as in the original section.

### Work it triggers

- W1: add certified Rayleigh-quotient UPPER bounds for ζ at its grid points (item 5a), and reproduce ladder §2 at L ≤ 1 (T16).
- W2: judged against this amended test.
- W4: a tighter Ψ_0 minorant (gap well below 5.6e−8; KWin2_Par12.lean :12–14) is the first deliverable before any extension past
  L ≈ 0.53 (T17).

## Addendum 3 (2026-10-17, lead): KT-WW1 v2 erratum Ew1, approved by the user

The user approved this erratum on 2026-10-17 ("Apply it"), from bb's record of KT-WW1 v2 ([auditor's tree]/review_ww1/REVIEW_KTWW1.md,
final section, md5 e81a1c1e) as refined by bb's W3-1 (REVIEW_W3.md, md5 c16ccc89). AI reviews, NOT operator read-backs.
Addendum 2 stays as written; this sentence overrides it where they differ.

- **Item 2, the sentence "Per W3 §5.6, a non-circular m(L) cannot be C·e^{−cL}: it must track the zero density N(T) up to
  T* = 2πe^{2L}, from the primes alone" is replaced by:** "By Theorem W3.2 (margin.md :329: the radical bound
  λ_min(L) ≤ W(h_L)/‖Φ_L‖², PROVED modulo admissibility of Φ and h_L, at the computed L; the envelope 16π⁴e^{9L}e^{−2πe^{2L}},
  PROVED as a sketch for all L, constant chase not yet reviewed) and item 5(a), m(L) cannot be of the form C·e^{−cL} for all L.
  That m(L) must track the zero density N(T) up to T* = 2πe^{2L} is W3's interpretation, not part of the test."

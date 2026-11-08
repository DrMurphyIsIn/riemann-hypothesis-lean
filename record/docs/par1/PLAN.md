# PAR-1: which faces of the one wall are the parity problem? (lead, [session id]; v3.1, 2026-10-20)

conjecture1_proved = False. All the work is AI work. Reviews are AI reviews by bb (the Riemann Auditor), NOT operator read-backs.

**History.** v1 (out/PLAN_pre_v2_b842c517.md) was the plan the user approved in plan mode (out/approved_plan.md, 8566219d). bb's review
of it ([auditor's tree]/review_par1/REVIEW_PLAN_PAR1.md, 1dbde65c) found KT-PAR1 v1 NOT READY (PB1–PB4) and five overreaches in §0
(O1–O5). On 2026-10-20 the lead reassessed the round in that light, and the user chose a **lean v2** (A cut to a note, B the main
track, C a quick literature check) with **both θ = 1/2 and Elliott–Halberstam** as levels of distribution, the second as a separate,
labelled conditional variant. v2 (out/PLAN_pre_v3_1169bd55.md) went to bb; its delta check (REVIEW_PLAN_PAR1_v2.md, 172e0a6e) found
seven text items Q1–Q7 and notes N1–N5, applied in v3 (out/PLAN_pre_v3_1_57e4760b.md). bb's delta check of v3
(REVIEW_PLAN_PAR1_v3.md) found it READY after one fix, R1 (a total-mass lower bound does not break parity in comb form), applied in
this v3.1. The user approved KT-PAR1 v3 on 2026-10-20 (in the lead's session); it is IN FORCE from that date. Pre-approval copy:
out/PLAN_pre_inforce_ef80e9ef.md.

This round will not prove RH. Its honest output is a sharper version of SYN-1's labelled hypothesis: which faces are the parity
problem and which are not.

## 0. The question, restated after the review

SYN-1 (SYNTHESIS.md v5 77d68409 §4; KT73) proposed that the programme's walls are four faces of one gap: precision, sign source, phase,
direction. v1 proposed that all four are Selberg's parity problem. After bb's review, the lead's assessment per face (a prior, to be
decided by the round, not assumed):

- **Precision: probably NOT parity.** Windows of half-width L ≤ 1.75 involve only n ≤ e^{2L} ≈ 33; parity is an asymptotic phenomenon,
  and a twin in an asymptotically defined class can be changed on finitely many n at will (PB2, O4). WW-1 already found what binds
  at window scale: ζ's margin lies below 16π⁴e^{9L}e^{−2πe^{2L}} (ww1/gates/gate0.md:82–86, PROVED as a sketch, constant chase owed; the fitted
  law is COMPUTED), so certifying window L needs prime data to about that relative precision (gate0.md:126–128; that size rests on
  the fitted law, COMPUTED and CONJECTURED). Any inexact information fails
  at that rate, sieve information included. Track A tests this in one short note.
- **Direction: two different lower bounds were conflated (O1).** SYN-1's direction face is (W), a lower bound on near-coincidences of
  zeros (CORE :48–49). v1's was a lower bound on weighted prime sums. At window scale the second reduces to the precision point above.
  Whether (W) is parity-shaped is left UNDECIDED unless B produces an anchored link.
- **Phase: the live case.** Coefficient-agnostic large-value bounds are blind to every arithmetic sign, not only to parity (O5), so
  "blind by construction" proves nothing. The content is MQ-1's recorded gap: D-dependent bounds (mq1/M2/attempt.md:175, :229), where any
  arithmetic information could enter; MQ-1's one D-dependent attempt FAILED as circular (:240). The known parity-breaker is bilinear (Type II) structure (Friedlander–Iwaniec's
  asymptotic sieve; Matomäki–Radziwiłł; FROM MEMORY). Track B asks whether that structure is what the zero-density chain lacks.
- **Sign source: probably geometry, not a second scale (O3).** From memory: Sawin–Shusterman's Chowla and twin-prime results over F_q[T]
  hold at fixed q as the degree grows; the q → ∞ results are Keating–Rudnick, Carmon–Rudnick, Bary-Soroker. If so, v1's early falsifier
  C fires and the sign face reduces to TWOLEG's recorded gap, the missing absolute point (twoleg/gates/gate1.md:15, :35). Track C
  settles this at source.

## 1. Outputs aimed at

1. A face-by-face verdict on "this face is the parity problem": SUPPORTED, REFUTED or UNDECIDED, under the criteria of §3.
2. Track B: a map of where the chain behind 39/17 uses the structure of its coefficients, and a named, precise statement of the
   structured large-values input that would move it (or a finding that none can).
3. Track A: a short note deciding whether the window-scale parity ceiling is anything beyond WW-1's precision bound.
A positive surprise would be a ζ-specific, non-collapsed, parity-breaking input passing KT73 and KT-PAR1; nothing expects one.

## 2. Tracks

**Conventions (N2, N3).** Half-width L throughout: supp g ⊂ [−L, L], prime terms at n ≤ e^{2L}. In these units KWin2 is L ≤ 1/2,
HODGE-1 L ≤ 0.5493, and L*_DH = 1.75 is CERTIFIED (negative witness at L = 1.75) with the onset 1.710–1.715 COMPUTED, not certified
(ww1/W1/crossings.md:36–40).

### A (note): does a parity ceiling exist at window scale beyond WW-1's precision bound?
- Define the effective class 𝒮_eff(N): nonnegative combs c on n ≤ N satisfying explicit, effective upper-bound inequalities valid for
  all x ≥ 2 with stated constants (explicit Chebyshev and Brun–Titchmarsh-type bounds, read at source, with locations), and no other
  information (PB2 option (a)).
- Claim to test: window positivity fails for **some** c ∈ 𝒮_eff(e^{2L}) as soon as L passes the prime-free range by a little. Certified
  failing combs give only an UPPER bound on the class's reach, L_par ≤ L_T (crossings.md:36–37); a lower side would need positivity at
  every vertex of the class, or LP duality, and is not claimed.
- **Decision (operational, Q3(c)).** Rerun with an equally inexact parity-breaking class: 𝒮_eff plus explicit lower bounds on the comb's
  mass ON PRIMES, e.g. Σ_{p≤x} c(p) ≥ c′·x for x ≥ x₀, or pointwise c(p) ≥ Λ(p) (read at source where cited). A total-mass lower
  bound such as ψ_c(x) ≥ c·x is not parity-breaking (R1): a P₂-weighted twin with the prime number theorem's mass satisfies it. If the window fails at comparable L there too, the precision face is NOT parity (the
  obstruction persists for a parity-breaking input: §3, REFUTED, second branch).
- Falsifier (Q3(d)): a failure that comes only from slack in the explicit constants at small n, as opposed to a parity-structured
  change (mass moved between primes and P₂ numbers), says nothing about parity on its own; it is evidence for "not parity" only
  through the two-sided rerun above.
- Size: one agent or the lead, about a day. Not the round's main work.

### B (main track): Type II large values
- **B1 map, and the sieve reading (Q2).** First read at source Bombieri's asymptotic sieve, Friedlander–Iwaniec (*Opera de Cribro*,
  the parity chapter) and Selberg's parity examples, and show at source the link from the divisibility-sieve form of parity
  (§3, form (i)) to comb twins in 𝒮_θ (form (ii)), e.g. P₂-weighted combs. No 𝒮-premise argument is scored before this is done.
  Then trace where the chain behind 39/17 (Guth–Maynard; Heath-Brown's zero detection and identity; the (R) of LV-1's external 39/17 claim (the V0 artefact); all read on the
  record in LV-1 L0/L1/V0d and MQ-1 M1/M2) uses anything about its coefficients beyond |b_n| ≤ 1, at anchored lines. Expected answer
  (to be verified): only at the reduction from zeros to large values; Guth–Maynard's estimate itself is coefficient-agnostic.
- **B2 the optimisation frontier.** Read at source Tao–Trudgian–Yang's systematic treatment of exponent pairs, large values and zero
  density (FROM MEMORY: 2025, with a database of combined bounds). Decide whether all known inputs, structured ones included, are
  already combined there, so that any gain below σ = 9/13 needs a NEW input.
- **B3 the structured question.** Define the analogue precisely (N4): the Dirichlet polynomials that zero detection actually produces
  after Heath-Brown's identity, i.e. Type I sums with a long smooth factor and Type II sums Σ a_m b_n (mn)^{−it} with both factors in
  stated ranges. State the strongest large-values bound known for that class in the range relevant at σ just below 9/13, and the
  smallest structured hypothesis (a bilinear large-values estimate with explicit exponents) that would beat 39/17. Test it against the
  calibration set of KT-PAR1 item 2: the hypothesis H must be FALSE for each certified twin (a twin such as 1 ± λ is maximally
  bilinear, λ being completely multiplicative; what it lacks is Type II CANCELLATION, not Type II structure), and H must not be
  implied by coefficient-agnostic bounds (else collapse, KT1/KT39). Here a certified twin means a PROVED construction (N3).
- **Level variants.** Every statement in B3 is made at θ = 1/2 (unconditional). A separate, labelled variant at θ < 1 under
  Elliott–Halberstam records what changes; no conclusion of the round rests on EH.
- Early falsifier: universality (every 1-bounded polynomial arises from zero detection up to a small error), or B2 finds the structured
  inputs already exhausted with no gain. Either decides the phase face: parity-shaped but closed with known tools, or not parity.

### C (check): the function-field parity-breaker, at source
- Read Sawin–Shusterman, Keating–Rudnick, Carmon–Rudnick, Bary-Soroker and Katz's equidistribution at source. Record for each: fixed q
  or q → ∞; the exact geometric input (monodromy, vanishing cycles, Deligne's Weil II); which parity statement (short intervals,
  arithmetic progressions, Chowla). Note O3's point that full-interval Möbius sums over F_q[T] vanish in degree ≥ 2.
- Decision: if the parity-breaker works at fixed q, v1's two-scales identification fails, and the sign face is recorded as TWOLEG's
  absolute-point gap (twoleg/gates/gate1.md:35), parity-shaped only through geometry ζ lacks. If it needs q → ∞, state the
  number-field analogue H-C and score it against KT73 and the collapse rules.
- Size: one agent, literature only.

### S: synthesis and gate (lead)
Score each face under §3's criteria. If any face is SUPPORTED, propose for the user's decision a CORE line naming parity for that face
only. Negatives go to the user first.

## 3. KT-PAR1 v3 (IN FORCE: approved by the user in the lead's session on 2026-10-20, after bb's READY with R1 applied)

**The class 𝒮 (PB1, corrected per Q1).** Two frameworks are kept apart.
- (i) **Divisibility-sieve form**, the source of parity: a sequence being sifted, with A_d = Σ_{d|n} a_n = g(d)X + r_d (for the integers
  g(d) = 1/d), and Selberg's twins 1 ± λ(n). This is where the parity phenomenon is stated; it is read at source in B1.
- (ii) **Comb form**, the round's class: 𝒮_θ = { c ≥ 0 : Σ_{q ≤ x^{θ−ε}} max_{(a,q)=1} |Σ_{n≤x, n≡a (q)} c(n) − x/φ(q)| ≪ x(log x)^{−A}
  for every A and ε > 0 }, together with the named explicit upper-bound sieve data, and **no bilinear (Type II) hypothesis**.
  𝒮_{1/2} (Bombieri–Vinogradov, unconditional) is the round's class; θ < 1 under Elliott–Halberstam is a labelled conditional variant.
  The link from (i) to comb twins in (ii) (for instance P₂-weighted combs) is to be shown at source in B1.

A parity-blind argument is one whose premises are only membership of 𝒮_θ plus ζ's archimedean and pole data.
**Clarification 1 (the user's decision, 2026-10-20, in the lead's session; pre-edit copy out/PLAN_pre_clar1_033c93b5.md).** ζ's
moments and exponent pairs (the LV_ζ inputs) also count as parity-blind premises. They are data about ζ itself, which every parity
twin shares, since twins change only the prime data. Raised by bb in REVIEW_B1b Addendum 1 (R1).
**Clarification 1a (the user's decision, 2026-10-20, in the lead's session; pre-edit copy out/PLAN_pre_clar1a_f41178e1.md).** The
Type I structure of ζ's coefficients also counts as parity-blind premises: the Möbius identity Σ_{m|n} μ(m) = 0 for n > 1
(μ ⋆ 1 = δ, which the mollifier uses) and the factorization of the mollified polynomial as M·Z. These are facts about ζ's coefficients
and their inverse, not about Λ, so every comb twin shares them. Identities involving Λ (such as Λ ⋆ 1 = log) remain outside, per the
barrier-scope sentence. Raised by bb in REVIEW_PLAN_PAR1_v3 Addendum 2 (3fd12043).
**Wording fix (the user's decision, 2026-10-20; pre-edit copy out/PLAN_pre_naming_98048aba.md).** "Lewko's (R)" in §2 B1 now reads
"the (R) of LV-1's external 39/17 claim (the V0 artefact)", per the team convention of naming claims, not authors (lv1 gate0 :4–5).
Wording only; no change to KT-PAR1's content. Where windows are
involved, only 𝒮_eff (track A) is used (PB2).

**Barrier (bb's answer (ii)).** No argument whose premises are only P can establish a conclusion for every object satisfying P if a
twin T satisfies P (PROVED, not checked numerically) and violates the conclusion (Arb-certified) (CX-1 reach lemma,
cx1/gates/gate0.md:90). Scope: it bars only arguments whose premises are exactly P; arguments using exact values of Λ or an
identity such as Λ ⋆ 1 = log are outside it (ww1/W2/hecke_step.md:152; CX-1's scope sentence, cx1/gates/gate0.md:15–18). A twin's
window form has ζ's archimedean side and is not the explicit formula of any L-function, so a twin's crossing has no zero-side meaning.

A candidate (a claimed mechanism, inequality or estimate offered as progress toward RH, or a claimed resolution of a face) PASSES
KT-PAR1 iff, in writing, it does items 0–7; KT73 (KT-SYN) applies by reference.

0. **Statement and record.** Stated exactly, with its relation to the parity literature (Selberg; Bombieri; Friedlander–Iwaniec;
   Matomäki–Radziwiłł; Sawin–Shusterman) read at source.
1. **Complete proof.** Every load-bearing step PROVED or CITED-READ with location; nothing load-bearing FROM MEMORY.
2. **Calibration (PB3).** The mechanism FAILS, at a named step, on: each zoo fake at the axiom it breaks (CORE closure rule, CORE.md
   :40–44); **each certified twin on the round's finite list** (tracks A and B), where "fails at the parity defect" means the named
   failing step uses information outside 𝒮_θ (𝒮_eff for window twins) (a Type II input or exact Λ data) at an anchored line; and the Diamond–Montgomery–Vorhauer
   Beurling systems at the defect DMV state, read at source (N6; wall1 :19–20).
3. **No collapse.** Not a collapse by definition or by assumption (KT1, KT_INDEX:128; KT39, :166).
4. **The parity-breaking input, named.** It names the input no parity-blind argument has, and where it keeps the phase, precision or
   lower-bound information the record says is discarded (KT73 item 3).
5. **Known limits.** Consistent with Selberg's parity examples, the Alternative Hypothesis (CORE :50–52), Littlewood's oscillation and
   the Deuring–Heilbronn direction (CORE :53).
6. **Independent check (N5).** bb re-derives the load-bearing steps and re-certifies every crossing with its own Weil-window engine
   (as in crossings.md:239 and RECERT_CX1).
7. **Not RH; governance.** States what it does not touch; nothing leaves the team without the user's word; negatives to the user first.

**Face verdicts (PB4).** For each face F with a recorded, anchored obstruction:
- **SUPPORTED** iff the obstruction is shown to use only 𝒮_θ-premises (at θ = 1/2) AND a certified twin on the list reproduces it at
  the same step.
- **REFUTED** iff an argument with only 𝒮_θ-premises demonstrably passes F's obstruction, or the obstruction persists for an input that
  breaks parity (a Type II input, explicit lower bounds on the comb's mass on primes, or exact Λ data). Identifying F's obstruction with another recorded wall is
  not by itself a refutation (that wall might be parity-shaped); it counts only through the second branch.
- **UNDECIDED** otherwise. An EH-only verdict is reported separately and labelled conditional. An UNDECIDED face does not hold the
  gate (N5).

**Stop rule.** The round stops at its gate when A's note, B's map and structured question (or its falsifier), and C's at-source table
are done, or earlier at a claimed candidate, which goes to the user first.

**Gate 0 questions.** (a) Is the window-scale parity ceiling anything beyond WW-1's precision bound? (b) Where does the chain behind
39/17 use coefficient structure, and what structured large-values input would move it? (c) Does the function-field parity-breaker
need q → ∞, or only geometry at fixed q? (d) Face by face, under the criteria above: SUPPORTED, REFUTED or UNDECIDED.

## 4. Verification (N1, restored and corrected)
- Twins' membership of 𝒮 (or 𝒮_eff) is PROVED for every hypothesis a barrier uses; numerical counts are evidence only.
- Every crossing is Arb-certified on both sides: positive below, a certified negative witness above (as cert_all.py). A2-style
  numbers are trusted only after controls reproduce W1's certified L*_DH = 1.75 and ζ's certified windows.
- bb reviews every memo and re-certifies crossings with independent code. The gate quotes CORE and KT-PAR1 verbatim.

## 5. Resources and constraints
- Subagents are blocked by the account's weekly limit until 2026-10-21 16:00 ET. After it: B (one or two agents: B1+B2, then B3),
  C (one agent), A (one agent, or the lead before then). At most 8 worker processes, BLAS/NumExpr threads pinned to 1, waiters poll
  DONE files (never `pgrep -f`).
- Lean only via `ARDA_LEAN_SLOTS=1 leanlock`; stop if free disk < 40 GB.
- Nothing pushed, no PRs, no public posts, no contact with authors; subagents never push.
- Each memo → bb's review → gate → the user's decision. CORE/KT changes follow the dated-version, pre-edit-copy procedure.

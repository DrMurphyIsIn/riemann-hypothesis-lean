# CE-1: the counterexample side — anatomy, a certified window, and RH-equivalent horizons (lead, [session id], 2026-10-19)

> **Erratum 1 (2026-10-19, lead, with the user's approval; body below unchanged; pre-erratum copy out/PLAN_pre_erratum1.md,
> md5 9288a4ba).** §1's "0 ≤ Λ ≤ 0.2 …, so RH, if false, fails barely" and Addendum 1 §D's "Λ ≤ 0.2 (refereed) gives β ≤ 1/2 + √0.1
> ≈ 0.8162; the programme's kernel-checked Λ ≤ 9/32 gives 7/8 and Liu's bound 0.874957" are WRONG in direction. De Bruijn's theorem
> (Polymath15 Thm 3.2) goes one way: zeros of H_0 in a strip |Im z| ≤ y0 give Λ ≤ y0²/2. Its converse is false: H_0 = z⁴ − 1 has
> y0 = 1 but Λ = √3/6 < 1/2 (exact; the contrarian session's example, re-derived by the lead), and Polymath15 Remark 9.4 notes an
> off-line zero needs only heat time of order 1/log x. So no theorem on record turns Λ ≤ 0.2 into a bound on |β − 1/2|, B's β-bound is
> the zero-free region only (|β − 1/2| < 0.4937382 at H0, per the contrarian's Arb enclosure), and the programme's chain runs
> QRH(θ) ⇒ Λ ≤ 2(θ − 1/2)² (7/8 ⇒ 9/32), never the reverse. Found by the contrarian session (relayed 2026-10-19; not yet a relay
> under §A).

conjecture1_proved = False. All the work is AI work. Reviews are AI reviews by bb (the Riemann Auditor), NOT operator read-backs.
The user asked (2026-10-19) to try to disprove RH, and chose all three options offered: (1) counterexample anatomy, (2) a
verification push, (3) consequence hunting. The lead's assessment, given to the user first and repeated here: no counterexample is
within computational reach of this machine, and no structural mechanism for one is known. CE-1 is a negative-space round: its honest
deliverables are (1) the exact region any counterexample must lie in, (2) a newly certified window of zeros on the line, and (3) for
each RH-equivalent criterion, the smallest argument at which a violation could first appear, given (1). None of these disproves RH,
and finding nothing is never evidence beyond what was certified.

## 1. Why this round, and what it is not

A disproof needs one zero ρ = β + iγ with β ≠ 1/2. The proved record pushes it out: RH verified to height 3·10^12 (Platt–Trudgian
2021); 0 ≤ Λ ≤ 0.2 (Rodgers–Tao; Polymath15 + Platt–Trudgian), so RH, if false, fails barely; zero-density (LV-1's record) makes
off-line zeros rare but not absent. CORE's calibration lesson applies in reverse: every zoo object with off-line zeros (Davenport–
Heilbronn and the rest) gets them by lacking an Euler product, so a disproof needs a way for ζ's Euler product to allow one; CE-1
does not look for such a mechanism and does not claim to.

## 2. Tracks

- **A1 — anatomy (theory + Lean arithmetic).** Collect every PROVED constraint on a hypothetical off-line zero, each CITED-READ with
  theorem number and location: the verified height H0 (Platt–Trudgian; also Gourdon's unrigorous 10^13 zeros, labelled as such);
  the zero-free region (Vinogradov–Korobov / the explicit Mossinghoff–Trudgian–Yang–type constants, as read); the de Bruijn–Newman
  upper bound and what it implies for |β − 1/2| as a function of γ (exact statement, from its source); zero-density at the relevant
  σ; Turing-type counting; any "a counterexample at height γ forces k nearby" results (Lehmer phenomenon, pair constraints) only if
  read at source. Output: one theorem-shaped statement, "if ζ(β + iγ) = 0 with β ≠ 1/2 then (γ, β) ∈ B", with B explicit; the
  decisive arithmetic kernel-checked (Lean via leanlock, standard axioms), the analytic inputs CITED-READ. Labelled exactly.
- **A2 — verification push (computation).** Certify, with interval arithmetic, that every zero in a chosen window above H0 lies on
  the line. Method: Riemann–Siegel Z(t) with the explicit C0 remainder already kernel-checked in the programme (ANDÚRIL RS_B3Bound,
  sharpened by RSC0: 3/5·t^{-3/4} for t ≥ 4250), sign changes of Z on a Gram/Rosser-block grid, and Turing's method for the count,
  with the effective S1(t) bound CITED-READ (Trudgian's constants or newer, at source). Phases: (a) design and cost model; (b)
  calibration: reproduce a window at a height inside the verified range against published zeros (Odlyzko's tables, read), and
  run the same pipeline on Davenport–Heilbronn, where it must DETECT known off-line zeros (the programme's 1,148 ARB-certified
  pairs above 2000); (c) production: one window above H0, size set by the cost model and the CPU budget of §4. Output: "all N zeros
  with t ∈ [T1, T2] are simple and on the line", CERTIFIED, or the exact point where certification failed.
- **A3 — consequence hunting (RH equivalents).** For each criterion — Li (λ_n > 0), Robin (σ(n) < e^γ n log log n, n > 5040),
  Lagarias, Báez-Duarte (the correct form; the programme mislabelled a variant on 10-14), Nicolas, and Riesz/Hardy–Littlewood if
  read — record the equivalence theorem CITED-READ with location; reproduce the published computed range (Li to n = 10^5, Johansson;
  Robin over colossally abundant numbers, Briggs / Morrill–Platt) or state why not; and compute the DETECTION HORIZON: given A1's
  box B, the smallest argument (n, x) at which an off-line zero could first make the criterion fail. Output: a table, criterion ×
  (equivalence source, computed range on record, our reproduction, horizon), so it is clear which searches are meaningful.

## 3. KT-CE1 v1 (DRAFT, lead; for bb's review, then the user's approval; not in force)

A claim is one of: (C1) an off-line zero; (C2) a violation of an RH-equivalent criterion; (C3) a certified window; (C4) a region
statement B. It PASSES KT-CE1 iff, in writing, it does items 0–7.

0. **Statement.** The claim is stated exactly (which function, which window or argument, which criterion and which equivalence
   theorem), with every number exact or as an interval.
1. **Rigour.** Every load-bearing number is an interval-arithmetic enclosure (ARB or equivalent) with every truncation/remainder
   bounded explicitly by a PROVED or CITED-READ bound; floating point, mpmath at fixed dps, node-sampled winding, or extrapolation
   is COMPUTED and cannot carry a claim (the 10-14 arb_dh lesson).
2. **Calibration (positive and negative control).** The pipeline that makes the claim is run (i) on a case where the answer is known
   to be "violation" — Davenport–Heilbronn off-line zeros for C1/C3, a known-false variant for C2 — and must report it; and (ii) on
   ζ in the verified range, where it must report none. A pipeline that has not detected a known positive is never used for a claim.
3. **Consistency with the record.** A claimed off-line zero of ζ below H0 = 3·10^12, or a claimed criterion violation inside a range
   already verified on the record, is presumed a bug and is reported as such until a located error in the record is shown.
4. **Equivalence (C2 only).** The criterion's equivalence with RH is CITED-READ at source with theorem number; a criterion whose
   equivalence is not read is reported as COMPUTED only.
5. **Independent check.** bb reproduces the decisive enclosures with different code or a different method/precision; for C4, bb
   re-derives the arithmetic or reads the Lean.
6. **Scope.** C3 is stated only for its window; C4 only as derived from its inputs; no claim of "evidence for RH" from finding nothing.
7. **Governance.** Any C1 or C2 that passes items 0–5 goes to the user first and nowhere else; nothing in CE-1 leaves the team
   without the user's word.

**Calibration.** CORE closure rule (CORE.md :40–44, file 263fc7da), read for CE-1 as item 2: the zoo fakes with off-line zeros
(DH) are the positive controls; ζ in the verified range is the negative control.

**Stop rule.** The round stops at its gate when A1 has stated B (or what blocked it), A2 has certified its production window or
located the failure, and A3 has filled its table — or earlier, at a claimed C1/C2, which stops everything and goes to the user.

**Gate 0 question.** (a) What is the exact region B in which any counterexample must lie? (b) Is every zero in A2's window on the
line, certified? (c) For each RH-equivalent criterion, what is the detection horizon, and is any search below it meaningful?

## 4. Resources and constraints

- CPU: A2 production at most 8 worker processes, BLAS/NumExpr threads pinned to 1, memguard on; it yields to Lean (leanlock,
  ARDA_LEAN_SLOTS=1) and stops if free disk < 40 GB. Cost model before any production run, shown to the lead.
- Lean only via `ARDA_LEAN_SLOTS=1 leanlock`; no sorry, no axiom, no native_decide.
- Waiters poll DONE files; never `pgrep -f` on a pattern in the waiter's own command line.
- Nothing pushed, no PRs, no public posts, no contact with authors; subagents never push.
- Telperion: read-only worktree [Arda checkout] (5b8eea03d); its arb/Riemann–Siegel modules are imported, not modified.

## 5. Early start (before KT-CE1 is in force)

A1 (literature read, statement drafting), A2 phases (a) and (b), and A3 (equivalence reading, reproduction plan, horizons) may
start now; they make no claim and nothing is scored until KT-CE1 is in force. A2 phase (c) (production) waits for KT-CE1 and the
lead's sign-off on the cost model.

## Addendum 0 (2026-10-19, lead): delegated

By the user's decision, CE-1 is delegated to the "Riemann contrarian session" (a cloud session). The brief was sent in full,
inline, adapted for a session that can reach none of the local resources (no the internal tree, no leanlock, no Telperion worktree, no
bb) and cannot message back: its results appear in its own transcript at claude.ai/code, to be relayed by the user. No local
A1/A2/A3 agents were launched. KT-CE1 v1 went over as a DRAFT; bb's review and the user's approval still apply before anything
from CE-1 is scored or recorded here. Pre-addendum copy: out/PLAN_v1_as_sent.md (8cbabef8).

## Addendum 1 (2026-10-19, lead): KT-CE1 v2 (DRAFT, for bb's delta check, then the user's approval; not in force)

Amends §3 and Addendum 0 on bb's review [auditor's tree]/review_ce1/REVIEW_PLAN_CE1.md (md5 4260b119; AI review, NOT an operator
read-back), items CE-B1 to CE-B4 and notes N1-N5, all accepted. Pre-addendum copy: out/PLAN_pre_add1.md (72bf9964).

**A. Provenance of relayed results (CE-B1).** A CE-1 claim is reviewable or scorable only when its artefacts have been placed
locally by the user, with an md5 manifest, under ce1/relay/<date>/: the memo, every script, raw outputs (interval
endpoints, not printed floats) and logs. A chat summary is never recorded. Every record of a CE-1 result carries: "produced in
cloud session <id>, relayed by the user; bb did not see it produced".

**B. Cloud governance (CE-B2).** The inline brief (sent 2026-10-19) carried "nothing posted publicly, no PRs, no contact, no
Zulip"; a follow-up the same day added explicitly "no push of any branch or commit, no PR / issue / comment on any repository;
report any push already made, with branch and SHA". §4's local constraints (leanlock, CPU caps, the Telperion worktree) do not
exist in the cloud session. Before the first relay is accepted, the user confirms in that session's repository that nothing was
pushed. Any Lean from the cloud session is re-run locally under `ARDA_LEAN_SLOTS=1 leanlock` before C4
arithmetic counts as kernel-checked.

**C. Unreachable resources (CE-B3).** (a) Positive controls: the cloud session computes and certifies its own Davenport–Heilbronn
off-line zeros (sent in the follow-up); bb cross-checks every detection against the local ARB catalogue (1,268 pairs to T = 20000,
certify_zero_box at 36f821b5, post-#740). Berzai's node-sampled certificates are never a control. (b) The kernel-checked C0
remainder (ANDÚRIL RS_B3Bound; RSC0 3/5·t^{−3/4} for t ≥ 4250, on main via #751) counts only for the exact RS variant it was proved
for, cited by theorem name and commit; any other evaluator's remainder is CITED-READ (Gabcke, or later explicit bounds) and labelled.
The cloud session was told to cite Gabcke at source.

**D. Labels on B (CE-B4).** Every input to A1's region B carries a provenance label: refereed CITED-READ; programme kernel-checked
(refereed or not); external, kernel-checked, not refereed (LV-1's 39/17, under KT-LV1 v2 §D). The main statement of B uses
refereed inputs. For orientation (bb's arithmetic, via |β − 1/2| ≤ √(Λ/2), the implication to be read at source): Λ ≤ 0.2
(refereed) gives β ≤ 1/2 + √0.1 ≈ 0.8162; the programme's kernel-checked Λ ≤ 9/32 gives 7/8 and Liu's bound 0.874957, both weaker.

**E. U1 (the user's choice).** May non-refereed inputs enter B, labelled? Lead's and bb's suggestion: allow, labelled (zero
density is not decisive for B in any case).

**F. Notes adopted.** N1: the DH positive control tests the counting and certification logic, not ζ's RS evaluator; the negative
control (a window against Odlyzko's tables inside the verified range) tests the evaluator. N2: C2 known-false controls are Robin
for n ≤ 5040, the 10-14 mislabelled Báez-Duarte variant, and Li coefficients of a DH-type function only if the equivalence is read
for that class. N3: at t ≈ 3·10^12 the phases t·log n need about 25 digits and the main sum about 6.9·10^5 terms, so ARB with the
sum's rounding enclosed is mandatory; the S1 constants are cited with their range. N4: an A3 horizon is a lower bound only if
PROVED from B; otherwise it is HEURISTIC. N5: the gate states that H0 is CITED.

KT-CE1 v2 = §3 as amended by A–F. It enters into force on bb's delta check and the user's approval (with the answer to U1).

## Addendum 2 (2026-10-19, lead): KT-CE1 v2 IN FORCE

bb delta-checked Addendum 1 (REVIEW_PLAN_CE1 71732c61). The user approved KT-CE1 v2 as drafted and answered U1: "Allow, labelled"
(non-refereed inputs may enter B with their provenance label; the main statement of B uses refereed inputs only). In force from
2026-10-19. Approval relayed by the lead in [session id]. Pre-addendum copy: out/PLAN_pre_approval.md (cf30cf5e).

## Addendum 3 (2026-10-19, lead): direct relay route (user-approved; for bb's delta check)

The user approved ("Yes directly collaborate") direct collaboration between the lead and the contrarian cloud session. Addendum 1
§A is amended: relayed artefacts may also arrive DIRECTLY, sent by the cloud session to the lead's session as messages (its
send_message tool; the lead replies with SendMessage). A direct relay is accepted only if: (i) it carries the bundle as base64
in numbered parts, each part with its own md5, plus the tarball md5 and MANIFEST.md5; (ii) the lead decodes it into
ce1/relay/<date>/ and every md5 matches; (iii) the cloud session's no-push evidence (git status, branch -a, unpushed log)
is included in the same relay; (iv) the user confirms the relay by its tarball md5 before it is recorded. Everything else in §A–§F
stands: the record line "produced in cloud session <id>, relayed directly; bb did not see it produced"; chat summaries are never
recorded; cloud Lean is re-run locally. Pre-addendum copy: out/PLAN_pre_add3.md.

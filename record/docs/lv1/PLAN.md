# LV-1: large values and zero density (lead: Riemann researcher, [session id], 2026-10-18)

conjecture1_proved = False. Nothing in this round is progress on RH: a zero-density bound N(σ, T) ≪ T^{A(σ)(1−σ)+o(1)}, however
sharp, never gives N = 0 (the record's standing obstruction (W), CORE). All work is AI work; reviews are AI reviews by bb (the Riemann
Auditor), NOT operator read-backs. Opened on the user's word, 2026-10-18: "take a new approach from a fresh orthogonal angle", then,
of four options offered, "Large values / zero density". CX-1's gate continues in parallel. Order: L0 (literature and baseline; scores
nothing) starts now; V0, L1, L2 and L3 start after KT-LV1 is reviewed by bb and approved by the user.

## 1. Where the field stands (from the record; to be re-read by L0)

The record's state-of-the-art note (research_notes/Narrowing the zeta zero free strip/classical_zero_free_and_density.md,
md5 207c0cc0, KQ2) gives, CITED there and to be CITED-READ by L0:
- Guth–Maynard, "New large value estimates for Dirichlet polynomials" (arXiv 2405.20552; Annals 203 (2026) 623–675):
  N(σ, T) ≤ T^{30(1−σ)/13+o(1)}, via A(σ) ≤ 15/(3+5σ) on [7/10, 19/25). The uniform sup 30/13 is attained at σ = 7/10, where
  Ingham's 3/(2−σ) meets 15/(3+5σ).
- Tao–Trudgian–Yang (arXiv 2501.16779; the Analytic Number Theory Exponent Database, ANTEDB): Table 2, the current piecewise-best A(σ),
  found by systematic combination of the known large-value, additive-energy and exponent-pair inputs. Density hypothesis A ≤ 2 is
  known only for σ ≥ 25/32 (Bourgain). TTY Heuristic 54: from a large-value theorem one can hope for A(σ) ≤ 3/τ₀; the bottleneck is
  LV(σ, τ₀) ≤ 3 − 3σ at the endpoint.
- **An unverified public claim** (the record's "Gaps"): Mark Lewko's repository "mrklwk/zeta-density-39-over-17-lean" states, for every
  ε > 0, N(σ, T) ≤ C_ε T^{(39/17)(1−σ)+ε} uniformly for 1/2 ≤ σ ≤ 1, T ≥ 2, with maximum coefficient 39/17 at σ = 9/13; 823 Lean
  sources, Lean 4.35.0-rc2; local kernel checks per the repository. 39/17 = 2.2941 < 30/13 = 2.3077, and 39/17 = 3/(2 − 9/13) is
  Ingham's value at σ = 9/13, so the claim amounts to extending a Guth–Maynard-type large-value improvement down to σ = 9/13. No
  independent check was found.

Honest expectation: the field's known inputs have already been combined optimally by computer (ANTEDB). An improvement needs a new
input (a large-value estimate, an energy bound, or a zero-detection device), and the odds are modest.

## 2. Tracks

- **L0, literature and baseline (starts now; scores nothing).** READ, with theorem numbers: Guth–Maynard (the large-value theorem, its
  proof architecture, the authors' stated limits and sharpness examples); TTY (Table 2, Heuristic 54, the derivation chain from
  large-value estimates to A(σ)); Montgomery's large-values conjecture (LV(σ, τ) ≤ 2 − 2σ) and the known extremal examples; Maynard–Pratt
  (half-isolated zeros); Chen–Gupta–Li (Dirichlet L, 7/3); Bourgain's and Heath-Brown's energy inputs. Obtain the ANTEDB code and data
  (teorth/expdb) and REPRODUCE Table 2's A(σ) curve and its crossover points in exact rational arithmetic. Also: fetch Lewko's
  repository and summarise, WITHOUT building or scoring it, its top-level statement (verbatim Lean), its definitions of ζ's zeros and
  of N(σ, T), its claimed new input, and its toolchain. Deliverable: L0/baseline.md.
- **V0, verify or refute the 39/17 claim (after KT-LV1 is in force).** Statement fidelity (does the Lean N(σ, T) count what the
  theorem means; is the ζ Mathlib's; are ε, C_ε, σ-range and T quantified as stated); a clean build in a sandbox (leanlock, our
  Comparator pipeline, the repository's pinned toolchain); axioms (#print axioms: only propext, Classical.choice, Quot.sound; no sorry,
  native_decide, implemented_by, extern, unsafe, custom axioms); Comparator against an independently written statement; and a
  mathematical read of the new input (where the improvement at σ = 9/13 comes from). Deliverable: V0/verify.md. Nothing about the
  result leaves the team without the user's word.
- **L1, the large-value problem.** Where Guth–Maynard's estimate is lossy against Montgomery's conjecture; structured examples (large
  value sets of Dirichlet polynomials built from arithmetic progressions, generalized arithmetic progressions, multiplicative
  structure) computed exactly or numerically, to locate where a new estimate could bite; additive energy of large-value sets.
- **L2, propagation.** Given any candidate input (from L1, from V0's reading of the 39/17 input, or from the literature), propagate it
  through the ANTEDB machinery to A(σ), in exact rational arithmetic, and report exactly where (if anywhere) the record moves.
- **L3, certification.** Any claimed improvement's exponent arithmetic and crossovers in exact rationals, kernel-checked in Lean
  (decide / norm_num) where feasible.

## 3. KT-LV1 v1 (DRAFT, lead, 2026-10-18; for bb's review, then the user's approval; not in force)

A candidate is a claimed bound A(σ) ≤ A*(σ) on a stated range [σ₁, σ₂] (or a claimed large-value / energy estimate with its claimed
consequence for A). It PASSES KT-LV1 iff, in writing, it does items 0–7.

0. **Statement and record.** The claim is stated exactly (constants, quantifiers, ranges, the meaning of N(σ, T)), and compared with
   the current record as READ (TTY Table 2 / ANTEDB, with access date) at every σ in the range. It is strictly better somewhere, or it
   is recorded as a reproduction.
1. **A complete proof.** Every step is PROVED in the memo or CITED-READ with theorem number and location; nothing load-bearing is FROM
   MEMORY or CITED-SECOND.
2. **Unconditional.** No conditional input: not Lindelöf, not the density hypothesis, not Montgomery's large-values conjecture, not
   GRH, not an exponent-pair conjecture.
3. **Exact arithmetic.** Every exponent, crossover point and optimisation is in exact rational (or exact algebraic) arithmetic, and
   the decisive ones are kernel-checked (Lean decide / norm_num) or re-derived by bb independently.
4. **Calibration: where ζ enters.** Large-value and energy estimates are coefficient-agnostic (they hold for any Dirichlet polynomial
   with bounded coefficients). The candidate names the step where a property of ζ enters (zero detection: the mollifier's Euler
   product / Möbius inversion, the approximate functional equation, or another named input) and shows that step is false for the
   Davenport–Heilbronn function, whose off-line zeros are too numerous for any density bound of this shape (to be CITED-READ by L0:
   the DH zero count off the line). A proof that would apply verbatim to DH is refuted.
5. **Consistent with known limits.** The claim contradicts no theorem and no known extremal example: A(1/2) = 2 cannot be reduced
   (Riemann–von Mangoldt; TTY), and any claimed large-value estimate stronger than Montgomery's conjectured LV(σ, τ) ≤ 2 − 2σ in some
   range must exhibit why the known examples do not apply.
6. **Independent check.** For a paper proof: bb re-derives the load-bearing steps. For a Lean proof: a clean sandboxed build, the
   axiom audit, and a Comparator run against an independently written statement, all done by the team, not taken from the claimant.
7. **Not RH.** The memo states that the result does not touch RH (CORE's (W)): N(σ, T) = o(T) is not N(σ, T) = 0.

**Calibration (CORE closure rule, quoted verbatim, CORE.md :40–44, md5 b4b316ff):**

> A mechanism "passes the calibration set" iff (i) run on each zoo fake it FAILS at exactly the axiom that fake breaks, with the
> failing step named (DH, EP5/EPQ2: no Euler product; TW: FE + continuation; G: single pole + Ramanujan; N8/ζ_A: real weights;
> BDR-deletion, PT2: no FE / support), and (ii) run on the quadratic ζ_K it is consistent with the verified zeros (Platt 2016;
> Watkins 2004; Lu–Zaman–Zhao 2026). An empty calibration set is never "passed". A gate's verdict is NO unless a kill test is
> passed by a mechanism that also passes the calibration set.

(For LV-1 the closure rule applies through item 4: a density mechanism must fail on DH at its Euler-product step. LV-1's gate
question is not an RH question, and its verdict is stated as YES/NO on the density question, never as progress on RH.)

**Stop rule.** The round stops at its gate if, after L0–L2, no candidate passes items 0–6 on paper and V0 has given its verdict on the
39/17 claim.

## 4. Gate 0 question

(a) Is Lewko's N(σ, T) ≪ T^{(39/17)(1−σ)+ε} verified (statement fidelity, clean build, axioms, Comparator) or refuted, and if
verified, where does its new input come from? (b) Is there a new, verified improvement to A(σ) on some range that passes KT-LV1? If
neither: what does the large-value landscape (L1) show about where an improvement would have to come from?

## Addendum 1 (2026-10-18, lead): KT-LV1 v2, approved by the user

Text follows verbatim from out/KTLV1_v2_in_force.md (md5 43e17f75). It supersedes §1–§4 where they differ; §1–§4 stay as written.

# KT-LV1 v2 (IN FORCE from 2026-10-18, user-approved; appended to PLAN.md as Addendum 1)

Approval record: bb delta-checked the proposal (REVIEW_PLAN_LV1.md 7c1e2e5a). The user approved v2 as drafted (text as approved:
out/KTLV1_v2_as_approved.md) and made the two choices: §B "Allow, labelled" (option (i)); §C "Approve the restriction". Only the
status marks (this header and the two USER labels) differ from the approved text.

Amends PLAN.md §1–§4 (file md5 5273b565; snapshot out/PLAN_v1_as_sent.md) on bb's review [auditor's tree]/review_lv1/REVIEW_PLAN_LV1.md
(md5 e415c735; AI review, NOT an operator read-back), items LV-B1–LV-B4 and the wording points, all accepted; two of them carry a
choice for the user (marked USER). PLAN.md §1–§4 stay as written; where this text differs, it governs. conjecture1_proved = False.

## A. The record, including the programme's own (LV-B1)

- **What 39/17 would add** (bb, exact arithmetic): 39/17 = 3/(2 − 9/13). Against Guth–Maynard alone the claim is new only on
  (9/13, 46/65 = 0.70769…), where 15/(3+5σ) > 39/17; L0's reproduction of TTY Table 2 decides the rest.
- **The programme's own zero-free half-plane.** On Arda main, ζ is zero-free for Re s > 7/8 (RH_zeta_zero_free_seven_eighths; #662,
  #667, #669; judged and granted; unrefereed) and for Re s > 0.874957 (Liu's improvement; #692, #697, #698; L0 to confirm the exact
  statement and node). So N(σ, T) = 0 for σ > 0.874957 on the record, and TTY Table 2 predates it. Comparisons of A(σ) are made on
  [1/2, 0.874957], and ANTEDB is pinned by commit.

## B. Conditional inputs (LV-B2) — USER

Item 2 is amended to say how QRH(7/8) / QRH(0.874957) count. **Option (i), bb's recommendation:** they are allowed, labelled "rests on
QRH(θ), kernel-checked, unrefereed", and the label is carried into any verdict that uses them. **Option (ii):** they are excluded, and
item 2 forbids them like any conditional input. [USER'S CHOICE, 2026-10-18: option (i), "Allow, labelled"]

## C. Calibration (LV-B3) — USER

Large-value and energy estimates are coefficient-agnostic. A density proof's ζ-input is NOT "an Euler product": the record has exact
density fakes WITH an Euler product, membership PROVED (X1b, RECORDED):
- H = ζ(s)P(3^{−s}): zero rows on Re s = 0.12521 and 0.87479 (P's inverse roots have |T| = 0.38249, 0.87149, per bb); keeps E, I, U, Γ,
  S, R; fails only N. Gdiv has the same zeros.
- F_z = ζ(s)(1 + z·2^{−s} + 2·4^{−s}): zero rows at Re s = 1 (z = 3), 1.772 (z = 4), 3.292 (z = 10), so N(σ, T) ≫ T for every σ ≤ 1;
  fails only N.
- DH (and EP-type): no Euler product; ≫ T zeros in every strip 1/2 < σ₁ < σ < σ₂ < 1 and zeros in σ > 1 (Davenport–Heilbronn 1936;
  Bombieri–Ghosh 2011 survey, FROM MEMORY in bb's review, to be CITED-READ by L0). Every shape here has exponent A(σ)(1 − σ) < 1 for
  σ > 1/2, so any such strip refutes a density bound that applies to DH verbatim.
- TW is NOT a density fake (its zeros are ζ's plus ρ₀, ρ̄₀).

The ζ-input a density proof needs is the local-root bound |α_p| ≤ 1, which keeps the mollifier's coefficients ≪ n^ε; inside E + N + R
it is derived (X2, RECORDED), so R = a(n) ≪ n^ε alone is not enough (CX-1's lesson). **Item 4 (replaced):** the candidate names its
ζ-step and shows that step false on each density fake at that fake's defect: DH/EP at the Euler product; H and F_z at the local-root
bound (N); Gdiv at R. **This restricts CORE's closure rule (i) to the density fakes and their defects: a modification for the user's
approval [USER'S CHOICE, 2026-10-18: "Approve the restriction"]; clause (ii) (quadratic ζ_K consistent with the verified zeros) stands.**

## D. V0's protocol (LV-B4)

(i) Pin the repository at commit ee2a8a32 (L0's clone) and build only under landrun with no network (building runs untrusted code).
(ii) Audit the dependencies: Mathlib upstream at 065356127b1d with no patches; third_party/; lakefile options. (iii) Comparator and
nanoda at the repository's Lean v4.35.0-rc2 (our pins are older; install separately), with positive and negative controls. (iv) A
BLIND Challenge on Mathlib primitives, written by an agent that has not seen the repository's statement or L0's summary of it; two
variants (zeros counted with multiplicity, and distinct zeros); quantifiers ∀ε ∃C ∀σ ∀T; no hypotheses, no instance arguments. The
repository's own Challenge.lean / comparator.json are NOT used. (v) #print axioms and a grep (sorry, native_decide, ofReduceBool,
implemented_by, extern, unsafe, debug.skipKernelTC), as supporting evidence only. (vi) Outcomes: VERIFIED / STATEMENT DIFFERS / DOES
NOT BUILD or NON-STANDARD AXIOMS / UNDETERMINED; "refuted" only for a located mathematical error. (vii) For V0, items 0, 2, 5, 6, 7
apply; item 1 is replaced by the kernel check; item 4 becomes the reading of where the new input enters. A hand read is needed only for
gate (a)'s "where the new input comes from", not for soundness.

**Governance (bb's Q3, widened).** Nothing about V0's result leaves the team without the user's word: no contact with the author, no
issues, PRs, comments, stars or public forks; no Zulip (the user writes any post); results are phrased about the artefact at the
pinned commit, never about the author; a negative goes to the user first. The repository is AGPL-3.0-only for new material, so none of
its code enters our public or Apache-licensed repositories.

## E. KT-LV1 v2 (the test)

A candidate is a claimed bound A(σ) ≤ A*(σ) on a stated range (or a claimed large-value / energy estimate with its claimed consequence
for A). It PASSES KT-LV1 v2 iff, in writing, it does items 0–7.

0. **Statement and record.** The claim is stated exactly (constants, quantifiers, ranges, the meaning of N(σ, T)) and compared with the
   record as READ — TTY Table 2 / ANTEDB at a pinned commit, AND the programme's zero-free half-plane (§A) — on [1/2, 0.874957]. It is
   strictly better somewhere, or it is recorded as a reproduction.
1. **A complete proof.** Every step PROVED or CITED-READ with theorem number and location; nothing load-bearing FROM MEMORY or
   CITED-SECOND.
2. **Unconditional, with the QRH ruling of §B.** No Lindelöf, density hypothesis, Montgomery's large-values conjecture, GRH or
   exponent-pair conjecture. QRH(7/8) / QRH(0.874957) per the user's choice in §B.
3. **Exact arithmetic.** Every exponent, crossover and optimisation in exact rational (or algebraic) arithmetic; the decisive ones
   kernel-checked (Lean decide / norm_num) or re-derived by bb.
4. **Calibration: where ζ enters (§C).** The candidate names its ζ-step and shows it false on DH/EP (Euler product), H and F_z
   (local-root bound) and Gdiv (R), each at its own defect. A proof that would apply verbatim to any of them is refuted.
5. **Consistent with known limits.** No contradiction with a theorem or known extremal example: A(1/2) = 2 cannot be reduced
   (N(1/2, T) ≥ N(T)/2); the zero-free half-plane σ > 0.874957 (§A); and any large-value estimate stronger than Montgomery's conjectured
   LV(σ, τ) ≤ 2 − 2σ in some range must exhibit why the known examples do not apply.
6. **Independent check.** For a paper proof, bb re-derives the load-bearing steps. For a Lean proof, the protocol of §D, done by the
   team, never taken from the claimant.
7. **Not RH.** The memo states that the result does not touch RH (CORE's (W)): N(σ, T) = o(T) is not N(σ, T) = 0.

**Calibration.** CORE closure rule, quoted verbatim in PLAN.md §3 (CORE.md :40–44; excerpt md5 b4b316ff; file 263fc7da), read for
LV-1 as §C states (clause (i) restricted to the density fakes, subject to the user's approval; clause (ii) unchanged).

**Stop rule.** The round stops at its gate if, after L0–L2, no candidate passes items 0–6 on paper and V0 has given its outcome on the
39/17 claim — VERIFIED, STATEMENT DIFFERS, DOES NOT BUILD / NON-STANDARD AXIOMS, or UNDETERMINED (with what blocked it).

**Gate 0 question.** (a) What is V0's outcome on N(σ, T) ≪ T^{(39/17)(1−σ)+ε} at commit ee2a8a32, and, if VERIFIED, where does its new
input enter? (b) Is there a new, verified improvement to A(σ) on [1/2, 0.874957] that passes KT-LV1 v2? If neither: what does L1 show
about where an improvement would have to come from?

## F. Track changes

L0 continues (read-only, no build); it also CITES-READ the DH strip result and confirms the programme's half-plane nodes, and runs
expdb pinned with no network. L2 additionally checks whether the zero-free half-plane σ > 0.874957, fed into ANTEDB, moves A(σ) just
below 0.874957. V0 runs the §D protocol. L1 and L3 as in PLAN §2.

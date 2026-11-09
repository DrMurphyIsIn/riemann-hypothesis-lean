# LV-1 gate 0: large values and zero density (lead, [session id], 2026-10-18) — FINAL (= recorded draft v5 51706a2a; recorded by bb, REVIEW_GATE0_LV1 08e2f640)

conjecture1_proved = False. All the work is AI work. Nothing here is progress on RH: a zero-density bound, however sharp, never gives
N(σ, T) = 0 (CORE's (W)). Reviews are AI reviews by bb (the Riemann Auditor), NOT operator read-backs. GOVERNANCE (KT-LV1 v2 §D): nothing
in this gate leaves the team without the user's word; results are stated about the artefact at the pinned commit, never about its
author; no contact; the external code is AGPL-3.0-only and none of it enters our repositories.

## Gate (a): the external 39/17 claim

**Outcome: VERIFIED (bridge-verified at commit ee2a8a32be49a4f73c7386e9dffdea24d7e3d8c0), with an extraordinary-claim caveat:
kernel-checked, not refereed.** From source (V0c, srcbuild.md c4eb78e5, recorded REVIEW_V0c e7fdd762): Mathlib and its dependencies
rebuilt from the git objects at the pins with no cache, network denied; all 8915 downloaded module oleans byte-identical to the
from-source build; both blind challenges accepted again by both kernels on the from-source tree, both tampers rejected; bb rebuilt
lean4export 6cea9778 and Comparator 32bd61da from git with no barrel, binaries identical. ℓ² test (V0e, l2test.md FINAL
6614cee3; recorded REVIEW_V0e 9a58b15d): branch 2, SETTLED for the literature read — no ℓ²-normalised family
in Bourgain 1991/1993/2002, Enflo–Gurariy–Seoane-Sepúlveda 2014 (Thms 2.2, 2.5) or GM 2024 lies in (R)'s range (every admissible
EGS family has σ < 3/4 strictly); the ℓ²-normalised form of (R) (V0eL2.large_values_l2, proved by `exact MathCollab.Density.large_values`) is
accepted by the Lean kernel AND nanoda via Comparator v4.35.0-rc2, and a tamper doubling the ℓ² bound is rejected at statement
comparison (l2test.md §2.5; logs l2_positive 8e56d9cc, l2_tampered 16e6ec0c). So the ℓ² form of (R) is kernel-checked by two kernels
(local, not refereed), and no ℓ² extremal example on the record contradicts it. Side fact (V0e, bb-checked): the EGS supershort family at (σ, τ) = (7/12, 5/2) has LV = 2 > 23/12,
the value of (R)'s formula there, so σ > 3/4 is load-bearing for the ℓ² form; out of range, not a contradiction.

- **What was checked.** An independently written blind statement (V0a, BlindChallenge.lean 4cab7cec, recorded REVIEW_V0a 3a589f45):
  for every ε > 0 there is C such that for 1/2 ≤ σ ≤ 1 and T ≥ 2 the zeros of Mathlib's riemannZeta with Re ρ ≥ σ, 0 < Im ρ ≤ T,
  counted with multiplicity (ℝ≥0∞-valued, so an infinite set fails), number at most C·T^{(39/17)(1−σ)+ε}. A one-way bridge
  (BridgeSolution.lean 9e244e88) derives it from the external theorem GuthMaynard.Improvement.global_density_uniform; Comparator
  (tag v4.35.0-rc2) with the Lean kernel AND nanoda accepts, with only propext, Classical.choice, Quot.sound; a tampered statement and a
  forbidden axiom are rejected (V0b verify.md f0d95549 with Erratum 1, recorded REVIEW_V0b fdbe166a). Replayed independently by bb in its own clone,
  sandbox and Comparator build (REPLAY_V0 76209416, now cf8e9f90 with the barrel disclosure and the prune notes; binaries byte-identical to the tag).
- **Trust base (named, after V0c).** The git objects at the pins (Mathlib 065356127b1d, its dependencies, the external repository,
  lean4export 6cea9778, Comparator 32bd61da); the official Lean v4.35.0-rc2 release (11acb17e, not built from source); nanoda_bin
  3a240721; macOS sandbox-exec run as root; this machine. Neither cache.mathlib.org nor reservoir.lean-lang.org is in it (V0b's tree
  also took two Reservoir barrels, batteries and lean4export — verify.md Erratum 1 — both since reproduced from source). The counting
  definitions are those of verify.md §7. The build ran under macOS sandbox-exec with network denied (not landrun).
- **Where the new input enters (V0b §7.1; L1 recorded cb4d6a98).** A coefficient-agnostic large-value estimate,
  GuthMaynard.Improvement.middle_range_large_values: LV(σ, τ) ≤ max(2 − 2σ, 18/7 + 6τ/7 − 4σ) for τ ∈ [6/5, 5/3]. It implies L1's C1
  (LV(σ, 17/13) ≤ 3 − 3σ on (9/13, 46/65)), which SUFFICES for 39/17 by TTY Cor. 43 (necessity is Heuristic 54 only, "not fully
  rigorous"); it improves Guth–Maynard's τ-term at τ = 17/13 by N^{1/65}. Against Guth–Maynard alone the claim is new on (9/13, 46/65).
  Component 2's argument was reconstructed in outline by V0d but not fully determined (mathread.md b32f3a49, recorded REVIEW_V0d 9138841b).
- **The extraordinary component (V0d; bb confirmed by reading the source).** The proof's cone contains MathCollab.Density.large_values:
  (R) LV(σ, τ) ≤ max(2 − 2σ, 3 − 4σ + τ/2) for σ > 3/4, τ ∈ [1, 3] (V ≥ N^{3/4+κ}, T^{1/3} ≤ N ≤ T, 1-bounded coefficients). It is
  beyond the published record (3/4 against Guth–Maynard's 9/10 at (3/4, 3/2); 47/68 against Bourgain's 14/17 at (13/17, 3/2)), not
  uniformly stronger (Jutila wins at (7/8, 13/8)), never below 2 − 2σ, and by Cor. 43 alone gives the density hypothesis for every
  σ > 3/4 (zeta_density_bound, beyond Bourgain's 25/32) and, with Heath-Brown's twelfth moment, A ≤ 3/(2σ) there. V0d: "kernel-checked;
  statement faithful; argument reconstructed with no gap found by V0d; not refereed" (Halász–Montgomery duality with a dyadic amplifier;
  the off-diagonal energy reflected by the B-process; closed by a bootstrap that absorbs iff N³d(T)²/V⁴ < 1, the sole place σ > 3/4
  enters). A second blind challenge isolating DH on (3/4, 1) (BlindChallengeDH.lean 67c8df9d, recorded REVIEW_V0a2 02a89818) is
  bridged from zeta_density_bound and accepted by both kernels; its tamper is rejected (verify.md §9.7).
- **Dependence (bb, REVIEW_V0d item 7).** The 39/17 headline's MATHEMATICAL truth rests on component 2 plus published results (what it
  needs from component 1 is Huxley's 1972 bound, which (R) implies in its range); its LEAN PROOF routes through both. On (3/4, 1] the
  published record already gives A ≤ 20/9 < 39/17, so the headline does not need zeta_density_bound there.

## Gate (b): an improvement of our own

None. No candidate of the team's was proposed in LV-1; the search for one continues in round MQ-1 (target: a large-value estimate
beating the mean-value theorem just below σ = 9/13, the only route below 39/17; mq1/PLAN.md Addendum 1).

## What the round established besides (a)

- L0 (recorded dd260879): the literature baseline read with locations; TTY Table 2 reproduced exactly two ways; the programme's own
  zero-free half-plane σ > 0.874957 confirmed; DH's off-line zero strips CITED-SECOND only (primaries not reached).
- L1 (recorded cb4d6a98): the exact large-value map; the improvement windows; C1 suffices for 39/17; no structured example in the open
  gap; CONJECTURED C1′.
- T1 (Telperion on V0's artefacts; telperion.md 2c6c934b, recorded REVIEW_T1 0b0ed76b). Negative-control battery: both genuine twins PASS
  (the two blind challenges against V0b's bridge solutions, Lean kernel + nanoda), and 24 of 24 statement mutants (12 per challenge:
  10 stronger, 7 weaker, 2 equivalent, 3 stronger in form but equivalent given a classical ζ fact, 2 name swaps) are REJECTED at Comparator's statement match; the weaker and equivalent ones (of both kinds) test the gate's
  syntactic strictness (structural equality, Compare.lean:85), not logic. 72 exponent-arithmetic statements of the LV-1 record
  (decisive rationals and V0d's exponent identities) proved by norm_num / linarith / nlinarith / ring, axioms propext,
  Classical.choice, Quot.sound only, accepted by both kernels; a one-character tamper (9/13 -> 9/14) is rejected. Faithfulness: an
  independent exact re-implementation agrees with L1's LV map at every recorded value and with V0b's lv_arith at all 20; 23 of 25
  checks VALIDATED, the other 2 deliberate probes that locate what L1's "min over polytopes" assumes. One finding: ANTEDB's
  Bourgain polytope 6 has rho-coefficient 0 and bounds nothing (the issue already HELD on the record by the user's ruling); at the
  three decisive points where L1's best bound is Bourgain's, the intended row gives the same value — kernel-checked at (13/17, 3/2) (T1); identical rows at
  τ = 3/2 give the same at the other two, (17/22, 3/2) and (41/53, 3/2) (bb, exact; not kernel-checked; ANTEDB's own evaluation
  is left to L2) — so L1's values stand; none of these points is in the 39/17 window. All sandboxed; one typecheck ran with ARDA_LEAN_SLOTS=2 before the lead's reminder (recorded, T1 §3.3).
- Two upstream issues in the Tao–Trudgian–Yang exponent database (literature.py :812, a Bourgain row that bounds nothing;
  zero_density_estimate.py :447, a sign error), both checked by bb, HELD on the record by the user's ruling.

## Statuses

- Kill test of record: KT-LV1 v2 = LV-1 PLAN.md (file 6fa6d28b) Addendum 1 (md5 51dea875), user-approved with §B option (i), allowed with the label, and
  §C, the restriction approved, recorded by bb (REVIEW_PLAN_LV1 78090fce). For V0 the items that apply are 0, 2, 5, 6, 7 (§D(vii)).
- Calibration (KT-LV1 v2 §C): V0 verifies an external artefact and proposes no mechanism of ours, so item 4 does not apply.
- V0 against the items that apply (§D(vii)):
  - 0 (statement and record): MET. Stated exactly in the blind challenge (multiplicity and distinct forms, ℝ≥0∞-valued); against TTY
    Table 2 as read (L0 dd260879, reproduced exactly two ways) it is strictly better only inside (9/13, 46/65), and sup A = 39/17 with
    Table 2 elsewhere (L1 cb4d6a98).
  - 2 (unconditional): MET. Axioms propext, Classical.choice, Quot.sound only; no hypothesis of the theorem is Lindelöf, DH,
    Montgomery's conjecture, GRH or an exponent-pair conjecture (blind statement; V0d's read of the cone). QRH is not used.
  - 5 (known limits): MET with the caveat. A(1/2) = 2 untouched (39/17 > 2); consistent with the half-plane σ > 0.874957; (R) is
    stronger than published large-value bounds but never below Montgomery's 2 − 2σ, and the known extremal examples (Bourgain's
    block; the EGS families) do not reach σ > 3/4 (V0e, recorded). The ℓ² variant is two-kernel accepted (l2test.md §2.5).
  - 6 (independent check): MET for a Lean proof. Team-run sandboxed build and Comparator with two kernels (V0b), independent replay
    (bb), from-source rebuild (V0c), math read (V0d); nothing taken from the claimant.
  - 7 (not RH): MET. Stated in this gate and in every V0 memo.
- Not progress on RH.

## Not verified

The truth of the mathematics beyond the kernel (no referee; component 2's analysis not fully reconstructed); the DH-strip primaries;
WeylPort unread; the trust base items named above (the official Lean binaries, nanoda, sandbox-exec, this machine).

## What would change the verdict

A located mathematical error in the cone (a statement whose Lean form is weaker than it appears, or an analytic step that is false); a
trust-base defect (toolchain, nanoda, Mathlib); an in-range ℓ² counterexample, since the ℓ² variant is now two-kernel accepted (the pre-fixed ALARM of V0e's decision table).

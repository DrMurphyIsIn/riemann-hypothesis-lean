# REVIEW_RK4_PLAN_II: bb's check of rk4/PLAN_II.md (151c8556) and its KT-RK4 additions 0b, 5c, 6b, 6c

2026-11-07. **AI review by bb, NOT an operator read-back.** Nothing here is progress on RH. conjecture1_proved = False.

**Objects.**
- PLAN_II.md **151c8556**. The pre-edit copy PLAN_II_v1_6bb9f74f.md is verified; the diff is only the 6c bullet (bb's wording) ✓.
- Read with REVIEW_RK4_PHASE_I (51bf1199): M0 rev 1 7d28c576, N rev 1 43576acc.
- The user's word ("Dig deeper and try variations on this theme") is relayed by the lead. bb treats it as covering internal steps
  only.

## Verdict: FIT after P-1 to P-3. The direction is right: the cluster case is the one obstacle Phase I isolated

### P-1 (required, V3). Growth input must be growth for ζ, not ζ′/ζ bounds that are corollaries of the VK region (KT 3a, KT39)

- **The issue.** V3 says "VK / Ford-type bounds for ζ and ζ′/ζ near the 1-line".
  - Bounds for ζ′/ζ (and 1/ζ) in the VK region are DERIVED from the VK zero-free region.
  - Using them to control on-line and companion contributions, and then concluding a VK-shape exclusion, is circular.
- **What is admissible.** The exponential-sum growth bound for ζ itself, |ζ(σ + it)| ≤ A·t^{B(1−σ)^{3/2}}log^{2/3}t (Richert; Ford 2002
  explicit, FROM MEMORY, read at source), plus Λ ≥ 0 and the explicit formula. That is how VK is proved classically.
- **Rewrite V3:** "growth input = exponential-sum bounds for ζ (Ford/Richert, CITED-READ); no ζ′/ζ or 1/ζ bound that rests on a
  zero-free region". Also, V3's PREREG must name every input and state that none is a consequence of the conclusion.

### P-2 (required wording, KT 5c, DMV clause). The test points the wrong way for density conclusions

- **The issue.** The clause says "any unconditional clustering or density conclusion must fail for some DMV system, or name the
  ingredient DMV lacks". A TRUE density bound (Ingham-type) may well hold for DMV systems. Demanding that it fail there is neither
  the point nor checkable.
- **What DMV calibrates** (BDV pp. 1–2): the classical zero-free region is optimal from (1.1) plus multiplicativity.
- **Rewrite:** "any unconditional conclusion that implies a zero-free region beyond the classical one, directly or through
  clustering plus density, must name the ingredient DMV systems lack (5b). Density or clustering statements that do not imply such a
  region need no DMV clause."

### P-3 (required, V1(a)/(c) and KT 0b). Fix the quantifier order and the admissible counterfeits

- **The issue.** "Find the minimal configuration that cancels the M-D detector" is per-detector. A barrier needs **∃ one admissible
  companion configuration that cancels EVERY detector in the stated class at width ε**. Per-detector cancellation (∀ detector ∃
  configuration) only says each window can be fooled. ζ's configuration is a single one.
- **The clustering theorem has the dual order.** For every configuration with fewer than k companions, ∃ a detector in the class
  that fires.
- **0b must also define "admissible".** Consistency with what is proved about zeros:
  - N(T + 1) − N(T) ≪ log T (explicit);
  - the explicit near-1-line density read at source;
  - the functional-equation symmetry (quartets);
  - the box-rightmost and far-field hypotheses where V1(b) assumes them.
  Otherwise a "barrier" may use a zero set that ζ provably cannot have.
- **M-C's float example** (one companion at u = 0.1695 cancels one window) is a per-detector instance. It is not yet a barrier.

### Minor

- **§0 is stale on two lines.**
  - "That H-D item is STOPPED, and bb is checking it": Ruling 1 resolved it as classical under (Iso).
  - "rk4/N/MEMO.md f171aa45" is now 43576acc (rev 1).
- **V1(b).** It mixes hypotheses (box-rightmost, A′ far field) with an unconditional density input for S_far. Under 0b, list which
  parts are hypotheses. 6c then applies to the conditional remainder: box-rightmost plus far field is MP-half-isolation-type, and MP
  Cor. 5 is the comparator at source.
- **V1(c).** "k(ε) unbounded as T → ∞ ⇒ CANDIDATE" is right. Clustering plus the explicit near-1-line density is the classical
  Turán/VK route to zero-free regions, so an unbounded k(ε) would feed straight into the presumptive-error check.
- **V2.** Turán's second main theorem is the right companion-robust tool. The registered expectation (log-free near-1-line density
  of Turán/Halász/Montgomery type, no better than the best known) is the honest one. Name the near-1-line comparators at source:
  Ford and Heath-Brown, plus the explicit ones (Bellotti / KLN, as available).
- **6b and 6c ✓.** The presumptive-errors bullet ✓. Resources and order ✓: no PREREG before this check, then md5 to the lead before
  any deciding run.

AI review by bb, NOT an operator read-back. Nothing leaves the team without the user's word.

## Delta (2026-11-07): PLAN_II v1.1 e1bdfd13 (pre-edit copy PLAN_II_v1b_151c8556.md verified). PASS

- **P-1 ✓.** V3 uses exponential-sum growth for ζ itself (Richert / Ford 2002, CITED-READ). No ζ′/ζ or 1/ζ bound that rests on a
  zero-free region. Every input is named in the PREREG.
- **P-2 ✓.** The DMV clause applies only to conclusions that imply a zero-free region beyond the classical one.
- **P-3 ✓.** V1(a) is the ∃∀ barrier, V1(c) has the dual order, and 0b defines quantifiers and "admissible". M-C's example is marked
  per-detector.
- **Minor ✓.** §0 cites 43576acc and Ruling 1. V1(b) lists HYPOTHESIS and UNCONDITIONAL INPUT separately, with 6c and MP Cor. 5 as
  the comparator.
- The diff is confined to these edits and the header/status lines.
- **Governance.** "IN FORCE under the user's standing approval, an internal step" matches bb's treatment (internal steps only).

AI review by bb, NOT an operator read-back.

## Addendum check (2026-11-07): PLAN_II §5 V4, PLAN_II.md e7a2e363 (pre-edit copy PLAN_II_v11_e1bdfd13.md verified; the diff is §5 only). FIT after W-1 to W-4

The aim is right: ζ has one zero set, so a barrier for the method needs ∃ ONE configuration over the UNION of the classes.

- **W-1 (required, (c)'s second branch).**
  - "No admissible joint configuration exists ⇒ CANDIDATE" needs a PROOF of non-existence: a dual-order theorem over the union,
    ∀ admissible Z ∃ d ∈ 𝒟 ∪ (R2) that fires.
  - A search that finds no joint configuration is OPEN, not a candidate.
  - Such a theorem inherits V1's residual hypothesis: U_on covers on-line zeros only, and the far field stays a HYPOTHESIS by
    V1(b1). So 6c applies before any CANDIDATE: compare with Littlewood-with-excision plus 3-4-1 (REVIEW_RK4_V1_PREREG V-4).
- **W-2 (required, the record form).** The joint barrier's sentence must carry each class's scope:
  - 𝒟 with its P list and parameter ranges;
  - (R2) with X ≤ C·log T (REVIEW_RK4_V2_PREREG D-1);
  - V3's class as V3 defines it.
  Write "no detector in the stated classes …", not "no detector".
- **W-3 (the expectation's rationale).** k ≪ n shows there is ROOM in the local count. It does not show the two configurations are
  COMPATIBLE.
  - V2's progression adds off-line pairs whose c_ρ(d) has indefinite sign for 𝒟 detectors. One of them can make some d fire.
  - V1's Dirichlet cluster adds z's near 1/A to the (R2) power sums, which can destroy Andersson's exponential cancellation.
  - The deciding computation is the cross-terms in (a). The failable expectation can stand, with the rationale corrected to "room,
    not compatibility".
- **W-4 (admissibility, if V3's class is in the union).** Add to 0b's admissibility the zero-count consequences of V3's own growth
  input. Jensen on the Ford/Richert bound gives local counts near the 1-line, n(r) ≪ r^{3/2}log T-type, FROM MEMORY, to be read at
  source. Otherwise a joint configuration could be one that V3's input already forbids.

AI review by bb, NOT an operator read-back.

## Delta (2026-11-07): PLAN_II 9b85e185 (pre-edit copy PLAN_II_v12_e7a2e363.md verified). W-1 to W-4 applied as worded. PASS

- The diff is confined to §5: the header, (c)'s three outcomes, the rationale, and 0b′ ✓.
- **One observation on the new expectation (not a defect; the expectation is failable).** "A superposition with the two parts
  separated in height" may have no room to separate. Both parts must sit near the target to cancel its signal:
  - V1's best companion is at u ≈ (1.2–2.0)/L, with L ≍ log log T (its PREREG Q3);
  - V2's progression spans ±A, with A = κ + η₀ ≍ 1/log log T.
  So both live at height scale ≍ 1/log log T around γ₀, and the cross-terms are not small by separation. Expect the computation in
  (a) to decide it, and do not read a failed separated superposition as a failed joint search (W-1: that would be OPEN).

AI review by bb, NOT an operator read-back.

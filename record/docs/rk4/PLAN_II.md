# RK-4 Phase II: variations aimed at the one obstacle RK-4 isolated (round plan, v1.1, 2026-11-07; after bb REVIEW_RK4_PLAN_II 1b8223cb P-1..P-3; pre-edit copies PLAN_II_v1_6bb9f74f.md, PLAN_II_v1b_151c8556.md)

The lead's plan, on the user's request (2026-11-07) to dig deeper and try variations on this theme. It continues RK-4, which is held
open and not yet gated. KT-RK4 (PLAN.md §4, IN FORCE) applies verbatim, with the additions in §3 (bb FIT after P-1..P-3, applied as worded;
IN FORCE under the user's standing approval, an internal step). conjecture1_proved = False. Nothing here is progress on RH.

## 0. What Phase I isolated, and why these variations

**What Phase I found** (rk4/M/MEMO.md 7d28c576, rk4/N/MEMO.md 43576acc; both bb PASS, REVIEW_RK4_PHASE_I 51bf1199):
- On the full class S_L(κ), the multi-height combination gains nothing (M-S).
- On the sign-changing cone it certifies further (M-N). With (Iso) ("every other zero is on the line") it would exclude a strip of
  width ≍ ½log(a_1/a_0)/log log T near the 1-line. bb Ruling 1: that H-D item is the classical shape under (Iso), re-derived; not a finding.
- Unconditionally it excludes nothing (Prop M-C). A single companion zero (offset 0.17 at unit height distance) cancels the
  detection, +7733 against −7742.
- N: averaging over heights is blind to β (N1). A′-isolated zeros are counted at T^{3/2−σ}, weaker than Ingham. No count of all
  zeros (P4).

**The single remaining obstacle in the window frame** is the CLUSTER case: companions near the target, W1C-B2 (SKETCH),
Maynard–Pratt's "bows". Positivity alone is DMV-capped at the classical region (KT-RK4 5b). So every Phase II variation must:
(a) attack the cluster case;
(b) name the non-DMV ingredient it brings in.

**Registered lead expectation (failable).** Each variation ends in a proved barrier, or recovers a known result:
- V1: one bow partner always suffices, so the barrier is MP's obstruction made quantitative;
- V2: Turán / Halász-type density near the 1-line, no better than the best known;
- V3: the window frame reproduces VK up to constants, or loses to it.

A result beyond the best known density, beyond VK, or an unconditional exclusion is a CANDIDATE. On a candidate the track STOPs,
claims nothing, and waits for bb.

## 1. Tracks (Fable; at most 3 concurrent including the Telperion overlay agent)

- **V1 (FULL; rk4-M0 continues): the cluster law for the multi-height detector.**
  - (a) **Cancellation budget, with the barrier quantifier (bb P-3).** A barrier is ∃ ONE admissible companion configuration
    (k zeros, displacements η_i ≤ η, height offsets u_i, near T and 2T) that cancels EVERY detector in the stated class at width ε.
    Per-detector cancellation (∀ detector ∃ configuration, as in M-C's u = 0.1695 float example) is not a barrier. Is k = 1 enough
    in the ∃∀ sense? At what |u|? (Arb.)
  - (b) **The rightmost-zero version.** Replace (Iso) by the following, listed separately (bb minor):
    - HYPOTHESIS: ρ₀ is rightmost in a box |γ − γ₀| ≤ H;
    - HYPOTHESIS: the A′ far field (W1C Theorem A′, :15, :50);
    - UNCONDITIONAL INPUT: an EXPLICIT zero-density theorem for S_far, read at source: KLN (Kadiri–Lumley–Ng) or Bellotti. This is
      W1C-B1.
    This is MP's half-isolation idea in the window frame. It must state exactly which companions are still admissible. KT 6c applies
    to the conditional remainder, with MP Cor. 5 (read at source) as the comparator.
  - (c) **The outcome.** One of two:
    - a clustering THEOREM, with the dual quantifier order: for EVERY admissible configuration with fewer than k(ε) companions
      within distance d at displacement ≥ η − δ, ∃ a detector in the class that fires;
    - or a proved barrier in the ∃∀ sense of (a).
    If k(ε) is unbounded as T → ∞, that is a CANDIDATE: STOP. (Clustering plus explicit near-1-line density is the classical
    Turán/VK route to zero-free regions, so an unbounded k(ε) feeds straight into the presumptive-error check.)
  - (d) M0 OPEN 3: the pole-law member θ_p = argmin P, and whether P(π) > 0 changes M-N.
- **V2 (ONE memo; rk4-N continues): Turán power sums in place of a fixed P.**
  - Turán's second main theorem bounds max_{ν∈[M,M+N]} |Σ b_j z_j^ν| from below for ANY configuration. That is the classical
    companion-robust tool.
  - Replace the fixed coefficients a_j by a power-sum choice over the heights νT, ν ∈ [M, M+N], in the window frame. Quantify the
    T^{c(1−σ)} cost (M0 OPEN 2) at σ = 1 − c/log log T.
  - Registered expectation: log-free near-1-line density of Turán / Halász / Montgomery type, no better than the best known.
  - Compare at source with Ford and Heath-Brown, and with the explicit forms (Bellotti, KLN), as available.
  - The non-DMV ingredient is the integer mean-value / large-sieve input. N says where it enters.
- **V3 (ONE memo; a new agent when a slot frees): growth input in the window frame against VK.**
  - Growth input = exponential-sum bounds for ζ ITSELF, |ζ(σ + it)| ≤ A·t^{B(1−σ)^{3/2}}log^{2/3}t (Richert; Ford 2002 explicit;
    CITED-READ), plus Λ ≥ 0 and the explicit formula, to control the on-line and companion contributions in place of (Iso).
  - NO ζ′/ζ or 1/ζ bound that rests on a zero-free region: those are corollaries of the VK region, so circular (bb P-1; KT 3a,
    KT39). V3's PREREG names every input and states that none is a consequence of the conclusion.
  - Does the window frame reproduce VK, lose to it, or (presumptive error) beat it? That is a calibration theorem: is the window
    frame lossless relative to the classical frame?

## 2. Order

1. bb checks this plan and the §3 additions.
2. V1 and V2 may read sources now. PREREG.md is written only after bb's check, and its md5 is sent to the lead before any deciding
   run.
3. V3 starts when a slot frees.
4. Then GATE_RK4, covering Phase I and Phase II. RK-4 is held open with RK-2 and RK-3 unless the user closes them.

## 3. KT-RK4 additions for Phase II (IN FORCE)

- **0b. Cluster claims state the companion class exactly:** displacements, height window, multiplicities, and the far-field budget.
  A clustering theorem must name the configuration it rules out and be FAILABLE by a certified counterfeit.
  - **Quantifiers (bb P-3).** Barrier: ∃ one admissible configuration cancelling EVERY detector in the class. Clustering theorem:
    for every admissible configuration with < k companions, ∃ a firing detector.
  - **"Admissible"** means consistent with what is proved about zeros: N(T + 1) − N(T) ≪ log T (explicit); the explicit
    near-1-line density read at source; the functional-equation symmetry (quartets); and the box-rightmost and far-field
    hypotheses where V1(b) assumes them. A barrier built on a zero set ζ provably cannot have is void.
- **5c. Cluster calibration.**
  - DH's certified off-line zeros (external/berzai_dh/certs/arb_all_above2000.jsonl). Where DH has clusters, the clustering
    statement must not "exclude" them through any input DH satisfies, or it must name the input DH fails.
  - DMV systems (bb P-2): any unconditional conclusion that implies a zero-free region beyond the classical one, directly or through
    clustering plus density, must name the ingredient DMV systems lack (5b). Density or clustering statements that do not imply
    such a region need no DMV clause.
- **6b. Density outputs are compared at source** with the best known near the 1-line (Ford; Heath-Brown; KLN / Bellotti explicit)
  and in the bulk (Ingham, Huxley, Guth–Maynard). KT13 binds: density zero never gives emptiness.
- **6c (bb, REVIEW_RK4_PHASE_I fcf1b706).** A CONDITIONAL result is compared with the classical consequences of its OWN
  hypothesis, not with the unconditional VK / density records. Example: H-D under (Iso) is classically implied, via ζ* = ζ with
  the quartet divided out, Littlewood's bound for ζ*′/ζ*, and 3-4-1. A conditional result is a candidate only if the classical toolkit
  plus its hypothesis does NOT imply it.
- **Presumptive errors.** An unconditional region beyond VK, a density estimate beyond the best known at that σ, or an unconditional
  exclusion: STOP, claim nothing, and bb checks.

## 4. Resources

- **Agents:** Fable, at most 3 concurrent including the overlay agent.
- **Compute:** about 4 CPU-h for V1, 1 for V2 and 1 for V3; Arb with at most 4 workers.
- **Disk:** floor 40 GB; no Lean.
- **Stop rule:** no automatic next phase. The lead reports at the gate.

## 5. V4 (addendum, bb FIT after W-1..W-4 applied, REVIEW_RK4_PLAN_II 87943a75; 2026-11-07, on the user's approval to go deeper): ONE configuration against the UNION of detector classes

**Why.** V1 and V2 each test a barrier against ONE detector class:
- V1: the multi-height two-bump class 𝒟, with a Dirichlet-aligned cluster of k ≈ log log T / log 4 companions;
- V2: the Turán zero-side class (R2) with X ≤ C·log T, using Andersson's vertical progression at the target's real part.
ζ has ONE zero set. A barrier for the method as a whole needs ∃ ONE admissible configuration that cancels EVERY detector in
𝒟 ∪ (R2), and in V3's growth-assisted class where V3 gives one.

**Task (lead plus one agent, after V1 and V2 report).**
- (a) Does V1's barrier configuration also defeat (R2), and does V2's also defeat 𝒟? Compute both cross-terms in Arb.
- (b) If neither does, look for a joint configuration, for example a superposition. Is it still ADMISSIBLE under 0b, i.e. within
  quartets, Bellotti's local count n(r, 1+iγ₀) ≤ r(2 log T − 1) + 4, and outside the MTY/VK regions?
- (c) The outcome is one of three.
  - A JOINT barrier, the strongest record form, carrying each class's scope (bb W-2): "no detector in the stated classes (𝒟 in its
    stated ranges; (R2) with X ≤ C·log T; V3's class as defined) excludes anything beyond the classical consequences of its
    hypotheses".
  - A PROVED ∀Z∃d theorem over the union: every admissible configuration is detected by some d. Only that is a CANDIDATE (bb W-1). It
    inherits V1's far-field HYPOTHESIS, so 6c applies first (Littlewood with excision, plus 3-4-1). STOP, claim nothing, bb checks.
  - A failed search for a joint configuration, with no ∀Z∃d proof: OPEN, not a candidate.

**Registered lead expectation (failable; rationale fixed, bb W-3).** A joint barrier exists. k ≪ n ≈ 2 log T / log log T shows only
that there is ROOM, not that the configurations are COMPATIBLE. V2's progression adds indefinite-sign c_ρ to 𝒟, and V1's cluster
adds z's near 1/A that can break Andersson's cancellation. The cross-terms (a) decide it, and the expectation is that a superposition
with the two parts separated in height (so each part's cross-terms are small) defeats both.

**KT.** As §3. The quantifier is ∃∀ over the UNION. Admissibility is as in 0b. 6c applies to the conditional parts.
- **0b′ (bb W-4).** If V3's class is in the union, admissibility also includes the zero counts implied by V3's own growth input
  (Jensen's formula on the Ford/Richert bound, read at source).

### 5.1 V4 scaled down (2026-11-07, bb V-6, REVIEW_RK4_V1_PREREG 29e8711f; lead agreed)
- **(a1) DECIDED, no computation (bb, PROVED line).** Take the dlVP-subclass barrier, k = 1–2 companions. Any (R2) detector covering
  the k + 1 near terms has a guaranteed signal ≥ 1.007((k+1)/(4e(m+k+1)))^{k+1}|z₀|^ν (Turán), which is not exponentially small.
  So V1's barrier does NOT cap (R2).
- **(a2) ONE COMPUTED sup (rk4-N, 0.3 CPU-h).** Does Andersson's admissible vertical progression (V2-B, n ≤ n_adm) cap EVERY
  detector in 𝒟 (all 4 P, the stated ranges)? Use the fixed m0_lib / v1_float, and first re-run test_m0_lib_quadrature.py.
  - If yes, it is a JOINT barrier for 𝒟 ∪ (R2, ν/n ∈ (0, 2π)), the strongest record form, with scope as in W-2. Label it COMPUTED;
    Arb only if load-bearing.
  - If no, record V4 OPEN together with (a1).
  - V4 cannot yield a candidate: any ∀Z∃d proof inherits the far-field hypothesis, which 6c dominates.

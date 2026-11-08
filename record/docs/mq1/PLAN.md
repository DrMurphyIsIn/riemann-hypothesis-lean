# MQ-1: Meyer-set (quasicrystal) structure in large-value sets (lead: Riemann researcher, [session id], 2026-10-18)

conjecture1_proved = False. Nothing in this round is progress on RH: a zero-density bound never gives N(σ, T) = 0 (CORE's (W)). All
work is AI work; reviews are AI reviews by bb (the Riemann Auditor), NOT operator read-backs. Opened on the user's word, 2026-10-18:
"How can we improve it even further? Can we use quasicrystals?", then "Set it up". Order: the kill test is fixed (bb review, user
approval) before any track runs. LV-1's V0c (from-source Mathlib) and V0d (mathematical read) are still running; MQ-1 builds on the
external 39/17 result only as a target to beat, never as an input it relies on, until those land.

## 1. Where the improvement would have to come from (LV-1, recorded: L1 largevalues.md cb4d6a98, REVIEW_L1 e83bf9c1)

- The uniform maximum of the record-with-39/17 sits at σ = 9/13, where Ingham's 3/(2 − σ) (the mean-value theorem, MVT) meets the new
  curve. To go below 39/17 one needs, by TTY Cor. 43 (sufficiency only; Heuristic 54 for "natural"), a large-value estimate beating
  MVT just below σ = 9/13 at the critical length τ₀* = 3/A* > 17/13, AND beating the external middle-range estimate (or Guth–Maynard)
  just above 9/13.
- Below σ = 3/4 and for τ > 1 the large-value problem is completely open: only MVT is known (L1 §1, PROVED map); no structured example
  lands in the gap between MVT and Montgomery's conjecture LV ≤ 2 − 2σ (L1, COMPUTED at N ≤ 4096).
- In Guth–Maynard the hard case is the S3 term: large-value sets W of high additive energy. Their affine-transformation step (Prop.
  9.1) is sharp for random sets and for Farey-type rationals r/s with r, s ~ B (L0, CITED-READ); their energy term equals the energy of
  a disjoint union of Montgomery-extremal clusters (L1, CITED-READ).

## 2. The idea (lead's framing; to be tested, not assumed)

High additive energy means W ≈ W + W − W. The structured subsets of ℝ in this sense are approximate lattices and Meyer sets
(quasicrystals; Meyer's theorem: harmonious sets / sets with essentially discrete Fourier transform; Machado's structure theory of
approximate lattices). A large-value set W of a Dirichlet polynomial D(t) = Σ b_n n^{it} lives on the frequencies {log n}; for prime
supports these are ℚ-linearly independent. The proposed new input is an **inverse theorem**: a near-extremal large-value set must be
close to a model set (cut-and-project) whose internal space reflects a low-rank structure of the frequencies, and the ℚ-independence
of {log p} limits how large such a structured set can be. If true in a quantitative form at the (σ, τ) of §1, it is a
coefficient-agnostic large-value estimate of exactly the kind Cor. 43 converts into a smaller A.

Honest expectation: long odds. The S3 term is where the experts are stuck; the structural dichotomy is a different handle from
Guth–Maynard's, not a guaranteed one. The record's quasicrystal rounds for RH itself (QC-1, WALL-6) ended NO; this round targets a
density exponent, not RH.

## 3. Tracks

- **M0, the Bragg-peak screen (scores nothing; first).** Take L1's computed examples (lv1/L1/out/lv_examples.jsonl and its
  generator) and new near-extremal constructions; for each, the large-value set W at the windows of §1; compute its additive energy
  and its diffraction (the Fourier transform of the point measure on W, at resolution stated), and test for Meyer structure (Bragg
  peaks; W − W uniformly discrete up to a finite set; a fitted cut-and-project model). Report which examples are quasicrystal-like and
  whether high energy forces it at these N.
- **M1, the inverse theorem: literature and statement.** READ Meyer (harmonious sets), Lagarias (Meyer sets), Machado (approximate
  lattices), Bombieri–Taylor / Moody (model sets), additive-combinatorics inverse theorems (Freiman–Ruzsa in ℝ, Green–Ruzsa), and the
  large-value literature's structure results (Bourgain's large values with energy; Heath-Brown; Guth–Maynard §§9–11). State, exactly, the
  inverse theorem that would be needed at the windows of §1, and its consequence for LV(σ, τ) and for A via Cor. 43 (exact rationals).
- **M2, the attempt.** Try to prove the inverse theorem, or a weaker version that still moves A, using the ℚ-independence of {log p}
  (and only coefficient-agnostic properties). Score against KT-MQ1 before any claim.
- **M3, propagation and certification.** As LV-1 L2/L3: any candidate through the ANTEDB machinery (pinned, network-denied) in exact
  arithmetic, decisive numbers kernel-checked where feasible.

## 4. KT-MQ1 v1 (DRAFT, lead, 2026-10-18; for bb's review, then the user's approval; not in force)

A candidate is a claimed bound A(σ) ≤ A*(σ), or a claimed large-value / inverse estimate with its claimed consequence for A. It
PASSES KT-MQ1 iff it passes **KT-LV1 v2 items 0–7** (lv1/PLAN.md Addendum 1, md5 51dea875; with the user's §B and §C
rulings: QRH(0.874957) allowed only with its label; calibration on the density fakes at their defects) AND items Q1–Q4:

Q1. **The record it beats.** Item 0's record includes the external 39/17 curve ONLY as a target, labelled "kernel-checked at ee2a8a32,
    not refereed" (LV-1 V0, REVIEW_V0b d1baeb49); a candidate that USES the external development as an input says so, and is scored
    conditional on V0c/V0d's outcomes.
Q2. **The quasicrystal step is load-bearing and non-vacuous.** The Meyer-set / model-set structure is used at a named step, and that
    step fails for a set without it (shown by an example, certified or COMPUTED): a "structure" that every set has is not a use.
Q3. **Coefficient-agnostic, and where ζ enters.** The inverse theorem must hold for every Dirichlet polynomial with |b_n| ≤ 1 (or state
    its exact coefficient hypothesis); the ζ-specific step remains zero detection (KT-LV1 v2 item 4 and §C), unchanged.
Q4. **Consistent with the known examples.** The claimed estimate is satisfied by every example in M0 and by the extremal examples in
    the literature (Montgomery's ≫ N^{2−2σ}; Guth–Maynard's blocks and Farey-type sets), at the windows of §1.

**Calibration.** CORE closure rule (CORE.md :40–44; excerpt md5 b4b316ff; file 263fc7da), read as in KT-LV1 v2 §C (density fakes).

**Stop rule.** The round stops at its gate if M0 finds no quasicrystal structure in near-extremal large-value sets at the windows of
§1, or if M1 shows the needed inverse theorem is false (a counterexample family) or equivalent to a known open conjecture of at least
Montgomery strength, or if no candidate passes KT-MQ1 on paper.

## 5. Gate 0 question

Does high additive energy force Meyer-set structure in large-value sets of Dirichlet polynomials at the windows of §1, and does that
structure yield a coefficient-agnostic large-value estimate that moves the uniform exponent below 39/17 (or the record A(σ) somewhere
on [1/2, 0.874957]) while passing KT-MQ1? If not: what does the screen show, and what is the exact inverse statement that would be
needed?

## Addendum 1 (2026-10-18, lead): KT-MQ1 v2, approved by the user

Text follows verbatim from out/KTMQ1_v2_in_force.md (md5 706f6634). It supersedes §1–§5 where they differ; §1–§5 stay as written.

# KT-MQ1 v2 (IN FORCE from 2026-10-18, user-approved; appended to PLAN.md as Addendum 1)

Approval record: bb delta-checked the proposal (REVIEW_PLAN_MQ1.md 4815daa1; its gate-question fix applied before the user saw the
text). The user approved v2 as drafted (text as approved: out/KTMQ1_v2_as_approved.md). Only this header differs from the approved
text.

Amends PLAN.md §1–§5 (file md5 5c3d2613; snapshot out/PLAN_v1_as_sent.md) on bb's review [auditor's tree]/review_mq1/REVIEW_PLAN_MQ1.md
(md5 6647564c; AI review, NOT an operator read-back), items MQ-B1–MQ-B3 and the wording points, all accepted (with bb's delta-check gate-question fix, REVIEW_PLAN_MQ1 4815daa1;
pre-fix copy out/KTMQ1_v2_pre_gatefix.md), and on the user's
ruling after that review: "Reframe and proceed". PLAN.md §1–§5 stay as written; where this text differs, it governs.
conjecture1_proved = False; nothing here touches RH.

## A. The target, made explicit (bb's verification of §1)

Ingham's 3/(2 − σ) is increasing and reaches 39/17 at σ = 9/13 from the left, so A* < 39/17 uniformly needs a bound below Ingham on
some (σ₂, 9/13]: a NEW large-value estimate beating the mean-value theorem (MVT) at σ < 9/13 and τ just above 2 − σ (L1's open region;
Ingham was the record there from 1940 until Guth–Maynard). The external middle-range estimate cannot help there: its τ-term beats MVT
only for τ > 11 − 14σ, which exceeds 2 − σ when σ < 9/13 (bb, exact). **M1's explicit target is this estimate**, stated with exact
exponents at σ ≈ 9/13⁻, τ ≈ 17/13⁺ (via Cor. 43; sufficiency only, Heuristic 54 for "natural"), and also the companion estimate just
above 9/13 needed to keep the curve below the new target there.

## B. The critical configuration (MQ-B1)

§1–§2's "the hard case is high additive energy" is withdrawn. Guth–Maynard's critical configuration (L0 §1.5; GM :3204–3219) has
random-level energy, E ≈ |W|⁴/T₁ = |W|^{5/2}, with Prop. 9.1 tight on Farey-concentrated R-values: the obstruction is arithmetic, in the
ratio variable. Below 9/13 the configuration to beat is MVT's, which no known structure attains for τ > 1 (L1 §4). M1 states whose
critical configuration it attacks, and EITHER justifies why high energy is forced there OR gives the structural dichotomy for
random-energy sets (e.g. Farey concentration of R(v)). Meyer-set / approximate-lattice / approximate-group structure is one candidate
tool for the high-energy side of such a dichotomy, not the premise of the round.

## C. Which properties of the frequencies may be used (MQ-B2)

The ℚ-independence of {log p} is withdrawn as the input. LV(σ, τ) is over arbitrary 1-bounded coefficients on all n ∈ [N, 2N]; the
zero-detecting polynomials use all n, where {log n} is highly dependent (structure Guth–Maynard exploit); and at T = N^{O(1)}
ℚ-independence is invisible (Kronecker needs T exponential in the number of frequencies; FROM MEMORY, M1 to source). A candidate uses
only properties of {log n : N < n ≤ 2N} valid for all 1-bounded coefficients, OR states an extra coefficient/support hypothesis
explicitly and scores the reduction from the zero-detecting polynomials to that hypothesis.

## D. The finitary notion and its losses (bb's answer to Q1)

Model and Meyer sets are infinite Delone sets; W ⊂ [0, T] is finite and sparse (|W|/T ≈ N^{1−2σ} → 0). The usable finitary chain is
high energy → Balog–Szemerédi–Gowers → Freiman / approximate-group structure (FROM MEMORY; M1 to read). Its K^{O(1)} losses at
K = N^δ are of the same order as the gain needed (at most N^{1/130} at 39/17's window; N^{small} below 9/13). So **M1 writes, before M2
starts, the quantitative target with explicit exponents** (hypothesis: |W| ≥ N^{3−3σ−η} plus M1's structural condition; conclusion:
the LV bound of §A), and the loss budget it can afford.

## E. M0's role (MQ-B3)

M0 cannot test the theorem: its regime |W| ≥ N^{3−3σ} contains no known example (L1 §4.4), and Montgomery-size extremal sets need not
be Meyer (generic-phase blocks are extremal, low-energy and not Meyer, L1 §4.1). **M0 is calibration only**: do the diffraction /
energy / structure tests distinguish AP-blocks, generic-phase blocks and random sets at the sizes they occur? M0 is removed from the
stop rule.

## F. KT-MQ1 v2 (the test)

A candidate is a claimed bound A(σ) ≤ A*(σ), or a claimed large-value / structure estimate with its claimed consequence for A. It
PASSES KT-MQ1 v2 iff it passes KT-LV1 v2 items 0–7 (lv1/PLAN.md Addendum 1, md5 51dea875, with the user's §B and §C rulings)
AND:

Q1. **The record it beats.** Item 0 reports against BOTH the published record (TTY Table 2 and the programme's half-plane σ > 0.874957,
    per KT-LV1 v2 §A) AND the external 39/17 curve as a target labelled "kernel-checked at ee2a8a32, not refereed" (LV-1 V0,
    REVIEW_V0b d1baeb49). A candidate that USES the external development names every lemma it uses (in particular
    MathCollab.Density.zeta_density_bound, which carries its own extraordinary-claim caveat) and is scored conditional on V0c/V0d.
Q2. **The structure step is load-bearing and non-vacuous.** The structural property (Meyer / approximate-group / Farey-concentration or
    other) is used at a named step, and that step fails for a set without it (an example, certified or COMPUTED).
Q3. **Coefficient hypotheses (§C).** The estimate holds for every Dirichlet polynomial with |b_n| ≤ 1 on N < n ≤ 2N, or states its
    extra hypothesis and scores the reduction; the ζ-specific step remains zero detection (KT-LV1 v2 item 4 and §C).
Q4. **Consistent with the known examples.** Satisfied by every M0 example and by the literature's extremal examples (Montgomery's
    ≫ N^{2−2σ}; Guth–Maynard's blocks and Farey-concentrated configurations) at the windows of §A.

**Calibration.** CORE closure rule (CORE.md :40–44; excerpt md5 b4b316ff; file 263fc7da), read as in KT-LV1 v2 §C (density fakes).

**Stop rule.** The round stops at its gate if M1 shows the needed estimate (§A, quantitative per §D) is false (a counterexample family),
or equivalent to a known open conjecture of at least Montgomery strength, or reduces to a polynomial-Freiman-type statement in ℝ with
losses no better than the needed gain; or if no candidate passes KT-MQ1 v2 on paper.

**Gate 0 question.** Is there a coefficient-agnostic large-value estimate beating MVT just below σ = 9/13 at τ just above 2 − σ
(with the companion estimate above 9/13), proved by a structural dichotomy that covers the critical configuration of the bound it beats (MVT's below 9/13; the
external or Guth–Maynard bound above),
which moves the uniform exponent below 39/17 (or A(σ) somewhere on [1/2, 0.874957]) and passes KT-MQ1 v2? If not: the exact
quantitative statement that would be needed, and what blocks it.

## G. Track changes

M1 first: literature (labelled FROM MEMORY until read: Meyer, Lagarias, Machado, Moody, Bombieri–Taylor; BSG; Freiman–Ruzsa in ℝ;
Green–Ruzsa; Bourgain's large values with energy; Heath-Brown; GM §§9–13) and the quantitative target of §A/§D with its loss budget,
including the random-energy (Farey) side. M0 runs in parallel as calibration only. M2 starts only after M1's target is recorded by bb.
M3 as before.

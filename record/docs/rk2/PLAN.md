# RK-2: the second scale. Conductor families of R_K certificates (round plan, v1.1 DRAFT, 2026-11-06; §0/§4 after bb REVIEW_RK2_KT aca381b7 Q1, K-1..K-3; v1 kept as PLAN_v1_ca9eb861.md)

The lead's plan, on the user's word ("Lets plan an RK-2 track that pursues 'What RK-1 has that ζ doesn't: a second scale' …
items 1–4 in ranked order"). The kill test KT-RK2 (§4) is IN FORCE: bb FIT after edits (REVIEW_RK2_KT aca381b7), approved by the user 2026-11-06 (bb's
delta check of v1.1 pending). By the user's priority (2026-11-06), RK-2 comes before the #19 rerun and the Weil island; A0 runs
now, while B and C wait for RK-1's report. conjecture1_proved = False.
Nothing here is progress on RH.

## 0. Why this round, and its honest limit

- **The obstruction it targets.** CORE "Two scales" (:64): Conrey–Iwaniec, the one literature route from near-coincidences of
  zeros to excluding an off-line zero, needs a second conductor, and ζ alone has one scale. RK-1 certifies Weil's form R_K for
  imaginary quadratic K, a family indexed by a second scale, the conductor |D|.
- **The structural hint.** The RK-1 margins grow fast with |D| (L = 1.0: ℚ(√−3) about 9e−8, ℚ(i) about 5e−6, ℚ(√−5) 6.7e−2,
  ℚ(√−23) 0.26; rk1/MEMO.md :405). The conductor term log|D| in the archimedean density adds positive mass that grows with D.
- **The sharp question (lead's reading; HEURISTIC until A0 proves it).** Two window laws compete, and both look like
  log log|D| to leading order:
  - L_cert(D): the largest window on which R_K ≥ 0 can be certified uniformly in D. A trivial bound (|Λ_K| ≤ 2Λ against
    log|D|) suggests e^L ≲ c·log|D|.
  - L_det(D, η): the smallest window on which an off-line real zero β = ½ + η of L(s, χ_D) must make R_K indefinite. This is
    the K-analogue of W1C Theorem A (dq1/W1/W1C_memo.md :10, c810a8ca; bb REVIEW_W1C aee8db6e), verbatim "ηL ≥ max{ 2, ½ log(4.69·log(γ₀/2π) + 33) }"
    (bb REVIEW_W1C's outward-rounded fix: 4.7 and 33.1), with the height γ₀ replaced by the conductor. It must be RE-DERIVED: W1C needs γ₀ ≥ 14, and a Siegel zero sits at
    height 0.
  - If L_cert(D) ≥ L_det(D, η) for some range of η and D, window positivity would exclude real zeros there: a two-scale exclusion.
    If L_det − L_cert stays positive, the gap is a quantified obstruction, a theorem-grade record entry.
  - bb's refinement (HEURISTIC, REVIEW_RK2_KT Q1), window convention L = half-support of g: L_cert ≈ log log|D| − log 5 (the
    conductor against pole + primes ≈ 5e^L), and L_det ≈ (1/2η) log log|D| (W1C-type). The coefficients 1 and 1/(2η) meet only
    as β → 1. For β ≤ 1 − δ₀ the gap grows, and early stop (b) should be cheap. Only the Siegel regime is an O(1) constants race
    (crude gap about log 2.5). An overlap there would be an effective exceptional-zero exclusion, so it is presumptively an error
    until bb has checked it.
- **The honest limit.** This bears on Siegel zeros, part of GRH for L(s, χ_D), more directly than on ζ. Any uniform-in-D gain
  beyond the trivial bound needs cancellation in Σ χ_D(p) log p/√p, and that cancellation is itself governed by the zeros in
  question. Circularity is the expected failure mode, and KT-RK2 item 3 tests for it.

## 1. Tracks (Fable agents; at most 3 concurrent; each reports once; RULES as orth2/RULES.md, adapted)

- **A (item 1, FULL track, priority): the conductor family.**
  - **A0 (theory first).**
    - (a) PROVE a D-uniform certification law L_cert(D): the trivial bound, explicit constants, Arb-checked.
    - (b) RE-DERIVE the detection law L_det(D, η) for a real zero of L(s, χ_D), the K/height-0 analogue of W1C Theorem A,
      with explicit constants and the far-field clause (A′) for the other zeros, whose density is about log|D|/2π.
    - (c) Compare L_det and L_cert in the leading log log|D| term and in the constants.
  - **A1 (numerics, Arb).** Certify c_K(L) at fixed windows across a family of fundamental discriminants. Use the 9 class-number-1
    fields, the fields of h ≤ 3 up to |D| ≤ 10⁴, and a log-spaced sample up to |D| ≈ 10⁸ under a cost rule, reusing RK-1's
    rk_fz pipeline with ONE joint Schur bound on P^K. Fit c_K(L) against (log|D|, L), and certify L_cert(D) per field, as the
    largest certified window, against A0's law.
  - **A2 (the decisive comparison), pre-registered in two parts, with the window convention stated.** A2a: the log log|D|
    coefficients of L_cert and L_det as functions of η. A2b: the O(1) constants in the Siegel regime (η → ½). Does
    L_cert(D) ≥ L_det(D, η) hold anywhere? If it does, the result is a candidate: STOP
    and go to the user first, before any claim.
- **B (item 2): the minimal-pair instrument.**
  - Package (ζ_{ℚ(√−5)}, EP5) as a standard calibration pair: the same Γ, conductor, pole, λ and A, differing only in the prime
    side; one RH-true, one RH-false. Add more pairs where an Epstein zeta of a single form class has a certified off-line zero (h ≥ 2
    fields; next1104/cal).
  - Deliverables:
    - a script that runs any candidate mechanism on all pairs and reports, per pair, PASS / FAIL and the step;
    - a proposed closure-rule clause (vi), "fails the minimal pair at the prime side", for the user's word.
- **C (item 3): the kernel-checked package.** Finish RK-1's Telperion/Lean phase across all four fields and every certified window.
  - The Gram block is KERNEL (interval_gram_inertia / psd_form).
  - The scalar margins use enclosure emitters, or are named hypotheses where no emitter shape exists.
  - The planted-digit and forged must-reject controls run per field.
  - Trust classes are labelled per step.
  - Output: a release candidate (publication is the user's word).
  - Disk: local free is about 47 GB against a 40 GB floor, so every Lean build is estimated first and done in an APFS clone that is
    deleted afterwards.
- **D (item 4): breadth. DEFERRED until A reports, per the user's ranking.**
  - Scope: real quadratic fields (Γ_ℝ², regulator; the indefinite-form counterfeits) and CM / cubic fields.
  - Starts only after A's law tells us what to measure.

## 2. Order and dependencies

1. **Gate on RK-1.** RK-1 reports, and bb reviews it.
2. **KT-RK2 and launch.** KT-RK2 goes to bb and then the user. A0 and B start together, and C continues RK-1's Lean phase.
3. **A1 after A0.** A1 starts once A0's laws are written; its windows come from them.
4. **Then A2, then the gate.** A2 runs, then the gate. D starts only on the user's word, after A.

## 3. Common requirements

These apply to every track:
- **PREREG.md**, with its md5 sent to the lead BEFORE the first deciding run. The test must be failable by success, and the
  PREREG names a failing control (KT-ORTH2 items 6′/6″).
- **Labels:** PROVED / CITED-READ / CERTIFIED / COMPUTED.
- **One joint Schur bound on P^K.** R_K = R_ζ + R_χ is an exact identity and may be stated, but certification never goes through
  the two pieces separately.
- **Soundness controls through the margin:** EP5 is never certified above L* = 1.493945, and DH is refused.

## 4. Kill test KT-RK2 (IN FORCE)

A result counts as a TWO-SCALE EXCLUSION only if it meets items 0–7:

- **0. Statement exact.** The family; the windows L(D); the excluded region for real zeros of L(s, χ_D) (η-range, D-range).
- **1. Labels.** Every step is PROVED, CITED-READ or CERTIFIED.
- **2. Uniformity.** The D-uniform law L_cert(D) is a THEOREM for every D in the stated range, not an extrapolation from certified
  instances. Certified instances are calibration.
- **3. No circularity (KT1/KT39), operational (bb K-1).**
  - (3a) No sub-trivial input on χ-twisted prime sums at polylogarithmic lengths, unless it is an unconditional theorem with its
    source named (Burgess needs lengths |D|^{1/4+ε}, far beyond log|D|).
  - (3b) CRT: every pattern of χ_D on primes p ≲ log|D| is realised by some D, the Siegel pattern included. So a law used for
    the comparison must hold for every such pattern.
  - (3c) |Λ_K| ≤ 2Λ is named as the Euler-product step.
  - Each input states its source and is checked not to be equivalent to the conclusion.
- **4. Detection is proved (bb K-3).** L_det(D, η) is a theorem at height 0 with explicit constants. W1C Theorem A is
  (Iso)-conditional, and A′ assumes the displacement and separation of the other zeros (W1C-B1 still open). So EITHER the
  far-field term (the other zeros, density about log|D|) is PROVED at height 0 from a cited or proved zero-count, OR the condition
  is written into item 0 and any exclusion is scored CONDITIONAL. W1C is quoted verbatim (4.69, 33).
- **5. Calibration.**
  - CORE closure rule (i)–(v).
  - The minimal pair (track B): EP5 fails at the prime side, and ζ_{ℚ(√−5)} passes.
  - A planted-zero counterfeit (bb K-2): F_t = (1 − t)ζ_{Q₁} + t·ζ_{Q₂}, Epstein zetas of two forms of the same D (the same FE,
    pole and Γ), with a real zero planted by the affine choice of t, Arb-certified; or x² + ky² (Bateman–Grosswald, FROM MEMORY
    until read). Detection must fire on it, and certification must refuse it at the Euler-product input.
  - Beurling/BDR systems.
- **6. Known limits.** Consistent with:
  - the Deuring–Heilbronn direction (CORE :63);
  - Siegel's ineffectivity (an effective result must say why it escapes it);
  - Conrey–Iwaniec's bounded-quality exception (CORE :30–32).
- **7. Governance.** bb checks it independently, and nothing leaves the team without the user's word.

Gate default: NO.

**Other outcomes:**
- A QUANTIFIED GAP (L_det − L_cert ≥ c > 0, proved) is recorded as a theorem-grade obstruction, a CORE "Two scales" sentence for
  the user's word.
- Tracks B and C are infrastructure and calibration. Their outputs are scored as such, never as exclusion.

Early stops:
- (a) A proves that the trivial law is the best possible without χ-prime cancellation, and that every such cancellation input is
  circular. Track A then closes with that theorem.
- (b) A shows L_det > L_cert for all D in a stated range. That class closes with the gap as its result.

## 5. Resources

- **Agents:** Fable (the user's choice), at most 3 concurrent.
- **Numerics:**
  - Arb with at most 4 workers per track.
  - Budget: about 12 CPU-h for A1 and 4 CPU-h for C.
  - Beyond that, report the cost; do not run.
- **Disk:** floor 40 GB (local free is about 47 GB now). No Lean outside C.
- **Stop rule:** at a NO close, the lead reports and proposes the record entries. It does not start a new round automatically.

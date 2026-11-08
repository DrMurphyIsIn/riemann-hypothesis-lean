# RK-3: height as the second scale for ζ (round plan, v1.1 DRAFT, 2026-11-06; after bb REVIEW_RK3_PLAN_SYN a3a419fb P-1..P-3; v1 kept as PLAN_v1_550c0047.md)

The lead's plan, on the user's word ("Make it so", 2026-11-06), following the user's decision to hold RK-2 open and pursue an RK-3
extension. It is built around combination 1 of the lead's synthesis (rk3/SYNTHESIS_RK.md), with 2 and 4 as partners and 3 as the
positive control.

The kill test KT-RK3 (§4) is IN FORCE: bb PASS (REVIEW_RK3_PLAN_SYN a3a419fb → e4d41093), approved by the user 2026-11-06. conjecture1_proved = False. Nothing here is progress on RH.

## 0. Why, and the honest expectation

**What RK-2 established.** CORE's "Two scales" face is now quantified. For the imaginary quadratic family:
- window positivity of R_K grows with the conductor (Theorem C);
- no class-uniform law passes a ceiling (Theorem O);
- passing the ceiling needs a least-split-prime bound of size (log|D|)² (Corollary O′, Ankeny scale).

The extra positivity lives in the χ_D part. So RK-2 bears on Siegel zeros, not on ζ.

**Structural correction (bb P-1).** V_L is closed under modulation (g ↦ g·e^{iTx} maps V_L onto V_L), so "R ≥ 0 on V_L at height
T" is the same statement for every T; that is why Y1's margins do not grow with T. A second scale exists only on a frequency-localised
class that is not modulation-invariant: U_{L,K}(T) = {φ·e^{iTx} : supp φ ⊂ [−L, L], φ̂ concentrated in |t| ≲ K}. W_T is defined on
U_{L,K}(T), including the tail cost of the localisation. Certification and detection both live on that same class.

**The RK-3 idea.** Give ζ its own second scale: the height T, on U_{L,K}(T). Near height T, ζ's archimedean density behaves like log(T/2π), its
analytic conductor, and plays the role log|D| played. The phases p^{iT} play the role of the character. The RK-2 machinery then
transplants:
- a T-uniform certification law L_cert(T) for height-localised windows;
- a ceiling L_ceil(T) from realisable phase patterns;
- detection of an off-line zero at height T by W1C Theorem A (dq1/W1/W1C_memo.md :10; valid constants 4.7 / 33.1 per bb
  REVIEW_W1C), which is already stated at height γ₀ ≥ 14.

**Synergies.**
- (Reach) (CORE :101–103): any off-line zero lies above 3·10¹², exactly where the log T advantage is largest.
- At polylog lengths, how OFTEN bad phase patterns occur is bounded by Montgomery–Vaughan-type mean values and high moments of short
  Dirichlet polynomials (bb P-2). Guth–Maynard (lv1/PLAN.md :13) is for lengths T^{Θ(1)} and is kept for comparison only.

**The decisive question (HEURISTIC, to be settled by H0).**
- For χ_D, the CRT realises every pattern on primes p ≲ log|D|. The ceiling needs patterns on p ≲ (log|D|)², and only the class's
  counterfeits supply those.
- For ζ at height T, Kronecker / Dirichlet realises phase alignments on primes up to about log T (the Ω-results of
  Littlewood / Montgomery / Soundararajan resonance).
- Is the analogue of the least-split-prime condition for ζ, "at every T, the phases p^{iT} on p ≤ (log T)² are never all badly
  aligned", RH-strength? It is plausibly a Littlewood-type bound on ζ near the 1-line, which is known under RH.

**Expected outcome (registered as a failable prediction, bb P-3).** By RK-2's pattern, an O(1) gap between certification and
detection on U_{L,K}(T) persists even as η → ½. That would give a proved cap below the classical region's reach in this method. "It
reproduces the classical region" is NOT assumed. The track registers its own prediction and the falsifier.

**Upside.** Any regime in which the constants favour certification is a zero-free or density improvement. The presumptive-error rule
applies, and bb checks it before any claim.

## 1. Tracks (Fable; at most 3 concurrent including RK-2 C; each reports once; RULES as rk2/RULES.md, adapted)

- **H (FULL track, priority): height as the second scale.**
  - **H0 (theory).**
    - (a) Define the height-localised Weil form W_T on U_{L,K}(T) (bb P-1; NOT on V_L, which is modulation-invariant), with the
      tail cost of the frequency localisation. Prove a
      T-uniform, phase-pattern-uniform certification law L_cert(T), with explicit constants and an Arb check.
    - (b) Define the phase-pattern class (|p^{iT}| = 1, every pattern allowed). Prove its ceiling L_ceil(T), as RK-2's Theorem O did.
    - (c) Settle REALISABILITY with quantitative Kronecker / Dirichlet, cited at source: up to which prime bound y(T) is every bad
      pattern realised at some height ≤ T, or near T? Compare with the y the ceiling needs.
    - (d) Run the race against W1C Theorem A at height T: the leading log log T coefficients against η, and the O(1) constants.
    - (e) The "almost all T" version: use CITED-READ Montgomery–Vaughan-type mean values and high moments of short Dirichlet
      polynomials (bb P-2) to bound the measure of T where a bad pattern occurs. State the resulting zero-density-type conclusion, and compare it with the known zero-density
      results (Ingham, Huxley, Guth–Maynard).
  - **H1 (numerics, Arb, after H0).** Certify W_T at a ladder of heights. Calibrate on Davenport–Heilbronn's certified off-line zeros
    at known heights (1,268 Arb-certified pairs to T = 20000: external/berzai_dh/certs/arb_all_above2000.jsonl and the WALL-7
    finds). A detector at height T must fire on DH's zero there, and certification must refuse DH there through its margin.
- **S (partner): settle RK-2's O(1) race.**
  - (a) A comparison theorem: if the prime comb is pointwise smaller and the Schur kernel is non-negative, the form is larger. This
    would make the all-split pattern exactly extremal. A1 is a check only: A1's windows measure pipeline reach and its margins
    reverse between L = 1 and L = 2 (bb S-1).
  - (b) A sharp detector in place of RK-2's sufficient Theorem D.
  - (c) The decision: does a sharp detector meet the class ceiling? Its output is a definitive barrier theorem, or a candidate
    (presumptive error; STOP).
- **DH (partner, ONE memo): a Deuring–Heilbronn dichotomy with RK-2.** What does the Siegel-zero dichotomy (repulsion, plus
  Landau–Page uniqueness) buy for RK-2's certificates and for Theorem D′'s far-field hypothesis? Registered expectation:
  Landau–Page strength (effective except for one field per range). A gain beyond that is a candidate.
- **F (positive control, ONE memo; starts after H0): the function-field analogue.**
  - Certify RK-type windows for a function-field zeta, where Weil's RH supplies the short-sum control, and name the exact geometric
    input that does the work.
  - Calibration only, not a breach.
  - Lean is optional, later, via the Weil island (deferred by the user's priority).

## 2. Order

1. H0 and S start now, theory first.
2. DH starts when a slot frees.
3. H1 starts after H0's laws exist.
4. F starts after H0.
5. Then the gate.

## 3. Common requirements

Common requirements are as in rk2/PLAN.md §3:
- **PREREG first.** The PREREG md5 goes to the lead BEFORE the first deciding run, the test is failable by success, and a failing
  control is named.
- **Labels.** Every claim carries a label, and numerics are Arb.
- **The ζ-side soundness control.** Certification must never pass DH on a window at a height where DH has a certified off-line zero
  within reach. Detection must fire there.

## 4. Kill test KT-RK3 (IN FORCE)

A result counts as a HEIGHT-SCALE EXCLUSION (a zero-free or zero-density improvement for ζ) only if it meets items 0–7:

- **0. Statement exact.** The heights, the windows L(T), and the excluded region (η-range, T-range, or a measure of T for the density
  form).
- **1. Labels.** Every step is PROVED, CITED-READ or CERTIFIED.
- **2. Uniformity.** L_cert(T) is a THEOREM for every T in the stated range, or for a stated set of T of proved measure. Certified
  instances are calibration.
- **3. No circularity (KT1/KT39).**
  - (3a) No input on Σ_{p≤y} p^{−1/2−iT}-type sums at polylog lengths unless it is an unconditional named theorem. Each such input is
    checked not to be equivalent to the conclusion, nor to RH-strength bounds (e.g. Littlewood's conditional bounds).
  - (3b) Realisability (Kronecker/Dirichlet) is proved or CITED-READ, with explicit quantitative constants.
  - (3c) The Euler-product input is named.
- **4. Detection is proved.**
  - W1C Theorem A at height T, with the valid constants 4.7 / 33.1, and its (Iso) / far-field condition EITHER proved via a CITED-READ
    explicit zero-density theorem OR written into item 0, with the result scored CONDITIONAL.
- **5. Calibration.**
  - CORE closure rule (i)–(v).
  - DH's certified off-line zeros at their heights (detection fires; certification refuses through the margin AND at the
    Euler-product input, bb P-3).
  - EP5.
  - Beurling/BDR.
  - The proposed minimal-pair clause (vi), where it applies (rk2/B/MEMO.md fad25f25 §6; not yet in CORE).
- **6. Known limits.**
  - Consistency with the classical zero-free region and with Vinogradov–Korobov: any claim beyond VK is a PRESUMPTIVE ERROR until bb
    has checked it.
  - Consistency with the Ω-results (Littlewood large values; resonance).
  - Consistency with AH and (Phase).
  - A density-form claim is compared with Ingham, Huxley and Guth–Maynard.
- **7. Governance.** bb checks everything independently; nothing leaves the team without the user's word.

Gate default: NO.

**Early stops:**
- (a) A proved barrier: the height-localised window method is capped at the classical region, or at a stated known density.
  Recorded as a theorem.
- (b) KT1: the certification law needs a fitted, per-T parameter.

## 5. Resources

- **Agents:** Fable, at most 3 concurrent including RK-2 C.
- **Numerics:** Arb with at most 4 workers per track. About 12 CPU-h for H1 and 2 CPU-h for each one-memo track. Above that, report
  the cost; do not run.
- **Disk:** the floor is 40 GB. About 46 GB is free now. No Lean in RK-3 except F's optional later step.
- **Stop rule:** at a NO close, the lead reports. No automatic next round.

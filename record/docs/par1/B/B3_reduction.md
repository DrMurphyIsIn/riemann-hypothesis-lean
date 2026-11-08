# PAR-1 track B3 (lead, 2026-10-20; rev 3): the 39/17 bottleneck is a large-values problem for powers of ζ's own partial sums

conjecture1_proved = False. AI work. bb's REVIEW_B3 (fc9fd7d6): the mathematics is RIGHT; PASS after E1–E4 and N1, applied in this
rev 2 (pre-edit copy B3_reduction_pre_rev2_3b24673c.md). Nothing here is progress on RH. KT-PAR1 v3 IN FORCE with Clarifications 1 and
1a (PLAN 98048aba). This is the lead's B3 draft, written before the subagent reset. Labels: CITED-READ (TTY = arXiv:2501.16779,
lv1/L0/papers/2501.16779.txt, line numbers), PROVED (short derivations here, from the cited statements), RECORDED (M1 target), PROPOSED.

## 1. The reduction

Notation is TTY's (Definition 27):
- LV(σ, τ) is the large-values exponent for 1-bounded Dirichlet polynomials of length N with T = N^τ.
- LV_ζ(σ, τ) is the same for ζ's own partial sums Σ_{n∼N} n^{−it}, t ∈ [T, 2T] (no translation freedom; TTY :868–877).
- A(σ) is the zero-density exponent.

**Step 1 (CITED-READ). TTY Lemma 39 (:1273–1275):** A(σ)(1 − σ) ≤ max(sup_{τ≥2} LV_ζ(σ, τ)/τ, limsup_{τ→∞} LV(σ, τ)/τ). The
first term comes from TTY's Type I zeros, where a long smooth ζ-piece is large (:1314–1398). The second comes from Type II zeros,
after the mollifier (:1402–1431).

**Step 2 (CITED-READ: TTY's proof of Theorem 46, :1563–1571, does exactly this). The second term is at most 2 − 2σ, i.e.
density-hypothesis strength.**
- The mean value theorem (TTY Theorem 31, :924–926) gives LV(σ, 1) ≤ max(2 − 2σ, 1 + 1 − 2σ) = 2 − 2σ.
- Raising to a power (Lemma 33, :1029–1031) gives LV(σ, k) ≤ k·LV(σ, 1) ≤ k(2 − 2σ).
- Huxley subdivision (Lemma 28, :868–869) gives, for k ≤ τ ≤ k + 1, LV(σ, τ) ≤ k(2 − 2σ) + 1.
- So LV(σ, τ)/τ ≤ (2 − 2σ) + 1/τ, and the limsup is at most 2 − 2σ.

**Consequence (from Steps 1–2):** A(σ)(1 − σ) ≤ max(sup_{τ≥2} LV_ζ(σ, τ)/τ, 2 − 2σ). Wherever the zero-density exponent exceeds 2,
as at σ = 9/13 where it is 39/17, **an improvement in LV_ζ (large values of ζ's own partial sums Σ_{n∼N} n^{−it}, N ≤ √T) is
SUFFICIENT for an improvement** (E1). It is not shown to be necessary. TTY's Lemma 40 (MT24; :1434–1460) gives a partial converse
with a loss: LV_ζ(σ, τ)/τ ≤ max(1/2, sup_{σ′≥σ} A(σ′)(1 − σ′) + (σ′ − σ)/2). So the two problems are tied, both in ζ's data.
The scope is TTY's route; GM's original route (mollified D_N at MP-Type I zeros), Huxley's and Bourgain's are other sufficient routes,
and TTY recover GM through LV_ζ ≤ LV. The Type II zeros, which are where the Möbius mollifier, the γ-weights and any possible
Type II sum live, sit at density-hypothesis strength by the mean value theorem alone. They are not the bottleneck.

**Step 3 (PROVED, from the proof of TTY Corollary 41, :1474–1509).** The published bounds near 9/13 control LV_ζ at τ ≥ 2 by
LV_ζ ≤ LV and raising to powers (Lemma 33). That transfers the needed estimate to LV on [τ₀, 2τ₀] (Cor. 41), or to the window
(2τ₀/3, τ₀] of Cor. 43 (M1 :49–80), applied to **k-th powers of ζ partial sums and their dyadic pieces** (Lemma 33's proof,
:1032–1042: the k-th power has convolution coefficients). So the estimate needed in M1's window is an LV bound for the class
{dyadic pieces of Z_N^k, Z_N = Σ_{n∼N} n^{−s}}. It is not needed for arbitrary 1-bounded polynomials, and not for Möbius or
sieve-weighted ones.

## 2. What this says about the phase face (PROPOSED, for bb, then the gate and the user)

- **What is new here, and what is not (E2).** The reduction is folklore in substance: Lemma 39 ("well known", Iwaniec–Kowalski
  Ch. 10), the Theorem 46 argument, Lemma 40 / MT24, and Lindelöf ⇒ density hypothesis (Ingham; Halász–Turán). This draft's
  contribution is the parity reading: MQ-1's open "D-dependent" case is ζ's own large values, which carry no prime data and are
  parity-blind under Clarification 1.
- **The bottleneck carries no prime data.** The class {pieces of Z_N^k} has coefficients that are restricted divisor functions built
  from ζ's coefficients (all 1). The sufficient condition for beating 39/17 is a statement purely about ζ's partial sums, with no
  parity-breaking prime input (Type II cancellation of μ, lower bounds on primes) in it (PROVED). Whether prime inputs could still help
  PROVE such an LV_ζ bound is open (E4, PROPOSED): Lemma 40 runs that way, through zero-density proved on other routes.
- **It is a Lindelöf-type problem.** Under Lindelöf, LV_ζ = −∞ for σ > 1/2 (TTY Lemma 34(i), quoted at baseline :81), and the density
  hypothesis follows (TTY Thm 46). The needed estimate is a power saving over the mean value theorem for large values of powers of
  ζ's partial sums at σ ≈ 9/13 and τ ≈ 17/13 (M1 :61–80). That is a question about ζ's exponential sums and moments, the territory of
  exponent pairs, moments and decoupling, not of the parity barrier.
- **Fit with the record.** MQ-1 showed that every coefficient-agnostic route stays at or above the mean value theorem (CORE's Phase
  line; M2 :229) and left the "D-dependent" case open. This reduction says which D: powers of ζ's partial sums. MQ-1 M2's one
  D-dependent attempt (3.7, circular) used a matrix-structure property, not the ζ-power structure.
- **Proposed face verdict (E3: verdict kept apart from finding).**
  - **Formal verdict: UNDECIDED under §3.** Branch 1 needs a passing argument, and none exists. Branch 2's persistence cannot be
    demonstrated for an open problem. SUPPORTED does not apply: a twin "reproduces" the obstruction only trivially, since it shares ζ.
  - **Finding: NOT parity-shaped.** The bottleneck on TTY's route is ζ's own large values, a Lindelöf-type problem.
  - A KT clarification scoring this as REFUTED would change branch 1's "demonstrably passes". bb advises against it, and the lead
    agrees; it is not proposed.

## 3. Consequence for PAR-1's hypothesis (PROPOSED)

| face | proposed verdict | label |
|---|---|---|
| precision | NOT parity at window scale | track A, bb SUPPORTED |
| phase | UNDECIDED under §3; finding: NOT parity-shaped (bottleneck on TTY's route = LV for powers of ζ's partial sums, Lindelöf-type) | this draft, bb PASS |
| sign source | UNDECIDED, leaning NOT parity (Frobenius route absent over ℤ; other parity-breakers exist) | track C, bb PASS |
| direction (W) | UNDECIDED (blocked by AH, CORE :50–52) | — |

SYN-1's "one wall = parity" hypothesis is then REFUTED on one face (precision, window scale, A1's citations owed), not
parity-shaped on a second (phase, formally UNDECIDED), and UNDECIDED on two (E3). The two faces with findings
(precision, phase) both point instead at **ζ's own analytic data: the precision of its prime coefficients at window scale, and its
partial sums' large values at density scale.** That is a candidate for a new labelled hypothesis, not a result.

## 4. Owed before the gate

- Done: bb checked Steps 2 and 3 (REVIEW_B3 (a)–(b)). Within TTY's framework no other class reaches the bottleneck: Corollary 41's
  proof applies the window bound to arbitrary polynomials only for the limsup term, which is at most 2 − 2σ.
- Whether LV-1's external 39/17 claim (the V0 artefact, unrefereed; lv1 gate0 :4–5) changes the bottleneck class: its new input is coefficient-agnostic (lv1 gate
  :35–41), so it should not.
- The B2 question (TTY's database, structured inputs) is now narrower: which LV_ζ inputs exist at σ ≈ 9/13 beyond LV_ζ ≤ LV?

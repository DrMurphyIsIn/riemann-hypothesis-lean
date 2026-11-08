# PAR-1 gate 0: which faces of the one wall are the parity problem? (lead, [session id], 2026-10-20) — DRAFT rev 6 (HELD OPEN by the user, 2026-10-20; rev 6 adds the Siegel addendum to the sign row, 2026-10-21)

conjecture1_proved = False. All the work is AI work. Reviews are AI reviews by bb (the Riemann Auditor), NOT operator read-backs.
Rev 2 follows bb's REVIEW_B3 (fc9fd7d6): B3's mathematics is RIGHT and rev 2 of it (4bb76d14) applies E1–E4 and N1. bb also passed
B1d rev 3 (REVIEW_B1d b382a288). Pre-edit copies: gates/out/gate0_pre_rev2_473758a7.md, gates/out/gate0_pre_rev3_940c743b.md. Rev 3 applies bb's REVIEW_GATE0
(3b1626df) G1–G3 and notes N1–N4; bb found rev 2 ACCURATE. Nothing here proves or disproves RH. Negative findings go to the user first; nothing leaves the team without
the user's word.

## Verdict (proposed)

**NO candidate (no mechanism passes KT-PAR1).** The round's hypothesis, "the four faces of SYN-1's one wall are Selberg's parity
problem", is **not supported**. Counting SYN-1's four faces:
- REFUTED on one: precision, at window scale. This is citation-free via the A2 witness; A1 strengthens it, with citations owed for
  A1 only. The prime-sum form of the direction face is REFUTED with it.
- Not parity-shaped on a second: phase, formally UNDECIDED.
- UNDECIDED on two: sign source (leaning not) and direction (W).

## Kill test of record

KT-PAR1 v3 = PLAN.md §3, in force since the user's approval on 2026-10-20, with Clarification 1 (ζ's moments and exponent pairs are
parity-blind premises) and Clarification 1a (the Type I structure of ζ's coefficients, μ ⋆ 1 = δ and the M·Z factorization, likewise).
PLAN.md md5 at drafting: 98048abae354af116d3c640af26bb23d; current 9fabf7ae (wording only; quotes re-verified by bb). Note: the user approved a wording fix to PLAN :76 ("Lewko's (R)"
to "the (R) of LV-1's external 39/17 claim (the V0 artefact)"); applied as a dated note, PLAN now 9fabf7ae. bb's records: REVIEW_PLAN_PAR1 (v1, with Erratum 1), REVIEW_PLAN_PAR1_v2
(172e0a6e), REVIEW_PLAN_PAR1_v3 with Addenda 1–3 (9731b7f0).

**Stop rule (PLAN §3, verbatim):**

> **Stop rule.** The round stops at its gate when A's note, B's map and structured question (or its falsifier), and C's at-source table
> are done, or earlier at a claimed candidate, which goes to the user first.

**Clause that fired:** the first.
- A's note: A/note.md rev 4 f55b1060, with rs_source.md a6a750ba; bb PASS (REVIEW_A 578a22d2).
- B's map: B1a 74312ac8, B1b 8552c99b, B1c d0922424; bb PASS (REVIEW_B1a 73367269, REVIEW_B1b c7e70741, REVIEW_B1c 3f60d21c). Also B1d a837a0e9 (the twin); bb PASS (REVIEW_B1d b382a288), not CERTIFIED (D2).
- B's structured question: B3_reduction.md rev 3 d01250b3 (version of record); bb PASS (REVIEW_B3 625bf89a, with Addenda 1–2).
- C's at-source table: C/memo.md 6e167acf; bb PASS (REVIEW_C a68f3421).
- No candidate was claimed.

## Closure rule (CORE.md :38–44, verbatim; file 9b58f3f3)

> A mechanism "passes the calibration set" iff (i) run on each zoo fake it FAILS at exactly the axiom that fake breaks, with the
> failing step named (DH, EP5/EPQ2: no Euler product; TW: FE + continuation; G: single pole + Ramanujan; N8/ζ_A: real weights;
> BDR-deletion, PT2: no FE / support), and (ii) run on the quadratic ζ_K it is consistent with the verified zeros (Platt 2016;
> Watkins 2004; Lu–Zaman–Zhao 2026). An empty calibration set is never "passed". A gate's verdict is NO unless a kill test is
> passed by a mechanism that also passes the calibration set.

PAR-1 proposes no mechanism, so the gate's verdict is NO by this rule. The face verdicts below are the round's output.

## Face criteria (PLAN §3, verbatim)

> **Face verdicts (PB4).** For each face F with a recorded, anchored obstruction:
> - **SUPPORTED** iff the obstruction is shown to use only 𝒮_θ-premises (at θ = 1/2) AND a certified twin on the list reproduces it at
>   the same step.
> - **REFUTED** iff an argument with only 𝒮_θ-premises demonstrably passes F's obstruction, or the obstruction persists for an input that
>   breaks parity (a Type II input, explicit lower bounds on the comb's mass on primes, or exact Λ data). Identifying F's obstruction with another recorded wall is
>   not by itself a refutation (that wall might be parity-shaped); it counts only through the second branch.
> - **UNDECIDED** otherwise. An EH-only verdict is reported separately and labelled conditional. An UNDECIDED face does not hold the
>   gate (N5).

## Gate 0 questions (PLAN §3, verbatim) and answers

> (a) Is the window-scale parity ceiling anything beyond WW-1's precision bound?

**No.** At window scale (L < 0.5493, one coefficient), the obstruction persists for parity-breaking inputs:
- CERTIFIED failures in the class {c ≥ Λ pointwise} at L = 0.46;
- CERTIFIED failures in the class {c ≥ 0.997Λ} at L = 1/2, where ζ is PROVED positive (KWin2).

bb re-certified all nine witnesses independently (REVIEW_A 578a22d2). Owed for the A1 witness only: Rosser–Schoenfeld 1962 at the
primary source (read secondary, PASS) and Montgomery–Vaughan at source.

> (b) Where does the chain behind 39/17 use coefficient structure, and what structured large-values input would move it?

(39/17 is LV-1's external claim: "kernel-checked, not refereed" (lv1 gate0 :8–11). Its new input is coefficient-agnostic (:35–41),
and LV-1 §D applies.)

**Map (bb PASS):**
- Arithmetic structure enters only through ζ's large values (LV_ζ, i.e. moments and exponent pairs) and the Möbius mollifier.
- Maynard–Pratt's Type II zero count uses only the Hughes–Young twisted fourth moment, with an arbitrary twist (B1c).
- No step is a Type II sum.
- Under Clarifications 1 and 1a, the chain read uses only parity-blind premises.

**Structured question (B3 rev 2, bb PASS):**
- By TTY Lemma 39 and the argument of TTY's Theorem 46 (limsup LV/τ ≤ 2 − 2σ), wherever A(σ) > 2 an improvement in LV_ζ is
  SUFFICIENT for an improvement on TTY's route. It is not shown necessary; Lemma 40 (MT24) gives a partial converse with a loss.
- In TTY's transfer step the needed estimate concerns only dyadic pieces of powers of ζ's partial sums.
- The reduction is folklore in substance. The new content is the parity reading.
- **A sufficient input to move 39/17 is a large-values estimate, beating the mean value theorem at (9/13, 17/13), for powers of ζ's
  own partial sums.** That is a Lindelöf-type statement with no prime data (PROVED). Whether prime inputs could help prove it is open
  (PROPOSED).

**Exact binding point (B2_frontier.md rev 2 731a4a4d; bb PASS, REVIEW_B2 d66bc6e4, computation verified independently).** On TTY's
list of inputs, sup_{τ≥2} LV_ζ(9/13, τ)/τ = 12/17 (Ingham) is attained only at τ = 34/13. There the square route (the fourth moment)
and the cube route (the sixth-moment mean value theorem) tie. Either of two hypotheses, on one-sided τ-neighbourhoods and a
σ-neighbourhood, would beat 39/17:
- **H2:** a power saving over MVT for squares of ζ's partial sums at (9/13, 17/13);
- **H3:** a power saving in ∫|Z_N|⁶ at N ≈ T^{13/34}, true under Lindelöf. It is impossible for general polynomials, so it is
  intrinsically ζ-structural.

Both involve ζ's partial sums only.

> (c) Does the function-field parity-breaker need q → ∞, or only geometry at fixed q?

**Fixed q** (Sawin–Shusterman, CITED-READ). It needs characteristic p and q ≫ p, and k-point Chowla holds only for k < √q/(pe). That is
base-field structure, not a second scale; v1's falsifier C fired. The common input is Pellet's formula: µ is the sign of Frobenius on
the roots. bb PASS.

> (d) Face by face, under the criteria above: SUPPORTED, REFUTED or UNDECIDED.

| face | verdict | basis |
|---|---|---|
| **Precision** | **REFUTED** (branch 2), at window scale | track A: the obstruction persists with 0.3 % lower bounds on primes (A2, c ≥ 0.997Λ, CERTIFIED at L = 1/2, citation-free under the finite reading), and with complete pointwise lower bounds (A1, c ≥ Λ, at L = 0.46; citations owed for A1 only); says nothing about asymptotic parity |
| **Direction**, prime-sum lower bound (O1), window scale | **REFUTED** (branch 2) | track A, A2 witness (c ≥ 0.997Λ fails at L = 1/2) |
| **Direction (W)**, near-coincidences | **UNDECIDED** | not addressed; any pair-correlation route is blocked by CORE :50–52 (AH) unless it says what excludes AH |
| **Phase** | **UNDECIDED under §3; finding: NOT parity-shaped** | B3 rev 2 (bb PASS): on TTY's route the bottleneck is LV for powers of ζ's partial sums, data with no prime content. Branch 1 needs a passing argument, which does not exist; branch 2's persistence cannot be demonstrated for an open problem; SUPPORTED's twin reproduction is trivial (twins share ζ). No KT clarification is proposed (bb advises against; the lead agrees) |
| **Sign source** | **UNDECIDED, leaning NOT parity** | track C: SUPPORTED unavailable (no 𝒮-premise argument and no twin); the Pellet coincidence is model-specific and one-way; over ℤ, parity is broken in specific problems without a sign source (FI x² + y⁴, HB x³ + 2y³, MR; FROM MEMORY), and by a RELATIVE Frobenius route in the Siegel-zero proof (unrefereed preprints: OpenAI; Banks 2610.15483, Green 2610.00311; Banks Lemma 6.1, Green Lemma 5.1; CITED-READ, C/addendum_siegel.md rev 3, bb PASS), while the ABSOLUTE route ζ needs is missing (on ζ the method gives only a Chebyshev-direction bound, PROPOSED) |

No face is SUPPORTED.

## Calibration objects

- The rough P₂ twin c(n) = Σ_{pq=n, p,q>n^ε} log p log q/((1 − 2ε) log n) is the twin of record (B1d rev 3, bb's D3). It is NOT
  CERTIFIED: its mass proof and its Bombieri–Vinogradov estimate (Pan–Ding–Wang plus roughness) are owed. No twin calibration was used
  in any verdict above.
- The window combs of track A (Λ − log2·δ₂; c(2) = s·log 2) are CERTIFIED as window-form failures, not as parity twins.

## What the round leaves (proposed, for the user)

- **For CORE (the user's decision; not proposed as a CORE edit here).** "Parity is not the one wall": REFUTED on precision, and not
  parity-shaped on phase (formally UNDECIDED). The two faces with findings point at ζ's own analytic data instead:
  - the precision of the prime coefficients at window scale;
  - large values of ζ's partial sums at density scale.

  The two pointers pull opposite ways on prime data: precision needs the prime coefficients exactly, while phase's sufficient
  condition needs none. That is a candidate for a new labelled hypothesis, and only that.
- **KT entry.** If recorded, KT-PAR1 v3 would become KT74 in KT_INDEX, by the dated-version procedure.
- **Open, for a successor round if wanted:**
  - the D3 twin's certification;
  - the (W) face;
  - H2 and H3 (B2): whether any unconditional sixth-moment saving is known for T^{1/3} < N < T^{1/2} (not read); ANTEDB not read.

## Owed before this gate is FINAL

1. Done: bb's review of rev 2 and delta of rev 3 (REVIEW_GATE0 6cc19f18, ACCURATE).
2a. **The user held PAR-1 open on 2026-10-20** ("Hold open"), to run B2 and/or certify the twin with the subagents after
    2026-10-21 16:00 ET before closing. The PLAN wording fix the user approved is applied (PLAN 9fabf7ae).
2. The user's word on the verdict (negatives to the user first).
3. Not blocking: MT24 (TTY's Lemma 40 source), unread and not load-bearing; Ingham at source; Rosser–Schoenfeld 1962 and Montgomery–Vaughan at primary source.

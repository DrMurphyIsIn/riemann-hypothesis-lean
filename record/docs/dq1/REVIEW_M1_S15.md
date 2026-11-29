# REVIEW_M1_S15: bb's check of M1 §15 (the state of the art on the Connes route; the HODGE-1 carry-over; the T-S2 falsifier)

2026-11-01. **AI review by bb, NOT an operator read-back.**
- I read Connes–Consani 2006.13771 at source (alphaXiv full text): the abstract, the introduction, Thm 1, (5), Thm 3 (= 4.7),
  the plan on pp. 5–6, the §6 overview, Fact 6.1 and the references.
- I read the HODGE-1 record (A/literature_map.md, B/structure.md, B/src headers, B/out/controls_summary.txt).
- I searched the internal tree, the auditor's tree, [Arda checkout], [Telperion checkout] and [Telperion work checkout] for any construction of Π_S.
- No team file other than this one was written.

**Object.** M1/memo.md **e8f23c14778aadffffef011a1fa47fe4**, §15. The pre-copy memo_pre_bb12.md is 7aa8625d. R1 (from
REVIEW_M1_S14) is folded into §14 ✓.

## Verdict
- **(a) Citations: FAITHFUL**, with three nits.
- **(b) HODGE-1 carry-over: CORRECT.** Π_S onto M·S(1,1) was never built.
- **(c) T-S2 falsifier: NOT the right first test as written.** One required edit, R1 (load-bearing for T-S2's design).

## (a) CC 2006.13771 at source

| memo claim | source | result |
|---|---|---|
| Abstract, verbatim | "All the ingredients and tools used above make sense in the general semi-local case, where Weil positivity implies RH." | ✓ verbatim |
| Thm 1 | g ∈ C_c^∞ with support in [2^{−1/2}, 2^{1/2}] and Fourier transform vanishing at i/2 and 0. Then W_∞(g∗g*) ≥ Tr(ϑ(g)Sϑ(g)*). S is the projection onto Sonin's space: even functions which, together with their Fourier transform, vanish on [−1, 1] | ✓ |
| (5), Thm 6.11, 13 < c < 17 | (5) needs only ĝ(i/2) = 0: W_∞(g∗g*) ≥ Tr(ϑ(g)Sϑ(g)*) − c\|ĝ(0)\|² | ✓ (the memo gives c only; fine) |
| Thm 3 (= 4.7), prolate correction ε | Tr(ϑ(f)S) = W_∞(f) + ∫f(ρ)ε(ρ)d*ρ, with ε given by (14) in prolate data | ✓ |
| E∘Q = −2ε′(1⁺)(Id − K), K Hilbert–Schmidt | Verbatim on p. 5; ε′(1⁺) ≈ 22.9965. HODGE-1's cc_kernels gives 22.99647568387, consistent | ✓ |
| A single eigenvalue > 1, conditioned away; Toeplitz q^ℤ, q → 1⁺; finite-rank T | Plan steps 1–6, p. 5. "for q ∼ 1, the operator K_q has only one eigenvalue > 1"; "the only eigenvalue of K which is > 1" | ✓ (see nit A2) |
| Thm 6.11 computer-assisted; Fact 6.1 ≈ 0.00122 | "The proof is a computer calculation of the L¹([0, log 2]) norm"; 2∫\|τ − χ\| ∼ 0.00122. Fact 6.5 (m = 1732) is also numerical | ✓ (see nit A3) |
| No primes, since f has support in (1/2, 2); the plan of support (p⁻¹, p) for {∞, 2, …, p} | Intro, p. 2 | ✓ |
| "not yet in shape" | "an intersection theory of divisors (on the square of the Scaling Site), thus not yet in shape to handle the delicate principal values" | ✓ (see nit A1) |

**Nits.**
- **A1.** The quoted phrase drops CC's parentheses and the clause "to handle the delicate principal values". The meaning is
  unchanged.
- **A2.** "K's single eigenvalue > 1" is CC's *numerical* observation on the Toeplitz K_q (plan step 2). The conditioned bound is
  then established through the computer-assisted §6.5–6.7. Put this fact under the same CITED-READ, computer-assisted label as
  Thm 6.11.
- **A3.** "Archimedean place, done (CC 2020)." The positivity W_∞ ≥ 0 on (1/2, 2) is older. CC: "This result was proved in [34]
  by reducing it to an explicit computation" ([34] = Yoshida 1992, *On Hermitian forms attached to zeta functions*). CC's Thm 1
  is the *conceptual strengthening* (the Sonin trace). Also, "floating point" for Fact 6.1 is our inference; CC say only
  "computer calculation".
- **Not checked.** The CCM 2310.18423 paraphrases (labelled "not re-checked verbatim").
- **Relevant, and missing from the memo.** CC p. 33: "for intervals of length a bit smaller than log 2 the largest eigenvalue
  λ_max of K_I is less than 1 … this no longer holds true when the interval length gets closer to log 2". So the count of
  eigenvalues > 1 grows with the window. On T-S2's window (length up to log 3) expect more than one eigenvalue to condition away.
  That fits (C2)'s "finitely many".

## (b) HODGE-1 carry-over

- **Strategy I** is recorded at literature_map.md:268 ✓.
- **Its DOMINATION form is DEAD** at structure.md:334 ✓. That form is the archimedean SoninTr (Π_∞, ε kernel) with prime 2 as a
  perturbation, W = SoninTr − Re E + pole − w2·Q2 (strategy_checks.py).
- **A = K + pole stops being positive:**
  - λ_min A, odd sector: 4.6e−3 at 0.37 and −0.024 at 0.38;
  - λ_min A, even sector: 8.6e−6 at 0.41 and −1.0e−3 at 0.42;
  - the verdict text gives the crossings as ≈ 0.375 (odd) and ≈ 0.411 (even). The memo's "0.38 / 0.42" are the first negative
    grid points. That is a nit; either reading is fine if labelled.
- **‖P_S ϑ(2) P_S‖ = 1** is PROVED (structure.md:341–348; gate0.md:29). The pure Sonin route reaches 0.39–0.42 ✓.
- **Π_S was never built ✓.**
  - HODGE-1's Sonin forms all use the archimedean ε kernel (cc_forms.py: S = K + E).
  - literature_map item 5 (E_S := Tr(ϑ(g)Π_Sϑ(g)*) − (W_∞ + W_2)(g); "Kill Strategy I if |E_S| ≥ |E_inf|") was never run.
    Nothing in B/structure.md, B/src or B/out computes E_S.
  - A tree search of the internal tree, the auditor's tree, [Arda checkout], [Telperion checkout] and [Telperion work checkout] for Π_S / Pi_S / M S(1,1) finds only
    the literature map, the M1 memo, the DIVE_LOG, and unrelated "Π_S − π_S" prime-counting hits (wall5/8/9).
- **"Π_S ≠ M Π_∞ M⁻¹" ✓.** M Π_∞ M⁻¹ is the idempotent onto M·S(1,1). It is self-adjoint iff M*M commutes with Π_∞.
  - M*M = 3/2 − 2^{−1/2}(ϑ(2) + ϑ(1/2)).
  - ϑ(2) maps S(1,1) onto S(2, ½) ⊄ S(1,1), so M*M does not commute with Π_∞.
- **M = 1 − 2^{−1/2}ϑ(2) ✓.** On the Mellin side it multiplies by 1 − 2^{−1/2−is} = L_2(½ + is)⁻¹. It is invertible, since
  ‖2^{−1/2}ϑ(2)‖ < 1.
- **The T-S2 window ✓.** f-support (1/3, 3) contains 2 and ½ only among the prime powers (4 is outside), so S = {∞, 2} exactly.
  L_g = ½ log 3 = 0.5493, which matches PR #710's 5493/10000.

## (c) R1 (required; load-bearing for T-S2's design): the falsifier as written is Weil positivity itself, and its controls are not expected to fail

**1. It is the identity again.**
- By step 2 (the semilocal Thm 4.7 identity, or literature_map item 5's definition of E_S),
  Tr(ϑ(g)Π_Sϑ(g)*) − Re E_S(g) = (W_∞ + W_2)(g∗g*).
- So "Tr(ϑ(g)Π_Sϑ(g)*) − Re E_S + pole ≥ 0 for every g" **is W(g) ≥ 0**. That is the same algebra as HODGE-1 R1 ("the Sonin slack
  is the Weil form itself", structure.md R1), one place up.
- W ≥ 0 at L = 0.40 is already known: KWin2 covers L ≤ ½; PR #710 covers 5493/10000; HODGE-1's true odd floor at 0.40 is 1.47e−2.
- So the test cannot fail. A pass says nothing about Π_S.

**2. The controls.** HODGE-1's own controls_summary.txt, odd sector at L = 0.40, gives these full Weil-form floors:

| input | floor |
|---|---|
| true | +1.47e−2 |
| q = 1.9 | **+8.11e−2** |
| q = 2.1 | −3.79e−2 |
| 1.05·w2 | **+1.77e−2** |

- So "the bound must FAIL there" is false for 2 of the 3 fakes at a statement of W-level strength.
- The even sector at 0.40 also splits: q = 2.1 is +7.29e−4 and 1.05·w2 is +2.23e−5.
- All three fakes fail only from L ≈ 0.45 in the even sector (−3.30e−2, −7.33e−3, −5.90e−4). That matches HODGE-1's finding that
  fakes break only the even pole Schur step.

**3. The right first test** puts the content in the remainder, as CC do.
- **Calibration (L ≤ ½ log 2, where W_2 = 0 on the class).** Build Π_S (Strategy I step 1 / (C1)). Check that
  Tr(ϑ(f)Π_S) − E_S(f) reproduces W_∞(f) if E_S comes from an independent prolate formula. If E_S is defined by subtraction,
  report E_S next to CC's E_∞ instead (literature_map item 5: "Kill Strategy I if |E_S| ≥ |E_inf|").
- **Falsifier (L = 0.40, odd, where the archimedean A < 0).** Test the domination of the remainder, the CC (5) analogue:
  W_{∞,2}(g∗g*) − Tr(ϑ(g)Π_Sϑ(g)*) + c|ĝ(0)|² ≥ 0 on the conditioned class. Equivalently, count the eigenvalues of the
  semilocal K_S above 1 on the window.
  - This is strictly stronger than W ≥ 0, because it drops the positive Tr(ϑΠ_Sϑ*), so it can fail.
  - It fails ⇒ Strategy I is dead in its semilocal form at that L.
  - It passes with a finite, small count ⇒ (C2) is alive.
- **Controls.** Build Π_{S,q} from M_q = 1 − q^{−1/2}ϑ(q) for q = 1.9 and 2.1, and the 1.05·w2 weight. Report them as
  calibration. Treat them as discriminating only where W_q itself is negative: at 0.40 that is q = 2.1 odd and q = 1.9 even;
  all three are negative in the even sector at L ≥ 0.45. A remainder bound that also holds for the fakes in the odd sector would
  show that the mechanism is not arithmetic there, which is informative, not a failure of the test.

## Other

- The "honest scope" bullets are correct: T-S2 is not RH, and (C1) is construction work CCM deferred ✓.
- §14 still has N1 (Lemma 1 / Cor 2 is not an S → global comparison; Connes sketches the ℚ analogue). It is cosmetic and left for
  the lead's batch.

No RH-facing claim. conjecture1_proved = False. AI review by bb, NOT an operator read-back.

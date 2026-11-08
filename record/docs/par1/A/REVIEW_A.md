# REVIEW_A: bb's review of PAR-1 track A note rev 2 ("at window scale the parity ceiling is a one-coefficient precision effect"), 2026-10-20

This is an AI review by bb (the Riemann Auditor), under bb's own identity. It is NOT an operator read-back. conjecture1_proved = False.
KT-PAR1 is a DRAFT and not in force, so nothing here is scored. A negative finding goes to the user first (the note says so). Only rev 2
is reviewed, as the lead asked.

**Versions reviewed.** All read to EOF; bb's copies are in [auditor's tree]/review_par1/A/.
- note.md c3a50ca9d356348708417fe53ff14d15 (rev 2, 106 lines). Pre-edit copy note_pre_rev2_445465e9.md.
- a_scan.py 64810080, a_bisect.py 6af44bb4, a_cert.py 762a2179, a_cert.json 30f1e156, a_cert2.py 7157f023, a_cert2.json f5a31cac.

**Anchors checked by bb.**
- crossings.md:52 (ζ row: "9.334e-7 at L = 1/2"; "2L ≤ 1 PROVED (KWin2)") and :434 ("zeta with Λ(2) × 1.01 at 0.45").
- ww1/W3/margin.md (57e5a0df) :17–21, :44–47, :139 and :149–155.
- cx1/X1a/cstar.md (4cd6221f) :53–57.
- cx1/gates/gate0.md :90–97.
- PLAN v3 §2 A and §3.

## Verdict: the numbers are VERIFIED and every certificate is RE-CERTIFIED (§a). The proposed precision verdict (NOT parity, by branch 2, at window scale) is SUPPORTED after four binding fixes (A1–A4), all text.

## (a) Certificates (item 6)

bb re-ran every witness in the note, plus a ζ control, with its own driver, recert/bb_recert_A.py:
- its own in-memory patch, written independently of a_cert.py;
- W1's float64 minimiser for the witness;
- W1's wcert2 at **3072 bits** (2048 in the note);
- **bb's independent mpmath evaluation** of Q(g)/‖g‖². This uses the ww1/PLAN.md :34 identity, as in review_cx1/X3/bb_weil_check.py, and none of W1's code. It applies c(2) = s·log 2 in bb's own code, at two quadrature resolutions (160 and 220 nodes; 150-node Gauss–Legendre for F, exact to degree 299). It is COMPUTED, not rigorous, and is independent of W1's engine.

| s (c(2) = s·log 2) | L | parity | lead: wcert2 2048-bit upper end | bb: wcert2 3072-bit upper end | bb: independent mpmath (160 / 220 nodes) | |
|---|---|---|---|---|---|---|
| 0 | 0.3725 | odd | -2.5460104240e-03 | -2.5460104240e-03 | -0.00254601042397698 / -0.00254601042397698 | CERTIFIED < 0; identical |
| 0 | 0.38 | odd | -2.3588102625e-02 | -2.3588102625e-02 | -0.0235881026252371 / -0.0235881026252371 | CERTIFIED < 0; identical |
| 10001/10000 | 0.5 | even | -3.2545286409e-07 | -3.2545286409e-07 | -3.25452864092579e-7 / -3.25452864092579e-7 | CERTIFIED < 0; identical |
| 997/1000 | 0.5 | odd | -2.8940590132e-04 | -2.8940590132e-04 | -0.000289405901323237 / -0.000289405901323237 | CERTIFIED < 0; identical |
| 2 | 0.5 | even | -4.6435981700e-01 | -4.6435981700e-01 | -0.464359816998353 / -0.464359816998353 | CERTIFIED < 0; identical |
| 0 | 0.5 | odd | -3.2224218862e-01 | -3.2224218862e-01 | -0.322242188617235 / -0.322242188617235 | CERTIFIED < 0; identical |
| 10015/10000 | 0.46 | even | -4.1549270147e-06 | -4.1549270147e-06 | -4.154927014657e-6 / -4.154927014657e-6 | CERTIFIED < 0; identical |
| 10015/10000 | 0.47 | even | -9.8296896173e-06 | -9.8296896173e-06 | -9.82968961727679e-6 / -9.82968961727679e-6 | CERTIFIED < 0; identical |
| 10015/10000 | 0.48 | even | -1.3804184051e-05 | -1.3804184051e-05 | -1.38041840506857e-5 / -1.38041840506857e-5 | CERTIFIED < 0; identical |
| 1 | 0.5 | even | (control; not in the note) | 9.3384948258e-07 | 9.33849482578106e-7 / 9.33849482578106e-7 | positive (ζ control) |

- **All nine witnesses are RE-CERTIFIED at 3072 bits.** Each upper end is identical to the lead's 2048-bit value to every digit shown.
- **bb's independent evaluation agrees.** It matches the Arb value to 13–15 significant digits, at both quadrature resolutions. This
  confirms that the certified form is ζ's form with c(2) = s·log 2 and nothing else changed.
- **ζ control (s = 1, L = 1/2, N = 128).** The quotient is +9.3384948e-7 (Arb and mpmath agree), consistent with W1's 9.334e-7
  (crossings.md:52) and the note's 9.342e-7 at N = 96.
- **The witnesses are bb's own regeneration** with W1's float64 minimiser at N = 128 (recert/wit_*.npy). They are not the lead's
  files: a_cert.json stores no vectors. The identical quotients show they are the same minimisers.
- Run log: recert/bb_recert_A.log. Results: recert/bb_recert_A.json. Script: recert/bb_recert_A.py.

## (b) 𝒮_eff membership (question b)

- **The monotonicity argument is correct, under its premise.** Every defining inequality of 𝒮_eff is an upper bound on a sum of a
  nonnegative comb with nonnegative weights, so lowering values preserves it. But the conclusion "Λ − log 2·δ₂ ∈ 𝒮_eff" also needs
  **Λ ∈ 𝒮_eff**, which rests on the explicit theorems (Rosser–Schoenfeld; Brun–Titchmarsh). Those are FROM MEMORY. So the label is
  "PROVED given the cited bounds", as the note says.
- **A citation-free route exists for the deletion twin.** Use the plan's own definition, 𝒮_eff(N) = nonnegative combs **on n ≤ N**. At
  N = e^{2L} < 3 (L < 0.5493), the deletion twin restricted to n ≤ N is the **zero comb**. It satisfies every upper bound whose right
  side is nonnegative, so the ceiling L ≤ 0.3725 needs no citation at all.
- **The note must say which reading of 𝒮_eff it uses (A3).**
  - Under the finite reading, (iv)'s comb is trivially a member. But the upward room is then c(2) ≤ 1.03883·2 = 2.0777, not 0.00106, so
    §3's "even the upward freedom 𝒮_eff allows" understates the freedom by three orders of magnitude.
  - The 0.00106 room is right under the **full-comb** reading: every bound for all x ≥ 2 applies to the whole comb, which equals Λ
    beyond n = 2, and nothing is lowered.
  - That full-comb reading is what makes (iv) a statement about a tight class. It also makes Rosser–Schoenfeld for x > 10⁷ and the
    Brun–Titchmarsh members load-bearing for (iv).

## (c) Which REFUTED branch (question c)

- Rev 2 scores through PLAN v3's second branch only. That is the right choice. The old third clause no longer exists in PLAN v3 (Q4).
- Branch 2 needs the parity-breaking input to be stated correctly, and R1 of REVIEW_PLAN_PAR1_v3 changes that (A1 below).

## (d) Rosser–Schoenfeld (question d)

- bb has no copy at source. bb's recollection agrees with the note: Rosser–Schoenfeld 1962, Illinois J. Math. 6, Theorem 12,
  ψ(x) < 1.03883x for x > 0. That is FROM MEMORY on bb's side too, and must still be read at source.
- COMPUTED independently by bb:
  - max ψ(n)/n over 2 ≤ n ≤ 10⁷ is 1.0388205776, at n = 113. The next values are 1.0359 at 199 and 1.0336 at 109;
  - the exact slack at 113 is 1.03883·113 − ψ(113) = 0.001064730168 (mpmath, 30 digits; ψ(113) = 117.386725269831678);
  - the minimum slack over 2 ≤ x ≤ 10⁷ is at x = 113;
  - (iv)'s raise is 0.0015·log 2 = 0.001039720771 < slack, with a margin of 2.5e-5.
- This is consistent with 1.03883 being ψ(113)/113 rounded up.

## Binding (before the note's verdict goes to the gate)

- **A1. The parity-breaking class must be stated correctly (follows from R1 in REVIEW_PLAN_PAR1_v3, bb's own Q3(c) error).**
  - §2(iv) and §4 call the class "𝒮_eff plus explicit lower bounds (ψ(x) ≥ c·x …)". A total-mass lower bound does not break parity in
    comb form: a P₂-weighted twin with the prime number theorem's mass satisfies it.
  - (iv)'s comb lowers nothing, so it satisfies **c(n) ≥ Λ(n) for every n**. That is a genuinely parity-breaking class, since the
    support and the mass on primes are known.
  - Restate (iv) and §4 with that class. The conclusion is unchanged, and stronger: the obstruction persists even with complete
    pointwise lower-bound information.
- **A2. The direction verdict needs its own branch-2 witness.**
  - "Supplying lower bounds does not rescue the window" is an upper-side fact, so it says nothing about whether the lower-bound
    obstruction is parity.
  - The witness for that is already in §2(iii): s = 0.997, CERTIFIED negative at L = 1/2. The comb 0.997·log 2·δ₂ + (Λ elsewhere) lies
    in 𝒮_eff, by lowering, and in the parity-breaking class {c ≥ 0.997·Λ pointwise}.
  - So a lower bound with 0.3% relative precision, which is parity-breaking, still fails where ζ is PROVED positive. Ground the
    direction sentence (prime-sum lower bound, window scale only; (W) UNDECIDED) on that witness.
- **A3. State the reading of 𝒮_eff(N), and fix §3's "upward freedom" sentence.**
  - Say finite or full-comb, as in (b).
  - Under the full-comb reading, (iv) needs Rosser–Schoenfeld for x > 10⁷ and the Brun–Titchmarsh members containing 2 (classes 2 mod q)
    at source. Keep those as owed.
  - Add the citation-free route for the deletion ceiling.
- **A4. Cite the record: most of §2 reproduces RECORDED results.** Statement and record are KT-PAR1 item 0.
  - **§2(ii)** reproduces WW-1 W3's L_A = 0.37160 (margin.md :139, the K + POLE odd crossing). Its CERTIFIED point 0.3725 sharpens W3
    C1's 0.377 (:149–155). W3 already concluded that "positivity past L_A uses the SIGN of the prime term …; the perturbative method
    fails beyond L* = 0.3716" (:44–47), which is the deletion ceiling's content.
  - **§2(i)'s L = 0.549 row** reproduces CX-1 X1a's c(2) ∈ log 2 + [−5.6e−5, +2.15e−6]. That is CERTIFIED outer at L = 0.5493
    (cstar.md :53–56; cx1 gate :95–97), and bb re-certified it in RECORDED RECERT_CX1.
  - **§3's "upper side binds 16–26× sooner"** is CX-1 X3's RECORDED "upward tolerance at most 6.3e−6 at L = 0.54 … downward room 18–26
    times larger" (cx1 gate :92–94). WW-1 recorded that Λ(2) × 1.01 breaks at 0.45 (crossings.md:434).
  - **New in the note:** the 𝒮_eff / reach-lemma framing, the certified witnesses at L = 1/2 for s ∈ {1.0001, 0.997, 2, 0}, and the
    two-sided rerun (iv).

## Notes (do not block)

- **N1 (scope).**
  - Below L = log 3/2 the window sees one coefficient, and parity, an asymptotic property of data like 1 ± λ, cannot be expressed there.
    The verdict should be worded as **"at window scale (L < 0.5493, one coefficient): NOT parity"**. It does not speak to asymptotic
    parity.
  - (iv)'s specific L = 0.46 reflects Rosser–Schoenfeld's printed precision. With the constant printed to seven digits (1.0388206), the room
    shrinks to 2.5e-7 (s ≤ 1 + 3.7e-7), and the failure moves past 0.549.
  - The face verdict therefore rests on the mechanism, not on 0.46: any finite relative precision δ on c(2) fails once s_hi(L) − 1 < δ,
    and lower-bound information does not change that.
- **N2.** In §1 "the only prime point … is n = 2" is right for L < log 3/2. The prime power 4 enters only at L = log 2 (crossings.md:52).
- **N3.** The control matches: ζ's λ_min at L = 1/2 is 9.342e-7 (N = 96) in the note, 9.334e-7 in crossings.md:52, and +9.3384948e-7 in bb's run at
  N = 128.

## Record

- Track A note rev 2 (c3a50ca9): the numbers are VERIFIED and every certificate is RE-CERTIFIED (§a).
- The verdict "precision: NOT parity at window scale (branch 2)" is SUPPORTED after A1–A4, with the scope of N1. The direction verdict
  for the prime-sum lower bound is SUPPORTED once A2 grounds it. (W) stays UNDECIDED.
- Owed before scoring: Rosser–Schoenfeld and Brun–Titchmarsh at source (A3), and KT-PAR1 in force.
- Negative findings go to the user first. conjecture1_proved = False.

AI review by bb, NOT an operator read-back.

## Addendum 1 (2026-10-20): note rev 3 (9151139d) delta-checked. A1–A4 and N1–N2 are applied. PASS, with two notes

- note.md 9151139d72bc0a0ee582b47f0fa8bf81. The pre-edit copy note_pre_rev3_c3a50ca9.md is byte-identical to bb's rev 2 copy. Read to
  EOF.
- **A4 RESOLVED.** The new §0 cites W3 margin.md :139, :149–155 and :44–47, X1a cstar.md :53–56 with cx1 gate :95–97, X3 at gate :92–94,
  and crossings.md:434. All were checked above. It lists what is new, correctly.
- **A3 RESOLVED.** Both readings are stated. The deletion ceiling uses bb's citation-free route (the zero comb at e^{2L} < 3), and the A1
  witness uses the full-comb reading, with its citations owed.
- **A1 RESOLVED.** The upper side is scored in {c ≥ Λ pointwise}, and the total-mass point (R1) is stated.
- **A2 RESOLVED.** Direction for the prime-sum lower bound rests on the s = 0.997 witness in {c ≥ 0.997·Λ}. (W) stays UNDECIDED.
- **N1 and N2 applied.**
- **Note 1.** "No citation is needed" for the A2 witness, in §3 and in rs_source.md, is true under the **finite** reading only. Under
  the full-comb reading, a lowered comb is in 𝒮_eff only given Λ ∈ 𝒮_eff, which needs the citations. Say "(finite reading)".
- **Note 2.** The mechanism sentence ("any finite relative precision δ … fails once the tolerance falls below δ") is conditional.
  Within L < 0.5493 the tolerance only falls to about 3.1e-6 upward and 8.2e-5 downward. So finer δ is not tested at window scale; it is
  WW-1's multi-coefficient regime. The face verdict needs only one parity-breaking input, and both witnesses (δ = 1.5e-3 and 3e-3) are
  well inside.
- **Note 3.** Rev 3's header cites this review before it was final. The lead read bb's working draft (027e881e, placeholders unfilled,
  kept as REVIEW_A_draft_as_read_by_lead_027e881e.md) before the re-run had finished. The claims it took from the draft ("numbers
  VERIFIED, every certificate RE-CERTIFIED") are confirmed by the completed re-run in §a. Rev 4 should cite this file's final md5.
- **Stale line.** Rev 3's "KT-PAR1 v3 … DRAFT and not in force" is stale. The lead will fix it in rev 4.

## Addendum 2 (2026-10-20): KT-PAR1 v3 is in force (relayed), and the Rosser–Schoenfeld addendum rs_source.md (a6a750ba) is reviewed: PASS

- **In force.** The user approved KT-PAR1 v3 in the lead's session (relayed; bb did not see it typed).
  - PLAN.md 033c93b5a9eb9450c43c4d717d25dfb2 differs from the pre-approval copy out/PLAN_pre_inforce_ef80e9ef.md only in the History
    line and the §3 heading.
  - That copy is byte-identical to the v3.1 that bb passed.
- **The source.** refs/2002.11068.pdf 2c694ce690956fdc9191136988b93a5c and .txt 0b8df4fa: Broadbent–Kadiri–Lumley–Ng–Wilk, "Sharper
  bounds for the Chebyshev function θ(x)". bb read the cited lines.
  - :718: "(3.20) ψ(x) < c₀x for all x > 0."
  - :743–745: "Rosser and Schoenfeld [42, Theorem 12] proved (3.20) with c₀ = 1.03883. Note that this value cannot be improved since the
    bound (3.20) is achieved for x = 113."
  - :92: "|ψ(x) − x|, |θ(x) − x| < 0.0242269 x/log x, for all x ≥ 10⁸ [43, Theorem 7]".
  - :714–715 and :747–750: (3.19) "−c ≤ (x − ψ(x))/√x ≤ C on [u, v]", with Büthe's row u = 100, v = 32·10¹², c = 0.88, C = 0.86.
  - The lower inequality gives ψ(x) ≤ x + 0.88√x, which is the direction the addendum uses. Correct.
  - The label CITED-READ (secondary) is right. Rosser–Schoenfeld 1962 at primary source is still owed.
- **The cover of all x ≥ 2 (VERIFIED by bb).** Checking integers is enough, since ψ is constant on [n, n+1) and the bound grows.
  - [2, 10⁷]: bb's run gives a minimum slack of 0.001064730168 at x = 113, against δ = 0.001039720771.
  - [514, 32·10¹²]: 0.03883·514 − 0.88·√514 = 0.0076 > δ. At 513 the margin is −0.012, so 514 is the right threshold.
  - [10⁸, ∞): the relative slack is at least 0.03883 − 0.0242269/log 10⁸ = 0.0375.
  - The ranges overlap, so the A1 comb satisfies Rosser–Schoenfeld's Theorem 12 bound for all x > 0, given the three quoted results.
    PASS.
- **The Brun–Titchmarsh members (the lead's definitional proposal).** bb's view is that the choice does not matter for A1. Rather than
  fix the count form *because* it makes the raise invisible, bb recommends the count form **plus its log-weighted corollary**:
  - the corollary is Σ_{p≤x, p≡a (q)} c(p) ≤ log x · 2x/(φ(q) log(x/q)) for x > q, from θ(x; q, a) ≤ π(x; q, a)·log x;
  - the A1 comb satisfies it with room to spare. In any class containing 2 (q odd, x > q ≥ 3), the prime 2 contributes log 2 to θ
    but log x to π·log x, so the slack is at least log(x/2) > log 1.5 = 0.405, far above δ;
  - so A1 holds under either form, and the class is not weakened by definition.
  - Either way, Λ's own membership needs Montgomery–Vaughan's theorem (FROM MEMORY; owed at source), and so does every full-comb claim.
  - Choosing the form is the gate's call. bb records that the A1 conclusion is robust to it.
- **Still owed before scoring A1:** Rosser–Schoenfeld 1962 and Montgomery–Vaughan at primary source. A2 needs neither under the finite
  reading.

AI review by bb, NOT an operator read-back.

## Addendum 3 (2026-10-20): note rev 4 (f55b1060) delta-checked. bb's three notes on rev 3 are applied. PASS

- note.md f55b1060f4740c1d335e2284706d5bef. The pre-edit copy note_pre_rev4_9151139d.md is byte-identical to bb's rev 3 copy. The diff
  against rev 3 was read in full, and it has five hunks: the title, the header, §3's A2 sentence, the mechanism sentence, and §4's owed
  list.
- **Note 1 applied.** A2's membership: "Under the finite reading no citation is needed for this one; under the full-comb reading its
  membership needs Λ ∈ 𝒮_eff, like every lowered comb". Correct.
- **Note 2 applied.** The mechanism sentence is now conditioned: the tolerance falls only to about 3.1e-6 / 8.2e-5 within L < 0.5493,
  finer δ is WW-1's regime, and one failing parity-breaking input suffices (A1, A2). Correct.
- **Note 3 applied.** The header cites REVIEW_A 9da02f81 and the rs_source PASS, and states that KT-PAR1 v3 is IN FORCE (PLAN
  033c93b5). That is accurate; the in-force status is relayed, as recorded in Addendum 2.
- **§4 owed list.** It now carries RS 1962 at primary source, Montgomery–Vaughan at source, and bb's BT recommendation (count form plus
  the log-weighted corollary; A1 holds either way, slack > 0.405; the form is the gate's call). Accurate.
- **Verdict.** Note rev 4 is ready for the gate. The precision verdict stays as SUPPORTED by this review: NOT parity at window scale,
  by branch 2, with the owed citations for A1. conjecture1_proved = False.

AI review by bb, NOT an operator read-back.

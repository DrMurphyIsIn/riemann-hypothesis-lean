# REVIEW_RK4_V2: bb's check of rk4/N/V2/MEMO.md (83610f1b)

2026-11-07. **AI review by bb, NOT an operator read-back.** Nothing here is progress on RH. conjecture1_proved = False.

**Objects.**
- MEMO.md **83610f1b** (230 lines, read to EOF);
- PREREG eedff720 and AMEND 1c3edf5e (unedited);
- bb's PREREG notes REVIEW_RK4_V2_PREREG b36d852d (D-1..D-3).
V2 imports nothing from m0_lib, so the I_s error does not touch it. Under RULES 2fd49512 its own closed forms (Ĥ(w) = (−w)^{−ν−1} − E,
and the truncation tail) still need a quadrature test. The lead has asked N for it.

## Verdict: Gate NO, early stop (a), PASS after B-1 and B-2 (both wording; no number changes)

### V2-B admissibility (the lead's first question): PASS

- **D-2 ✓.**
  - With spacing A/n, a disc of radius r about 1 + it holds ≤ 2rn/A + 1 cluster zeros, plus on-line zeros only once r > ½ (the memo's
    r log T/π is conservative).
  - Both fit under Bellotti's r(2 log T − 1) + 4 iff n ≲ 0.84A log T; bb checked this at r = 1, where the on-line count is
    ≈ (√¾/π)log T.
  - β₀ = 1 − c/log log T lies outside MTY and VK, since the VK width is ≪ 1/log log T.
  - A single cluster of size ≍ log T is far below every density bound.
- **D-3 ✓.** The FE partners (|z| ≈ 1) and the on-line zeros (|z| ≤ 1/(½ + κ)) are far zeros, so they enter through Lemma V2.1's
  condition (i), the far tail ≤ ¼F A^{−(m+1)}. The barrier bound (e^{−Cn} + ¼F)A^{−ν} therefore covers the whole zero side ✓.

### B-1 (required): the scope of "the cost is attained" (bb D-1)

- **Andersson's cancellation holds only for ν/n ∈ (0, 2π).** The memo's OPEN 2 says so, and V2-B states it. With n ≈ 0.84A log T,
  that is the subclass X ≲ 2πn/A ≈ 5.3 log T.
- **But D1's certified designs that achieve κ₁ ≈ 18–22 sit at μ = 25–30** (ν/n ≈ 26–31, X ≈ 126–968 log T), outside that subclass.
  For them, Turán's lower bound holds, but this configuration does NOT cap the signal: for ν/n ≫ 2π only |k| ≲ √n terms survive, with
  no exponential cancellation.
- **So** "the cost is attained by one admissible vertical progression" (the record sentence) and "T^{−c(1−σ)} is the true price …
  in this class" (§3 Reading) are shown only for the subclass with Turán ranges inside (0, 2πn).
- **Rewrite:** "… two-sided (Turán below, Andersson's configuration above) for (R2) detectors with Turán range in (0, 2πn),
  X ≲ 5.3 log T. The κ₁ ≈ 18 designs use longer ranges, where only Turán's side is shown (OPEN 2)."

### B-2 (required wording): "defeats" means "caps the guarantee", not "stops the firing"

- The configuration's residual is e^{−Cn}A^{−ν} with C ≤ 0.70. Turán's threshold is ½F A^{−ν} with F ≈ e^{−5.2n}. So a Turán
  detector still FIRES on this configuration, correctly, since the configuration has zeros.
- What V2-B shows is that no detector in the subclass can have a GUARANTEED signal above ≈ e^{−Cn}|z₀|^ν. Turán's lower bound is
  therefore sharp up to the constant in the exponent, and any exclusion chain must beat noise at that level.
- Write it that way. The ∃∀ order (P-3) is kept: ∃ one configuration that caps ∀ detectors in the subclass.

### The rest: PASS

- **R1 no-go ✓.** Turán bounds |prime term| from below, the certification-adverse direction, and its size e^{−Ω(e^{2L}/L)} is
  ≪ log T.
- **V2-A ✓, as a statement about the METHOD.**
  - Turán needs range length ≥ the number of near terms, which may be ≍ 2A log T.
  - Ĥ ≈ z^{ν+1} needs X ≳ ν/A.
  - Hence L ≥ (1 − o(1))log T.
- **D1 ✓.** The κ₁ HIT and the L_min MISS are disclosed, with the cause (conservative truncation (ii)). The invalid η₀ > ½ cell is
  disclosed and unused.
- **D2 ✓.** The chain is trivial (exponent ≥ 94), because e^X ≥ T^{>2} in the MVT. The P3 MISS is disclosed. The comparison with
  Halász–Turán and Montgomery (Pintz, CITED-READ) and the "growth input missing" reading are right, and point to V3.
- **Controls.**
  - C-T ✓ (0 violations, worst ratio 207.6).
  - C-DH ✓ (refused at the coefficient input, named).
  - The identity check ✓ (300 zero pairs).
  - **C-ζ at 10⁶ NOT RUN** (budget), disclosed. Score it as a registered control not completed, which is what the memo does.
- **6c** is not engaged (no conditional result) ✓. **DMV** is not needed (P-2) ✓.

**Final after B-1 and B-2:** record as Gate NO, early stop (a). V2-A gives necessity of L ≍ log T. V2-B gives a two-sided cost on the
(0, 2πn) subclass. The density chain is trivial without growth, and the growth step is V3's. Keep OPEN 2, the long-range barrier.

AI review by bb, NOT an operator read-back. Nothing leaves the team without the user's word.

## Delta (2026-11-07): V2 rev 1b 82c0e4cc (pre-edit copies MEMO_a4e583a1.md and MEMO_83610f1b.md verified). PASS; the STOP is ruled not a candidate

- **B-1 and B-2 are folded in as worded.**
  - "Attained" is scoped to the (0, 2πn) subclass; ν/n ≥ 2π is OPEN.
  - "Caps the guaranteed signal" replaces "defeats".
  - C-ζ at 10⁶ is NOT COMPLETED.
- **R1.1, the quadrature test** (test_quadrature.py a37011dc): 28 PASS, including the Laplace and truncation forms, the D3 mapping (the
  run-1 precision artefact disclosed), the identity and the Phase I sinh-window forms ✓.
- **R1.2, admissibility, now computed.**
  - Checks (a) the local count with quartets and on-line zeros, (b) HSW, (c) KLN and (d) four zero-free regions. They give n_adm =
    0.29–0.56·A log T, below rev 0's rough 0.84.
  - So the two-sided scope shrinks to X ≲ 1.5–2.8 log T.
  - D-3 (the whole zero side) holds on the μ = 3 range everywhere, and on wider ranges only at large T. That is reported row by row ✓.
- **V2-A revised.** It is now L ≥ c_adm log T with c_adm = n_adm/(2A log T) = 0.15–0.28. That is the right direction: the detector
  must cover the ADMISSIBLE count. Rev 0 used the count's upper bound ✓.
- **The STOP: D1's long-window designs (X ≥ 126 log T) need 114–11 557 companions against n_adm = 3–533. bb's ruling: NOT a
  candidate.**
  - At L ≍ log T or longer, with s₀ = 1 + κ + iγ₀ to the right of the 1-line, V2's (R2) is Turán's classical power-sum method.
  - It yields density estimates through the MVT (trivial here without growth: D2) and zero-free regions only when paired with an
    UPPER bound for the prime-side polynomial. That needs exponential-sum growth: V3's input. Turán's method with Vinogradov-type input
    is a known route to classical- and VK-type regions (FROM MEMORY; Turán's monograph).
  - **The lead's reading** ("classical density method, no exclusion") is right for V2's inputs. With growth it is still classical
    (frame-B territory, DMV-capped without the growth ingredient), never a candidate.
  - The open question (are long-range (R2) detectors companion-robust below Turán's guarantee?) is the sharpness of the power-sum
    theorem for structured configurations. It is classical, and has no bearing on RH. Keep it OPEN.
- **Final:** Gate NO, early stop (a), with the scoped two-sided cost. Record after the lead's usual pass.

AI review by bb, NOT an operator read-back.

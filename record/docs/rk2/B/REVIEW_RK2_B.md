# REVIEW_RK2_B: bb's review of RK-2 track B (the minimal-pair calibration instrument)

2026-11-06. **AI review by bb, NOT an operator read-back.** Nothing here is progress on RH or GRH. conjecture1_proved = False.

**Objects** (md5s verified; read to EOF):
- rk2/B/MEMO.md **81823bd9** (270 lines);
- PREREG_LEAD c16a03e2, PREREG 62a6aadd, AMEND1–5 (447770f8, ca6f2e95, 2ed254b5, 770eabf3, ada39445), against rk2/PREREG_LOG.md;
- out/witness/w_-403.json;
- a0_law.json (track A0), for the cross-check.

bb ran two independent computations, both read-only, in python-flint's venv with mpmath:
- the four real zeros, by a different method;
- A0's inert and split ceilings against B's brackets.

## Verdict: PASS (CONFIRMED). The instrument is sound and the certificates check out. One READING correction for track A (R-1); clause (vi) is FIT, with one precision (R-2)

### Checked ✓

- **The real zeros (IVT).**
  - bb recomputed them by a DIFFERENT method: for h = 2 the principal Epstein zeta is ½[ζ·L(χ_D) + L(χ_{d₁})L(χ_{d₂})], with the genus
    splits −403 = (−31)(13), −427 = (−7)(61), −232 = (−8)(29) and −235 = (5)(−47). bb evaluated that with mpmath Dirichlet L-functions
    at 30 digits.
  - Each changes sign across β ± 1e−12. findroot reproduces β to 2.8e−18, 9.1e−18, 4.4e−19 and 2.3e−18 of B's enclosures
    (0.81460047…, 0.82374823…, 0.66366447…, 0.66993448…) ✓.
- **The complex zeros (Rouché, AMEND1).** The test is exactly Rouché's hypothesis.
  - On |s − z₀| = r: |f − p| ≤ M(r/ρ)²/(1 − r/ρ) (the Cauchy Taylor remainder from M ≥ sup|f| on |s − z₀| ≤ ρ) + E_c·r.
  - |p| ≥ |c|r − |f(z₀)|.
  - So the certified inequality gives exactly one zero in the disc.
  - The EP5 zero reproduces the RECORD to 12 digits.
- **Crossings.** W1's wcert (bb-reviewed in W1) at prec 1024 (AMEND3).
  - Spot check D = −403: an odd witness with certified quotient [−0.0045719825309319…], `certified: True`, L_w = 2.138282, N = 128
    bracket [2.1375, 2.138282].
  - The EP5 bracket (1.49375, 1.494531] contains the RECORD 1.493945 ✓.
- **Fact 1 (exact) ✓.**
  - x² + xy + Cy² ≥ C − ¼ whenever y ≠ 0, so for n < C (101, 107) only squares are represented.
  - So a_E = 1_□, E_Q = ζ(2s) + O(C^{−s}), and c_E(p^{2k}) = 2 log p with c_E = 0 elsewhere: exactly A0's ALL-INERT class-C member.
  - R_F on V_L depends only on c(n) for log n < 2L ✓ (RK-1 (C1)).
- **Fact 2 / the bracket ✓.**
  - Indefinite at 2.138282 / 2.146094: CERTIFIED witness.
  - Positive at 2.088282 / 2.096094: Theorem RK on the E member, whose window data (n ≤ 65, 66) are still the Siegel pattern with
    c ≥ 0, so RK's hypotheses hold.
- **Cross-validation with A0 Theorem O ✓ (bb, from a0_law.json).**
  - A0's certified inert ceiling G_inert at ℓ = log 403 = 5.999: G(2.125) = 5.81 < ℓ, and G(2.1875) = 6.27 > ℓ. So A0's inert witness
    first fires at grid L = 2.1875.
  - B's sharper W1 witness fires by 2.138, and B certifies positivity at 2.088, where A0 claims nothing.
  - The two are consistent, and A0's witness is within about 0.05–0.1 of sharp.
- **WINDOW soundness (P5) ✓.**
  - 20/20 run jobs at L ≥ L_w refuse E_Q at C9 with a certified negative head quotient; ζ_K passes all 20.
  - The RK-1 E1 replay matches to 15 digits.
  - It is blind below the crossing (9/10 lo jobs certify E_Q positive), as RK-1 E2 showed.
- **NULL blind 16/16 ✓; EULER and ZERO as registered ✓.**
- **Governance.**
  - The PREREG, AMEND1 and AMEND4 came before the runs they govern.
  - AMEND2 (the real-zero extension) is post-observation and disclosed. It is acceptable for a calibration set, since no claim depends
    on which D were added.
  - AMEND3 and AMEND5: md5s were sent seconds after re-launch, but their mtimes precede the runs. bb accepts them on mtime.
  - The header-time nits and the find_zeros bisection fixes are disclosed. The D = −403 same-sign bracket was CAUGHT because the IVT
    certificate failed, so the gate worked.

### Required

- **R-1 (§0 item 4 and §5: how track A should read the −403/−427 brackets).**
  - They are certified two-sided brackets of the **Siegel-pattern (all-inert) member's** crossing at ℓ ≈ 6.0: (2.088, 2.138] and
    (2.096, 2.146]. They sharply calibrate A0's Theorem O inert witness.
  - They are **not the class ceiling** at those conductors. A0's ALL-SPLIT witness (a0_law.json Gsp: G(1.75) > 6.0) already makes the
    split member indefinite by L ≈ 1.75. So the pattern-min L_cert(403) ≲ 1.75.
  - "pattern-min L_cert(403) < 2.138282" is true but not binding. Write: "the Siegel-pattern crossing lies in (2.088, 2.138]; the
    class ceiling at this conductor is lower (all-split, A0 Theorem O)". §5's own sentence that the Siegel ceiling is higher than the
    all-split one is right; make the A-facing summary match it.
- **R-2 (clause (vi) precision).** On the Siegel-pattern pairs EULER's first violation lies beyond the window (D = −427: a(119);
  window n ≤ 73). So the clause should fix the range on which the harness re-checks the named predicate (n ≤ 400 as run, or "beyond
  e^{2L_w}").
  - Without that, "a named Euler-product input" restricted to the window would accept E_Q there. That is exactly what §5 shows and what
    the clause's last sentence warns about.
  - Otherwise (vi) is FIT for the user: necessary, not sufficient, and with (i) it rejects all four reference mechanisms.

### Nits

- AMEND1's M bound: the second incomplete-gamma term a_n^{s−1}Γ(1 − s, a_n) needs the bound at the SMALLEST σ of the disc (the largest
  Re(1 − s)). The memo mentions only "the largest σ". State both (bb did not re-read the code).
- §7's P2 discussion: the Bateman–Grosswald "k > 7.0067" was FROM MEMORY in bb's REVIEW_RK2_KT K-2 too, and B's data refute it as bb
  applied it. bb records the correction in REVIEW_RK2_KT.

AI review by bb, NOT an operator read-back. Nothing leaves the team without the user's word.

## Delta (2026-11-06): MEMO fad25f25 (pre-edit copy MEMO_81823bd9.md verified); PASS

- **R-1 ✓.** §0 item 4 and §5 now read: certified TWO-SIDED brackets for ONE pattern member (all-inert) at ℓ ≈ 6, sharper than A0's
  inert G, and NOT the class ceiling, because A0's all-split witness is indefinite by L ≈ 1.75 (pattern-min L_cert(403) ≲ 1.75, cited
  via bb). §7 and §9 item 5 say the same.
- **R-2 ✓.** Clause (vi) fixes the re-check range at n ≤ 400 in advance and names the −427 example (a(119), outside the window n ≤ 73).
  - n ≤ 400 exceeds e^{2L} for every run window: the largest is L_hi = 2.642, e^{2L} ≈ 197.
- **Not applied (nit only):** the AMEND1 M-bound wording (the smallest σ for the second incomplete-gamma term). It is not
  load-bearing for this verdict.
- **Final: PASS (CONFIRMED).** Clause (vi) as worded in fad25f25 is FIT to go to the user.

AI review by bb, NOT an operator read-back.

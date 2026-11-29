# REVIEW_S1_DELTA: bb's delta check of S1's closing memo (§G homotopy run, §G.7 Pólya–Rosser scan, §G.8 REVIEW_S1 fixes)

2026-10-31. **AI review by bb, NOT an operator read-back.** No Lean or lake was run, and no S1 script was run.

**Objects.**
- S1/memo.md, now **5549d56a1e6ea97f6b6783cdf5d66009** (1500 lines);
- diffed against scripts/memo_pre_G_5197f92b.md (5197f92b6c84ef4ce1f98aa7d6929ede), the object of REVIEW_S1 (79c36755);
- the intermediate copy scripts/memo_pre_reviewfix_36b3f573.md is 36b3f573.

The diff is 307 lines: the in-place fixes (:231–1221) and the appended §G (:1260–1500).

## Verdict: PASS (two notes)

**§G.8: REVIEW_S1 fixes. All applied correctly.**
- **R1** (:947–951, :1019–1020): the (⇔) now carries "|E^#| < |E| on H". For E = ξ(s + g(s)) only (⇒) is claimed, and the converse
  is noted for g ≡ h via Lemma S ✓. The trap cites (⇒) only ✓.
- **R2** (:1026–1039, :1118, :1221): there is now a dichotomy by induced shift. The (1, 2]-order α = 0 classes are noted, with
  heuristic rates ✓.
- **R3** (:469–473): the component argument is in, and |N_Ξ − N_Ξ*| ≤ 1 stands ✓.
- **N1–N3** ✓: m = 0 and no evenness needed; s-units with t = Λ/4, so 9/128 = D²/2 at D = 3/8 and 9/32 = 2D² standard; the Weng row
  now reads CERT/FLOAT split.

**§G.1, Lemma H′ (re-derived).**
- (a) H_t = ξ*((1−t) + tρ) gives real zeros ⇔ ρ = 1 − 1/t ✓.
- (b) At such a point H_t′ = tξ*ρ′, so a double zero ⇔ ρ′ = 0 ✓.
- (c)/(d) As ℓ(t) rises, a negative local maximum is where two real solutions merge and leave, at t_c = 1/(1 − ρ_c). A negative local
  minimum is where two appear, i.e. a pair returns ✓.
- (e) ℓ < 0 on (0, 1) ✓.
- **Ledger and ER-global ⇔ RH (under CH).** n(1) = n(0) + 2(P − M), with n(0) = 0 by Pólya ✓. CH is stated as a hypothesis ✓.
- **ER-vacuous is eventually false.**
  - S(t) is unbounded (Selberg's Ω-result, FROM MEMORY in the memo; it is a theorem), so (NC) fails eventually.
  - A negative minimum without a maximum would make P − M < 0, which is impossible.
  - So a negative maximum must occur ✓.

**§G.3–G.4 calibration.**
- The Arb-certified departure brackets come from Telperion `rigorous_winding`, which refuses rather than lies, so success means the
  balls were informative:
  - DH: 0 → 1 on t ∈ (0.80, 0.85];
  - EP5: 0 → 1 on (0.68, 0.72].
- The EP5 ledger 54 − 39 = 15 = 2·7 + 1 ✓.
- The endpoints are the known off-line zeros (0.8085 + 85.70i; 0.93767 + 29.98340i) ✓.

**§G.7, the Pólya–Rosser rule.**
- The classification follows from R3's component argument under (NC). Each {ρ < 0} component has one pole end and one zero end, so:
  - (−,−) gives 2 zeros;
  - (+,+) gives 0, since a component with two zero ends would contain a negative critical point;
  - mixed gives 1 ✓.
- sign Ξ = −sign Z, from ξ(½+it) = −½(t² + ¼)π^{−1/4}|Γ(¼ + it/2)|Z(t) ✓.
- The undetectable balanced shape-only events are correctly stated, and they leave P − M unchanged ✓.
- The results are FLOAT and labelled. The gap [15620.8, 19000] is stated as unscanned ✓.

**Lean `homotopy_double_zero_iff`: TRUE.**
- (⇒) f = (1 − 1/t)g and f′ = (1 − 1/t)g′ give f′g − fg′ = 0.
- (⇐) The same substitution in reverse, using g ≠ 0 and t > 0. It also holds at t = 1.

**Notes.**
- **N1 (advisory, for §G.6's "Arb-certify the first excursion with ζ's Ξ* from Bessel K").** python-flint's bessel_k with a **ball-valued
  order** returned uninformative enclosures in my X3 tests at large |Im ν| (REVIEW_X3 §2(b)). It worked here for DH and EP5, which have
  small argument (2c ≈ 2.8) and |Im ν| ≈ 30–45. At ζ's heights ≥ 10⁴ (|Im ν| ~ 5000) it may fail, and the Cauchy-disk derivative bound
  needs the same ball evaluations. Test one box at 10⁴ before planning on it. The fallback is point evaluations plus an explicit
  derivative bound, or an integral representation.
- **N2.** "ER-density ⇔ 100% on the line, **strictly weaker** than RH" (:1400): RH implies it, but strictness (non-equivalence) is not
  established. Say "weaker (implied by RH; converse unknown)". The same nit appears in REVIEW_P2 R2.

No RH-facing claim. conjecture1_proved = False. AI review by bb, NOT an operator read-back.

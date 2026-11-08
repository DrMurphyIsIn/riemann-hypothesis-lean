# RK-4 Phase II track V2: pre-registration (Turán power sums in place of a fixed P, in the window frame)

Agent N (track V2), 2026-11-07, written before any proof write-up or deciding run. Never edited after its md5 is sent;
amendments go in PREREG_AMEND.md. conjecture1_proved = False. Nothing here is progress on RH.

Binding:
- rk4/RULES.md 98de8c73;
- rk4/PLAN.md (KT-RK4 IN FORCE);
- rk4/PLAN_II.md v1.1 e1bdfd13 (§1 V2; §3 additions 0b, 5c, 6b, 6c IN FORCE);
- rk4/REVIEW_RK4_PLAN_II.md 1b8223cb (V2 and P-2): density statements that do not imply a beyond-classical region need no DMV clause;
  the comparators are Ford and Heath-Brown, plus Bellotti / KLN;
- rk4/REVIEW_RK4_PHASE_I.md 51bf1199.

Sources read at source before this file (locations in N/V2_SOURCES.md 2b5d20b3):
- Turán's second main theorem, 4e form: Andersson thesis eq. (7);
- Pintz 2310.04544 (Turán 1954, Halász–Turán, Montgomery B(η) ≤ 2/(1 − η), Bourgain's 25/32);
- Pintz–Révész 2407.12746 (integrality);
- Ford 1910.08209 §1 (iii); Heath-Brown 1601.04493 (abstract only);
- Bellotti 2311.05136 and 2405.12545; KLN 2101.12263; MR 1501.04585 Lemmas 6–9; TTY 2501.16779.
Phase I inputs: rk4/M/MEMO.md 7d28c576 (Prop M-C, Thm M-X, OPEN 2); rk4/N/MEMO.md 848f5de4.

Labels as RULES. Notation: η := 1 − β for a zero ρ₀ = β₀ + iγ₀ near the 1-line (PLAN_II's σ = 1 − c/log log T means η ≍ 1/log log T),
and B(η) := A(1 − η) as in Pintz (N(1 − η, T) ≪ T^{B(η)η+o(1)}).

## 0. Classes (fixed now)

Two readings of PLAN_II's "power-sum choice over the heights νT"; both are registered.

- **(R1) Prime-phase power sums, frame (A).** W_{νT}(φ) for ν ∈ [M + 1, M + N]. The prime term at height νT is
  Σ_n b_n z_n^ν with z_n = n^{−iT} (|z_n| = 1). Turán's theorem then lower-bounds max_ν |prime term| for every phase pattern.
- **(R2) Zero-side power sums, frame (A) with one-sided compact windows.**
  - Test kernels h_ν(x) = x^ν e^{−(1+κ)x}/ν! · w(x/X), with w a fixed smooth cutoff on [0, 1], support [0, X] (X = 2L).
  - By the explicit formula, the zero side is Σ_ρ H_ν(ρ), with H_ν(ρ) ≈ (s₀ − ρ)^{−ν−1}, s₀ = 1 + κ + iγ₀, plus the pole term and an
    error. The error is controlled when X ≫ (ν + 1)/(1 + κ − β) (truncated Laplace transform).
  - The prime side is the polynomial S_ν(γ₀) := Σ_{n ≤ e^X} Λ(n)n^{−s₀}(log n)^ν w(log n/X)/ν!.
  - The companions are the zeros in the disc |s₀ − ρ| ≤ R.
  - Turán's second main theorem (CITED-READ, Andersson (7)): for |z₁| = max|z_k| and n terms,
    max_{m+1 ≤ ν ≤ m+n} |Σ z_k^ν| ≥ 1.007 (n/(4e(m+n)))^n |z₁|^ν.
- **Companion class (KT 0b).** The configurations consistent with what is proved:
  - FE quartets;
  - local count n(r, 1 + it) ≤ r(2 log T − 1) + 4 (Bellotti 2405.12545 Lemma 2.1, citing Thorner–Zaman, CITED-READ);
  - the explicit near-1-line density read at source.
  No other hypothesis. Conditional variants (isolation, rightmost) are labelled and fall under KT 6c.
- **The non-DMV ingredient.** Integer frequencies in the mean value / large-sieve step (MR Lemma 7; KLN Lemma 3.6). In Halász's
  duality step (Pintz §3), Σ_n n^{−w} over integers is bounded through ζ.

## 1. Hypotheses to close, and predictions (probabilities mine, registered now)

- **Q1 / P1: (R1) gains nothing.**
  - Turán's bound on prime-phase power sums is a LOWER bound on |prime term| at some height νT. That pushes W_{νT} DOWN, the
    certification-adverse direction. So (R1) can only help counterfeits.
  - Prediction: PROVED no-go. Every (R1) law is dominated by single-height laws (rk3/H ceiling), and the cone gain of M-N is not
    enlarged. P = 0.85.
- **Q2 / P2: the cost law (R2). This is M0 OPEN 2, quantified; it is the deciding test.**
  - The quantity: the guaranteed Turán factor F := (n/(4e(m+n)))^n with n ≥ #companions in the disc. At η₀ = c/log log T, take the
    admissible n = n(R) ≍ R·2 log T with R ≥ η₀ + κ.
  - Prediction: −log F = κ₁·η₀·log T·(1 + o(1)), i.e. a T^{κ₁(1−σ)} cost, with κ₁ ∈ [2, 60] at the best parameters (CERTIFIED at
    sample T).
  - The window needed: L_min ≥ c₃(m + n)/(η₀ + κ) ≍ log T at every fixed c.
    - Prediction: L_min/log T ∈ [0.05, 20] at T ∈ {10²⁰, 10¹⁰⁰, 10¹⁰⁰⁰} and c ∈ {0.5, 1, 2}. So window-scale (L ≍ log log T)
      Turán detection is impossible, consistent with Thm M-X (x₀ ≍ log T).
    - P = 0.85.
  - **What a SUCCESS would look like (the test is failable both ways).** A companion-robust window detector with
    L_min = o(log T) at η₀ = c/log log T, i.e. Turán's factor beaten at window scale. That would cancel Prop M-C's obstruction
    → CANDIDATE, STOP.
- **Q3 / P3: density output (R2 + MVT).**
  - The chain: zero ⇒ some ν with |S_ν| ≥ F·|z₁|^{ν+1} − (pole + truncation) ⇒ a large value of a length-e^X integer Dirichlet
    polynomial ⇒ MR Lemma 7 count.
  - Prediction: B_V2(η) ≥ 2 for every η ∈ (0, ¼]. The best parameters give B_V2(η) = 2 + c₂ with c₂ > 0 bounded below, without
    Turán's extra 1954 ideas. Hence weaker than:
    - Montgomery's 2/(1 − η) and Turán's 2 + η^{0.14} (Pintz §1, CITED-READ);
    - Heath-Brown/Ford's (1−σ)^{3/2} exponents wherever those are below 2(1−σ) (HB-transfer ≈ 6.52η^{3/2} beats 2η for η < 0.094;
      Ford's 58.05η^{3/2} for η < 0.0012);
    - Bellotti's log-free B ∈ [1.448, 14.16] (2405.12545 Table 2) in its range.
  - No STOP. P = 0.8. At σ = 1 − c/log log T, the density gives N ≤ exp(O(log T/log log T)): no local control of companions, so it
    cannot rescue M-C.
- **Registered expectation (lead's, adopted).**
  - Turán / Halász / Montgomery-type near-1-line density, no better than the best known.
  - No exclusion; KT13 binds.
  - Presumptive errors: an unconditional exclusion, a region beyond VK, or a density beyond the best known at that σ → STOP.
- **(Derived sign lost).** Turán detectors are linear in the zero set and carry no sign. (i) is avoided; (ii) does not arise. The
  pole term (s₀ − 1)^{−ν−1} is a nuisance, not the positivity. The 4b statement is to be given in the memo.

## 2. Deciding runs (registered)

- **D1 (CERTIFIED; P2).**
  - Grid: T ∈ {10²⁰, 10¹⁰⁰, 10¹⁰⁰⁰}, η₀ = c/log log T with c ∈ {0.5, 1, 2}, and parameters κ, R, m on a stated grid.
  - Compute in Arb: n(R) = ⌈R(2 log T − 1) + 4⌉ (the admissible companion bound); F; the far-zero tail with |z| ≤ q|z₁|; the pole
    term; the truncation length X needed. Record min −log F/(η₀ log T) (= κ₁) and L_min = X/2.
  - Report both against the predicted intervals.
- **D2 (COMPUTED exponents, exact algebra checked in Arb at sample η; P3).** B_V2(η) at η ∈ {0.005, 0.01, 0.05, 0.1, 0.2} from the
  explicit chain, against the comparators above.

## 3. Controls (failable)

- **C-T (transcription of Turán's theorem).**
  - Random configurations, n ≤ 8, |z₁| = 1 ≥ |z_k|, m ∈ {n, 2n}, b_k = 1: 10⁴ samples (COMPUTED). The 50 tightest are re-checked in
    Arb.
  - PASS iff no violation of Andersson (7).
  - Also report the empirical worst ratio. Predicted PASS, with worst ratio ≥ 10 (the theorem is not sharp for pure sums).
- **C-ζ (no phantom detection below 3·10¹²; CERTIFIED).**
  - Setting: T ∈ {10⁴, 10⁶}, s₀ = 1 + κ + iγ₀ at 20 sampled γ₀ per T, one hypothetical η₀ (0.1).
  - Compute exactly: S_ν^∞ := (−1)^{ν+1}(ζ′/ζ)^{(ν)}(s₀)/ν! for ν ≤ m + n, from acb_series ζ (no truncation).
  - Check: max_ν |S_ν^∞ + (s₀ − 1)^{−ν−1}| < F·(η₀ + κ)^{−ν−1} for every ν ∈ [m+1, m+n].
  - FAIL (phantom) if the Turán threshold for a nonexistent zero is reached. Predicted PASS, P = 0.85.
- **C-DH (refusal named).**
  - The Turán step is generic and holds for DH: power sums need no Euler product.
  - The chain refuses DH at the MVT coefficient input: Λ_DH not supported on prime powers and not bounded by Λ (Phase I C1, 37
    violations, re-certified for n ≤ 100). DH's growth (abscissa of −f′/f beyond 1) is named.
  - FAIL if DH satisfies every input of the chain (the chain would then bound DH's strip count, which is ≫ T, CITED-SECOND).
- **C-reg.** n(r, 1 + it) at a sample point against N(T) bookkeeping: report r(2 log T − 1) + 4 against HSW's N(T) (CITED-RECORD
  rk2/A) as a consistency check only.

## 4. Stop rules and budget

- Order: P1 (proof), then D1 and D2 with C-T, C-ζ, C-DH, then the memo. A success in P2's sense, or B_V2 below the best known at
  some η → STOP, report, claim nothing.
- Budget: ≤ 1 CPU-h, ≤ 4 workers, BLAS threads 1, disk < 50 MB. No git, no Lean, no subagents. Writes only in rk4/N/V2/.
- Report once (≤ 12 lines) with memo md5.

## 5. What falsifies the registered expectation

- L_min = o(log T) at η₀ = c/log log T (a window-scale companion-robust detector) → CANDIDATE.
- B_V2(η) < min(best known) at some η → presumptive error, STOP.
- C-T violation (a transcription error), or C-ζ phantom detection.

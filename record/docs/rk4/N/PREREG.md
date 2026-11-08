# RK-4 track N: pre-registration (non-majorant detectors: counting / averaged / large-value detectors paired with RK window positivity)

Agent N, 2026-11-07, written 10:09 local, BEFORE any proof write-up or deciding computation. Never edited after its md5 is sent;
amendments go in PREREG_AMEND.md. conjecture1_proved = False. Nothing here is progress on RH.

Binding: rk4/RULES.md 98de8c73; rk4/PLAN.md v1.1 0b7f782a (KT-RK4 DRAFT §4: KT-RK3 v1.1 items 0-7 + 0a, 4a, 4b, 5a, 5b, 6a);
N/PREREG_LEAD.md 46a11e2a and N/PREREG_LEAD_AMEND.md 56783fc5 (not edited); CORE.md 066f9c35 (v18.4); KT_INDEX.md 9859ad51.
Read so far (to design this file only): rk3/S/MEMO.md 56bca47c (Theorem B0, §6 OPEN); rk3/H/MEMO.md 59543d19 (§1, Theorem C_T,
Theorem O_T, §6 E1/E2/E_T); rk2/A/MEMO.md f90f81c4 (§1-2, Theorem C); lv1/L0/baseline.md dd260879; lv1/gates/gate0.md 24b6058f;
dq1/W1/W1C_memo.md c810a8ca (Theorem A, A' statement §0 items 1-2 and §2.3); TTY 2501.16779 Theorem 31 (lv1/L0/papers, :924-935);
BDV (wall9/P/out/refs/BDV.txt :20-67); rk4/REVIEW_RK4_PLAN_KT.md (N track note).

Labels as RULES: PROVED / CITED-READ / CITED-RECORD / COMPUTED / CERTIFIED / FROM MEMORY (never load-bearing).
Frame (PLAN 0a): everything in this track is in frame (A), the window frame (compact φ, the height-t form W_t(φ) = Q(φe^{it·}) of
rk3/H §1), unless a line says otherwise. No σ > 1 kernel (frame B) is used.

## 0. Objects (fixed now)

- W_t(φ) := Q(φe^{it·}) for φ ∈ BV, supp φ ⊂ [−L, L] (rk3/H §1, Lemma H1).
  - Zero side (Weil explicit formula, CITED-RECORD Y1 (C2) / rk3/H :89): W_t(φ) = Σ_ρ m_ρ ĥ_{t,φ}(ρ).
  - Prime side: W_t(φ) = POLE_t(φ) + ARCH_t(φ) − D_φ(t), with D_φ(t) := ⟨P^{c_t}φ, φ⟩, c_t(n) = Λ(n)n^{−it}. D_φ is a Dirichlet
    polynomial in t of length N = e^{2L} with coefficients built from Λ(n)n^{−1/2}C_φ(log n).
- Zero classes. Z_{A'}(η): zeros ρ₀ = ½ + η + iγ₀ satisfying W1C Theorem A' (other off-line zeros have displacement ≤ η, height
  distance ≥ 1, S_far ≤ budget). Z_all(σ): all zeros with β ≥ σ.
- Detector families (the "non-majorant" families outside rk3/S's 𝒟_0):
  - 𝒟_lin: nonnegative linear combinations of window forms over a FAMILY of heights / test functions: Σ_j w_j W_{t_j}(φ_j), or
    ∫ W_t(φ) dμ(t) with μ ≥ 0 (averaged / mollified positivity over heights).
  - 𝒟_LV(L): large-value counting. A zero in a stated class forces |D_φ(γ₀)| ≥ V(L, T) (detection via W1C A'), and the class is
    counted by #{1-separated t ∈ [T, 2T] : |D_φ(t)| ≥ V}, bounded through mean values of powers D_φ^k with coefficient-size inputs
    only (|c(n)| ≤ Λ(n) on prime powers), i.e. TTY Theorem 31 / [IK04 Thm 9.4] (CITED-READ via TTY :924-935).
    - Sub-family polylog: L = L_det(η, T) + O(1), N = (log T)^{O(1)}.
    - Sub-family long: L = θ log T, 0 < θ ≤ ½ (N = T^{2θ}).
  - Pairing: Theorem C_T (rk3/H) at L ≤ L_cert used as an extra hypothesis in either family.
  - 𝒟_cond (a conductor family for real zeros of L(s, χ_D)): a remark only, OPEN unless a source is read at source.

## 1. Hypotheses to close, and predictions (probabilities are mine, registered now)

- **P1 (𝒟_lin is dominated / blind).**
  - P1a: for every compactly supported BV φ and every zero ρ in the open strip, ∫_ℝ ĥ_{t,φ}(ρ) dt = 2π‖φ‖² (independent of Re ρ).
    So Lebesgue-averaged window positivity sees N(T) only, never β. P = 0.9.
  - P1b: a 𝒟_lin certificate Σ w_j W_{t_j}(φ_j) < 0 forces some single-height W_{t_j}(φ_j) < 0; hence 𝒟_lin fires only where a
    single-height detector fires (no gain over rk3/H's race). P = 0.97.
- **P2 (pairing is redundant).** Adding Theorem C_T to any 𝒟_LV argument changes no count: C_T's content is the trivial coefficient
  bound at L ≤ L_cert < L_det, and detection lives at L ≥ L_det. P = 0.9.
- **P3 (polylog law; the H baseline upgraded).** 𝒟_LV(polylog) with TTY Theorem 31 CITED-READ gives
  #(Z_{A'}(η) ∩ [T, 2T]) ≤ T^{1−η+o(1)} = T^{3/2−σ+o(1)}, improving H's proved T^{1−η/2+o(1)} (Theorem E_T) to H's MVT route, and it
  is WEAKER than Ingham at every σ ∈ (½, 1). P = 0.85.
  - P3-cap: at polylog N, no argument using only moments of order k ≤ log T/log N with diagonal bound k!(Σ|a|²)^k beats
    T^{1−η+o(1)}; the loss is the Gaussian k! ≈ T^{η}. P = 0.8.
- **P4 (Z_all).** No 𝒟_LV argument yields an unconditional count of Z_all at any L: detection is proved only under (Iso)/A'
  (W1C-B2 cluster law is SKETCH). So 𝒟_LV gives no unconditional zero-density statement at all. P = 0.85.
- **P5 (long windows; the positive-mindset attempt; LAST, see §3).** 𝒟_LV(long) under A' gives
  #(Z_{A'}(η) ∩ [T, 2T]) ≤ T^{2(1−σ)}(log T)^{O(1)} (density-hypothesis exponent for this restricted class), best at θ = ½. P = 0.6.
  - **Decision rule (binding).** Compare at source with: TTY Table 2 / Guth–Maynard for N(σ, T); and, for restricted classes,
    Maynard–Pratt 2206.11729 Corollary 5 (half-isolated zeros, T^{2(1−σ)+o(1)}) and Theorem 1 (Hypothesis F). If the derived
    restricted-class bound is not implied by a result read at source, it is a CANDIDATE under PREREG_LEAD: I STOP that line, report
    to the lead, and claim nothing. P(CANDIDATE triggered | P5 holds) = 0.5.
- **Registered expectation (lead's, adopted).** Zero-density statements of Ingham type or weaker for any unconditional class; no
  exclusion anywhere (KT13, (W)). A density-form result never supplies the step from density zero to empty.
- **(Derived sign lost).** Counting detectors carry no sign: clause (i) is avoided (no multiplicative weights). Clause (ii): the
  pole is negligible at height t (rk3/H Lemma H2); the operative obstructions are (W), KT13 and KT29, not (ii). To be confirmed
  in the memo (4b: the j = 0 term does not occur in frame (A) at height t).

## 2. Controls (failable; registered now)

- **V1 (identity P1a, CERTIFIED).** Arb quadrature of ∫ φ̂(w − iη)·conj φ̂(w + iη) dw against 2π‖φ‖² for φ = sinh(ηx)1_{[−2,2]},
  η = 0.3 (and one cosh case). PASS iff relative difference ≤ 1e−8 with certified enclosure. Predicted PASS.
- **C1 (DH refused at the Euler-product input, CERTIFIED).** For the Davenport–Heilbronn f (rk3/H FC-1 definition, CITED-RECORD
  wall2/H/harness.py :243-250), the −f′/f coefficients c_DH(n), n ≤ 100: at least one n with c_DH(n) ≠ 0 not a prime power, or
  |c_DH(n)| > Λ(n). FAIL if none. Predicted PASS (rk3/H found 37).
- **C2 (DH counted, not excluded; CERTIFIED from the 1148 certified boxes, external/berzai_dh/certs/arb_all_above2000.jsonl).**
  - Every certified DH zero fails at least one named hypothesis of every counting chain here (the coefficient input for all; A'
    for every zero having a certified zero strictly to its right). Certify from the box σ-intervals that at most ONE certified
    DH zero (the rightmost) can satisfy A''s displacement clause, and compute its S_far over the other certified boxes in Arb.
  - FAIL if a certified DH zero satisfies every hypothesis of a chain whose bound is < 1 (the chain would exclude it).
  - Predicted PASS.
- **C3 (ζ: no phantom counts below 3·10¹²; CERTIFIED at the extreme samples, COMPUTED on the grid).** At T ∈ {10⁴, 10⁶},
  η ∈ {0.3, 0.4, 0.5}, for both the polylog window L_det(η, T) and (if P5 is reached) the long window L = ½ log T: sample t on a
  grid in [T, T + 50] (step ≤ 0.05), evaluate D_φ(t) (float with an explicit rounding bound), and Arb-certify the 3 largest:
  D_φ(t) < V_det(t), the value a detected zero would force. FAIL (phantom count) if any certified sample reaches V_det.
  Predicted PASS with ratio max D_φ / V_det ≤ 0.1. P = 0.85.
- **C4 (regression, CERTIFIED).** Recompute Λ̄(2) = 9.565463 (rk3/H Lemma H4 table) with a copy of h0_lib.py (unedited) or an
  independent Schur evaluation. PASS iff it agrees to the printed digits.
- **Calibration (KT 5, 5a, 5b).** Closure rule (i)-(v) by hypotheses; the DMV step (KT13 + amendment item 2): name where the step
  from density zero to empty fails for DMV-type systems (prediction: no step is made; the counting itself uses integer
  frequencies in the mean-value theorem, an ingredient DMV systems lack in general).

## 3. Order and stop rules

1. Part I: P1, P2, P3, P4, then V1, C1, C2, C3 (polylog), C4.
2. Part II: P5 and C3 (long). If P5's decision rule gives CANDIDATE: STOP that line, report to the lead, claim nothing, and
   label it CANDIDATE in the memo.
3. Any result at or beyond the best known density for Z_all, or any exclusion: STOP, report, claim nothing.
4. Budget: ≤ 2 CPU-h, ≤ 4 workers, BLAS threads 1, disk < 50 MB, floor 40 GB. No git, no Lean, no subagents. Writes only in
   rk4/N/.

## 4. What falsifies the registered expectation

- An unconditional count of Z_all(σ) with exponent below Ingham's 3(1−σ)/(2−σ) at some σ (→ CANDIDATE, STOP).
- A 𝒟_lin certificate negative while every single-height form in it is ≥ 0 (contradicts P1b, i.e. an algebra error).
- V1 FAIL (P1a false), C1/C2 FAIL (DH not refused / excluded), C3 FAIL (phantom count below 3·10¹²).

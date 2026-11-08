# RK-3 track H0 (theory): PREREG (agent H0, 2026-11-06). Written BEFORE any proof write-up, source reading, or deciding computation.

Binding: rk3/RULES.md; rk3/PLAN.md §4 (KT-RK3 DRAFT); H/PREREG_LEAD.md dedab6e6 (not edited). Inputs read before this file:
rk3/SYNTHESIS_RK.md; rk2/A/MEMO.md 8195263e (Theorems C, D, D′, G, O, O′); dq1/W1/W1C_memo.md + dq1/REVIEW_W1C.md (Theorem A,
valid form ηL ≥ max{2, ½ log(4.7 log(γ₀/2π) + 33.1)}, Prop 2.1, A′, density step 2.2); dq1/Y1/memo.md §2 (C1)–(C9); lv1/PLAN.md;
lv1/L0/baseline.md §1–§3 (GM, TTY, MP as read on record); CORE.md 066f9c35 (:38–54 closure rule; :60–64 AH, Two scales; :73
(Precision); :99–103 (Phase), (Reach); :104–127 (Derived sign lost)). Read-only reuse planned: rk2/A/a0_lib.py 1c86f91a (Schur
bound Λ̄(L), prime-power sieve), copied into H/ with attribution, never edited in place. conjecture1_proved = False.

## 0. Objects and conventions (fixed now)

- Weil form (Y1 (C2) normalisation). ĝ(z) = ∫g(u)e^{−izu}du; ĥ(z) = ĝ(z)·conj ĝ(z̄); ‖g‖² = ∫|g|² = (1/2π)∫|ĝ|²;
  Q(g) = ĥ(i/2) + ĥ(−i/2) + (1/2π)∫|ĝ(t)|²Ω(t)dt − ⟨P g, g⟩, Ω(t) = Re ψ(¼ + it/2) − log π,
  P = Σ_n Λ(n)n^{−1/2}(τ_{log n} + τ_{−log n}), (τ_a g)(x) = g(x − a).
- Height localisation. g = φ·e^{iT·} with φ ∈ BV(ℝ), supp φ ⊂ [−L, L] (jumps at ±L allowed). Then ĝ(z) = φ̂(z − T) and
  W_T(φ) := Q(φe^{iT·}). [Remark registered now: on all of L²[−L, L] the map φ ↦ φe^{iT·} is unitary onto L²[−L, L], so
  "W_T ≥ 0 on L²[−L, L]" is T-independent (= Q ≥ 0 on V_L). The height enters only through a spectral-localisation class.]
- Localisation class S_L(κ) := {φ ∈ BV, supp ⊂ [−L, L], Var(φ) ≤ κ‖φ‖} (Var counts the end jumps). Main tables at κ = 4; the
  law is stated for general κ. (W1C's sinh(ηx) detector and the cosh(ηx) witness lie in S_L(4) for ηL ≥ 2, η ≤ ½: to be checked.)
- Phase-pattern class C_T := {c : supported on prime powers, |c(n)| ≤ Λ(n)} and its multiplicative sub-class
  C_T^× := {c(p^k) = log p·e^{−ikθ_p}, θ_p ∈ ℝ arbitrary}. Form: R^{(T)}_c(φ) := POLE_T(φ) + (1/2π)∫|φ̂(u)|²Ω(T + u)du − ⟨P^c φ, φ⟩,
  P^c := Σ_n n^{−1/2}(c(n)τ_{log n} + conj c(n)·τ_{−log n}), POLE_T(φ) := 2 Re[φ̂(i/2 − T)·conj φ̂(−i/2 − T)].
  ζ at height T is the member c_T(n) = Λ(n)n^{−iT} ∈ C_T^× (θ_p = T log p): W_T = R^{(T)}_{c_T} (to be PROVED, one line).
  Ceiling members: ALIGNED c ≡ Λ (θ ≡ 0) and LIOUVILLE c(p^k) = (−1)^kΛ(p^k) (θ ≡ π); both lie in C_T^×.

## 1. Statements I will try to prove (fixed now; constants are predictions)

H-C (certification law, H0(a)). For T ≥ T₀ (T₀ ≤ 10³), every c ∈ C_T, every complex φ ∈ S_L(κ), every L on the grid L_i = i/64 ≤ 8:
  R^{(T)}_c(φ) ≥ [log(T/2π) − Λ̄(L) − E_κ(T, L)]‖φ‖²,
  with Λ̄(L) ≥ λ_max(P^ζ_L) (RK-2's Schur weight cosh(v/2), recomputed here in Arb), and an explicit E_κ ≥ 0 collecting:
  the spectral tail (|φ̂(u)| ≤ Var φ/|u| below u = −U), the Binet bound for Ω (W1C Lemma 3.2), and the height-T pole
  (|POLE_T| ≤ 2e^L(Var φ + (L/2)^{1/2}‖φ‖)²/T²). Inputs about ζ: only |c_T(n)| = Λ(n) and Ω increasing in |t| (no phase information).
  L_cert(T) := max{L_i : Λ̄(L_i) + E_κ(T, L_i) ≤ log(T/2π)}. Predictions:
  - E_κ(T, L) ≤ 0.02 for T ≥ 10⁶, κ = 4, L ≤ 8; L_cert(T) nondecreasing in T.
  - L_cert(3·10¹²) ∈ [3.0, 3.15]; L_cert(10²⁰) ∈ [3.5, 3.75]; L_cert ≤ 1.5 for T ≤ 1.8·10³.
  - c_cert := log log(T/2π) − L_cert(T) ∈ [0.0, 0.35] for log(T/2π) ∈ [10, Λ̄(8)]; asymptote c_cert → 0 (Λ̄/e^L → 1).
  - So L_cert(T) = log log T − O(1) with leading coefficient 1, and NO pole penalty (contrast RK-2's c_cert = log 3).

H-O (class ceiling, H0(b); early stop (a), first half). With φ = cosh(ηv)1_{[−L,L]} (aligned member) and sinh(ηv)1_{[−L,L]}
  (Liouville member), η optimised on a grid, an Arb lower bound ρ(L) ≤ ⟨P^c φ, φ⟩/‖φ‖² and an explicit upper bound for the height-T
  archimedean and pole terms give: the member is NEGATIVE at φ ∈ S_L(κ) whenever ρ(L) > log(T/2π) + E⁺(T, L). Hence no law valid on all
  of C_T^× (a fortiori on C_T) certifies S_L(κ) at height T beyond L_ceil(T) := min{L_i : ρ(L_i) > log(T/2π) + E⁺}.
  Predictions: ρ(L)/e^L ∈ [0.75, 1.05] on L ∈ [3, 8]; c_O := L_ceil(T) − log log(T/2π) ∈ [−0.1, 0.35];
  FC-4 (below) passes, i.e. L_cert ≤ L_ceil everywhere, with L_ceil − L_cert ∈ [0, 0.5].
  Corollary O′_T (to be PROVED): positivity of W_T on S_{L′}(κ) with L′ > L_ceil(T) forces ζ's phases at T to be non-aligned on prime
  powers n ≤ e^{2L′} ≈ (log T)² in a stated quantitative sense; RH implies it (W_T ≥ 0 for every L under RH).

H-R (realisability, H0(c); the DECISIVE question). Using quantitative Dirichlet/Kronecker read at source:
  y_real(T) (largest y such that the aligned and Liouville patterns on all primes p ≤ y, to accuracy δ, are realised at some height
  t with log t ≤ (1 + ε)log T) satisfies y_real ≍_{ε,δ} log T·log log T; the ceiling needs y_ceil(T) = e^{2L_ceil(T)} ≍ (log T)².
  Prediction: y_real/y_ceil → 0 (gap of order log T/log log T in y, ≈ ½ log log T in L), the SAME shape as RK-2 (CRT ≈ log|D| vs
  Ankeny (log|D|)²). Non-alignment at y_ceil is implied by RH and is NOT supplied by any unconditional named theorem I can find:
  Vinogradov–Korobov cancellation is nontrivial only for log y ≫ (log T)^{2/3} (the "VK gap" [y_ceil, exp((log T)^{2/3})]).
  Ω-results (Montgomery, Soundararajan resonance) realise prime-sum sizes ≍ √(log T·polyloglog), below the ceiling's ≍ log T.

H-G (race, H0(d)). With W1C Theorem A (valid 4.7/33.1) and, more strongly, ANY a in W1C's (∗) with the Ξ̄ of W1C Lemma 3.3, I will
  prove e^{2ηL_det} ≥ 2 log(T/2π) + 12, hence for every η ∈ (0, ½] and every T in the law's range:
  L_det(η, T) − L_cert(T) ≥ c₀ > 0 and L_det(η, T) − L_ceil(T) ≥ c₁ > 0.
  Predictions: c₀ ∈ [0.55, 1.2] (Ξ̄-law; worst at η = ½), c₀ ∈ [1.3, 2.6] against the closed form 4.7/33.1; c₁ ∈ [0.25, 0.9].
  Leading terms: L_cert, L_ceil ~ log log T (coefficient 1); L_det ~ (2η)^{−1} log log T. Equal leading terms only at η = ½ (the 1-line,
  already zero-free), where the gap → log(c_det c_cert) = log 2 (Ξ̄-law) or log 4.7 (closed form). For fixed η < ½ the gap grows like
  ((2η)^{−1} − 1)log log T. NO OVERLAP predicted; a single-height window law then excludes NOTHING, not even ζ(1 + iT) ≠ 0
  (the classical region needs coupling of heights 0, T, 2T, which C_T discards).

H-E (almost all T, H0(e)). Bad set B_L(T) := {t ∈ [T, 2T] : 2Re Σ_{n≤e^{2L}}Λ(n)n^{−1/2−it} > Ω(t) − m}. Via the 2k-th moment
  (mean-value theorem) with k ≈ log T/(2L): |B_L(T)| ≤ T^{1−η+o(1)} at L = L_det(η, T). Off B_L + [−U, U], A′-isolated off-line zeros
  (W1C A′ hypotheses at the zero) of displacement ≥ η are excluded. Consequence predicted: N_iso(σ, [T, 2T]) ≤ T^{3/2−σ+o(1)},
  σ = ½ + η. Prediction: this is WEAKER than Ingham's 3(1−σ)/(2−σ) on all of (½, 1) (difference σ(σ − ½)/(2 − σ) in the exponent),
  hence weaker than Huxley/Guth–Maynard; replacing the MVT by Guth–Maynard does not help in this τ → ∞ (polylog-length) regime
  because the k-fold power's coefficients carry k! ≈ T^{η} (Gaussian moments). Any outcome BETTER than the best known A(σ) at some σ is a
  PRESUMPTIVE ERROR: STOP, report, claim nothing.

## 2. Tests and controls (failable; what would falsify)

D-1 (decisive, failable by success). Overlap: does some (η, T) in range have L_det(η, T) ≤ L_cert(T) (or ≤ any law in the class
   𝓛_T(κ) below)? SUCCESS = overlap = an exclusion = PRESUMPTIVE ERROR (STOP). Predicted: NO overlap, margin c₀ as above.
D-2 (decisive for the ζ-specific route, H-R). Is there a CITED-READ unconditional theorem, non-circular per KT (3a), giving
   non-alignment of ζ's phases on n ≤ y_ceil(T) (or at y_det(T) = e^{2L_det}) for every T ≥ T₀? PASS (a breach-capable input exists)
   vs FAIL. Predicted FAIL. A PASS at y_det would be a zero-free strip: PRESUMPTIVE ERROR.
FC-1 (DH, structural; lead 6′(b)). Davenport–Heilbronn's −F′/F coefficients lie outside C_T (Arb: some n ≤ 100 with c_DH(n) ≠ 0 not a
   prime power, or |c_DH(n)| > Λ(n)). PASS = a violation found (the law refuses DH at the Euler-product input). FAIL = DH ∈ C_T.
FC-2 (DH margin; lead 6′(b)). For every certified DH zero in external/berzai_dh/certs/arb_all_above2000.jsonl (1148 rows) and the low
   zero 0.808517 + 85.699348i: L_cert(t) < L_det^{DH}(η, t), with L_det^{DH} an Arb LOWER bound of W1C's (∗) law transported to DH
   (DH's own Γ_ℝ(s+1), conductor 5, Arb Ξ_DH at a ≥ a₀ where all DH zeros lie left). FAIL if any row has L_cert(t) ≥ that bound.
   Predicted PASS with margin ≥ 1.5 in L at every row. (Weak: DH violates (Iso), so L_det^{DH} is a formula value, as RK-2 FC3.)
FC-3 (Y1 height-0 rungs; lead). Where the classes overlap (low T, where E_κ is not small and the localised class is not separated from
   height 0), L_cert(T) ≤ 1.495 (Y1's zero-free full-class rung): predicted for all T ≤ 1.8·10³. For larger T, L_cert(T) > 1.495 on the
   LOCALISED class is predicted and is not a contradiction (S_L(κ) excludes low-frequency mass, where Ω < 0). Registered as weak.
FC-4 (ceiling vs law; failable by a bug). L_cert(T) ≤ L_ceil(T) at every grid T (Λ̄ ≥ ρ). FAIL = a law value above a certified
   indefinite member. Predicted PASS.
FC-ζ (direct; failable). Arb brackets of W_T(φ)/‖φ‖² for ζ's true phases at T ∈ {10⁴, 10⁸, 3·10¹², 10²⁰}, φ ∈ {cosh, sinh}(ηv) with
   η ∈ {0.25, 0.5}, L ∈ {L_cert(T), L_ceil(T) + ¼, L_ceil(T) + ½}:
   (i) every bracket's lower end ≥ the H-C floor where L = L_cert (FAIL = law unsound);
   (ii) ζ's values stay ≥ 0.4·log(T/2π) at every cell, while the aligned/Liouville member at the same (T, L, φ) is negative for
   L > L_ceil (FAIL of the ζ half below 3·10¹² would contradict the record (Reach): STOP).

## 3. Sub-classes I intend to close (hypotheses fixed now)

𝓛_T(κ): every law that asserts R^{(T)}_c(φ) ≥ 0 on S_L(κ) using only hypotheses true for EVERY c ∈ C_T^× (multiplicative unimodular
phase patterns on prime powers, ζ's archimedean factor at height T, ζ's pole). Claim to close: no law in 𝓛_T(κ) certifies beyond
L_ceil(T) (H-O), and L_ceil(T) < L_det(η, T) for every η ∈ (0, ½] in the range (H-G), so no law in 𝓛_T(κ) excludes any zero through
W1C detection. NOT claimed closed: multi-height laws (coupling c_T, c_{2T}, c_0, e.g. 3-4-1), laws using ζ-specific phase information
at T (the ζ-specific route of H-R, decided by D-2), and sharper detectors than W1C's (∗) (OPEN, as in RK-2 §11.1).

## 4. Registered expectation (mine; HEURISTIC)

The single-height window method is capped by the class ceiling at e^L ≈ log T and EXCLUDES NOTHING (below the classical region);
the almost-all-T form reproduces a density weaker than Ingham. Beating the ceiling for ζ needs non-alignment of p^{iT} on p ≲ (log T)²,
implied by RH, unproved unconditionally (VK gap), and not realisable by Kronecker below heights exp(c(log T)²/log log T). The
"Two scales" face is not escaped: height and phases are tied by Kronecker's rate. (Derived sign lost): (i) avoided (no multiplicative
weight form); the sign comes from the archimedean completion at height T, the pole is negligible there, and the primes consume the
sign (they never supply it), so the construction is not a prime-derived sign and does not refute the pattern.

## 5. Budget

Under 1 CPU-h predicted (Λ̄ recompute ~1 min; ρ(L) sums ≤ ~3·10⁶ Arb terms; FC-2 1149 rows; FC-ζ 96 cells), ≤ 4 workers,
outputs ≤ 2 MB. Sources (alphaXiv/arXiv) read after this file is hashed; reading decides nothing by itself.

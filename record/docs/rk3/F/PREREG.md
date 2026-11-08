# RK-3 track F: PREREG (function-field positive control). Written before any proof write-up, source read or deciding run.

Agent F, 2026-11-06. Binding: rk3/RULES.md; rk3/PLAN.md c3709403 (KT-RK3 §4 IN FORCE); F/PREREG_LEAD.md 81a8fd82 (unedited).
Inputs read so far (planning only): rk2/A/MEMO.md 8195263e (Theorems C, O, Cor. O′); rk3/H/MEMO.md aaec161f; orth2/tensor/MEMO.md
f63c874a; ff1/C/harness.md (FF fake, G2F3); memory notes on q2_funcfield and FF-1. conjecture1_proved = False. This track is
CALIBRATION: nothing it finds is progress on RH or an exclusion for ζ.

## 0. Objects (fixed now)

- C a smooth projective geometrically irreducible curve over F_q of genus g; λ := log q; Z(C, u) = P(u)/((1 − u)(1 − qu)),
  P(u) = Π_{j=1}^{2g}(1 − α_j u) ∈ ℤ[u]; N_m = q^m + 1 − Σ_j α_j^m; a_m := N_m − q^m − 1. Normalised roots w_j := α_j/√q (the FE
  makes {w_j} closed under w ↦ 1/w and under conjugation). S_0 := 2g, S_m := Σ_j w_j^m = −a_m q^{−m/2} (m ≥ 1), S_{−m} := S_m.
- Position-space window form, by its PRIME SIDE (a definition, no RH): for g ∈ L²[−L, L], h(a) := ∫ g(v + a) conj g(v) dv,
  R_C(g) := POLE(g) + ℓ_C‖g‖² − λ Σ_{m≠0} N_{|m|} q^{−|m|/2} h(mλ), POLE(g) := Σ_{k∈ℤ}[ĥ(i/2 + 2πk/λ) + ĥ(−i/2 + 2πk/λ)],
  ℓ_C := (2g − 2)λ (log of q^{2g−2}: the second scale = genus, analogue of ℓ = log|D|).
- The same formula with any sequence b_m ≥ 0 in place of N_m defines R_b ("pattern" forms, as RK-2's class C).
- Classes (sub-classes I intend to close or separate; hypotheses fixed now):
  - 𝓒_q(g) (double-cover class, analogue of RK-2's C): 0 ≤ b_m ≤ 2(q^m + 1) for every m ≥ 1, conductor term ℓ_C(g).
    Every double cover C → ℙ¹ (in particular every hyperelliptic curve) lies in it.
  - 𝓗_q(g) (termwise Hasse–Weil class): b ∈ 𝓒_q(g) and |b_m − q^m − 1| ≤ 2g q^{m/2} for every m ≥ 1.
  - 𝒲_q(g) (Weil class): b_m = q^m + 1 − Σ_j α_j^m for 2g numbers α_j with the FE and |α_j| = √q.
- Window ↔ matrix size: M(L) := ⌈2L/λ⌉ (half-open convention fixed in the memo).

## 1. Planned statements (to be PROVED in the memo; listed so that nothing is fitted afterwards)

- F-1 (explicit formula + Toeplitz reduction). For any rational Z with the FE (RH not used): R_C(g) = λ Σ_m S_{|m|} h(mλ), and
  R_C on L²[−L, L] is unitarily equivalent to λ·T_{M(L)} fibred over v₀ ∈ [0, λ) (fibre size M or M − 1), T_M := (S_{|r−s|})_{r,s<M}.
  Hence inf R_C/‖g‖² = λ·λ_min(T_{M(L)}). Zero side: R_C(g) = Σ over all zeros (with period copies) of ĥ(z_ρ), for g ∈ C_c^∞.
- F-2 (window law from Weil's RH). For every curve and every L: R_C ≥ 0 on L²[−L, L]. Margin λ·λ_min(T_M) with T_M = V_M*V_M
  (V Vandermonde in w_j): > 0 for M ≤ d (d = number of distinct w_j), = 0 for M > d. The only input beyond F-1 is |w_j| = 1.
- F-3 (class law = class ceiling, exact). For 𝓒_q(g): R_b ≥ λ(2g − λ_max(N_M))‖g‖² on L²[−L, L], M = M(L), N_M := Toeplitz with zero
  diagonal and entries ν_k := q^{k/2} + q^{−k/2}; the all-split member b_m = 2(q^m + 1) attains it. So L_cert = L_ceil for the
  class: M*(g) := max{M : λ_max(N_M) ≤ 2g}. (Pole cancels exactly against ℙ¹'s prime term: no pole penalty.)
- F-4 (termwise Hasse–Weil does not remove the ceiling). 𝓗_q(g) has a finite ceiling M*_HW(g) (Perron bound with entries
  min(2g, ν_k)), for every g ≥ 1.
- F-5 (Cor. O′ analogue, automatic). For a hyperelliptic C: y² = f, q odd, deg f ∈ {2g+1, 2g+2}: Weil ⇒ a split place of degree
  dividing m for the least m with q^{m/2} > 2g + 1 (FF Ankeny, unconditional). Positivity beyond the class ceiling for a curve whose
  small places are all inert/ramified is therefore never needed as an extra input.
- F-6 (realisability, CRT in F_q[T]). Every pattern on places of degree ≤ d is realised by a squarefree f of degree ≍ q^d, i.e.
  y_real ≍ genus, against y_ceil = q^{M*} ≍ genus² (window prime range) and Weil's y_split ≤ q(2g+1)².

## 2. Predictions (failable) and falsifiers

- P1 (F-1 check, COMPUTED). Prime side and zero side of R_C agree (≤ 1e−10 relative) on ≥ 3 curves and 2 smooth/BV test functions;
  λ·λ_min(T_M) agrees with a discretised L² minimisation. Falsifier: disagreement ⇒ derivation error, STOP and fix.
- P2 (genuine curves, CERTIFIED). On every curve run (elliptic over F_3, F_5, F_7; hyperelliptic genus 2 to ≥ 20 over F_3, F_5, F_7
  from PARI hyperellcharpoly; ff1's G2F5, G2F3): RH EXACT (real Weil polynomial, Sturm) and λ_min(T_M) certified > 0 for all M ≤ d;
  never certified < 0 at any M ≤ 60. Falsifier: any certified negative value for a curve (a bug; Weil is a theorem).
- P3 (class ceiling). M*(g) = 1 + 2 log_q(2g(1 − 1/q)) up to ±2, i.e. e^{L_ceil} ≈ 2g√q(1 − 1/q) (λ_max(N_M) ≈ q^{(M−1)/2}/(1 − 1/q)).
  Certified windows of genuine curves (M up to d ≈ 2g) exceed M*(g) for every g ≥ 3 tested; predicted ratio d/M* grows like
  g/log g. Falsifier: M* outside the band; or no genuine curve with certified margin beyond M*.
- P4 (termwise HW). M*(g) ≤ M*_HW(g) ≤ M*(g) + 2 for all g tested. Falsifier: no ceiling (impossible by F-4) or gap > 2.
- P5 (FF Ankeny, weak: a theorem checked). Least split-place degree within the F-5 bound on every hyperelliptic curve run.
- P6 (counterfeits; the failing control, lead's item). Each counterfeit has the FE, integer P, and a reciprocal root off |u| = q^{−1/2}.
  - (a) ff1's FF fake (q = 3, P = 1 − 2u + 9u² − 6u³ + 9u⁴): |α|² ≠ 3 certified; first M with λ_min(T_M) certified < 0 is M = 3.
    Disclosed in advance: it is NOT in 𝓒_3(2) (N_2 = 24 > 20), so it is also refused by the trivial bound; hence (b).
  - (b) An in-class counterfeit exists (integer P, q ∈ {3,5,7}, genus 2–4, 0 ≤ N_m ≤ 2(q^m+1) for all m, place counts ≥ 0): predicted
    YES. For it: the class law certifies it for M ≤ M* (theorem, checked), and λ_min(T_M) < 0 is certified at some M. The refusal
    is at F-2's step |w_j| = 1 and nowhere earlier.
  - (c) A counterfeit with |a_m| ≤ 2g q^{m/2} for all m < M₀ and λ_min(T_{M₀}) certified < 0 exists (search as in (b)): predicted
    YES. This shows the window uses the spectral statement, not window-scale (short-sum) bounds.
  - Falsifiers: a counterfeit certified PSD at every M ≤ 60 (would contradict "positivity at all L ⇔ RH"; must not happen); a
    counterfeit refused by F-3 when it lies in 𝓒_q(g) (would mean the class law is wrong).
- P7 (verdict, registered). Positive control PASSES: FF windows are certified unconditionally at every L, the class ceiling of
  RK-2 type exists in FF and is removed exactly by |w_j| = 1 (Weil), and the input that does it has no Spec ℤ analogue in the record
  (rationality / finitely many eigenvalues, orth2/tensor N2). Gate for ζ: NO (calibration only). Falsifier: any genuine curve
  whose window positivity needs more than Weil's RH, or a counterfeit that the Weil step fails to refuse.

## 3. Failing control named

The counterfeits of P6, refused at F-2's hypothesis |w_j| = 1 (certified |α|² ≠ q) and detected by a certified negative λ_min(T_M).
A test every object answers the same way decides nothing: the class law F-3 answers the same on a curve and an in-class
counterfeit (both certified for M ≤ M*); only the Weil step separates them. That separation is the test.

## 4. Compute

Arb (python-flint 0.9.0, [local venv]), PARI/gp for exact charpolys (every gp process closed). ≤ 4 workers, BLAS = 1.
Budget 2 CPU-h; expected < 10 CPU-min. Output in rk3/F/out/. No Lean, no git.

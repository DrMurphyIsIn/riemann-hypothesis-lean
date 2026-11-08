# RK-4 Phase II, track V1 (rk4-M0 continues): PRE-REGISTRATION — the cluster law for the multi-height cone detector

Agent M0/V1, 2026-11-07. Written after the source reads and before any proof write-up or deciding run. Never edited after its md5 is
sent; changes go to PREREG_AMEND.md. conjecture1_proved = False. Nothing here is progress on RH.
Binding: rk4/RULES.md; PLAN.md v1.1 §4 + PLAN_II.md v1.1 e1bdfd13 §1 V1, §3 (0b, 5c, 6b, 6c IN FORCE); REVIEW_RK4_PLAN_II 1b8223cb
(P-3 quantifiers); REVIEW_RK4_PHASE_I 51bf1199 (Ruling 1: (Iso)-results compared with ζ* + Littlewood + 3-4-1).
Base: M/MEMO.md rev 2 467d4acf (M-N pole law, the M-D functional F, Prop M-C).
Sources read at source this session:
- KLN 2101.12263, Thm 1.1 :86–101;
- Bellotti 2311.05136, Thms 1.1–1.2 :69–110;
- Bellotti 2405.12545, Thm 1.1 :94–106;
- Maynard–Pratt 2206.11729: Thm 4 :112–122, Cor 5 :127–129, Defs 8–9 :295–318, §8 bows :1409–1475;
- W1C §2.3 with REVIEW_W1C R2.

## 0. Objects (fixed here)

**Detector class 𝒟** (frame (A); all exact):
- detectors d = (P, δ, L, a, v);
- P ∈ {dlVP, EFS_4, EFS_8, Fejér K_4};
- the two-bump φ_{δ,L} = 1_{[−L,−L+δ]} − 1_{[L−δ,L]}, with δ ∈ [0.2, log 2] and L ≥ 3δ/2 (all in the cone N_L);
- a ∈ [0.75, 1.5];
- centre height T + v, with v ∈ ℝ (the detector need not be centred on a zero).

**How a detector fires.** d fires on an off-line configuration Z iff
F_Z(d) := cert(d) − U_on(d) − Σ_{ρ∈Z} c_ρ(d) > 0.
- cert is the M-N pole law at centre T + v.
- U_on = Σ_j a_j(M_a/a)Ξ_j + τ is M-D's upper bound for every zero, weighted positively.
- c_ρ(d) = −2a_j Re[φ̂(u_ρ − iη_ρ)²] is the exact pair contribution of an off-line pair ½ ± η_ρ + i(jT + v + u_ρ) at height jT.
- Firing at an empty configuration is impossible (U_on ≥ cert, since ζ exists).

**Configurations Z.** Finite sets of off-line pairs near T and 2T: the target (u = 0, η) plus k companions (u_i, η_i).

**Admissible (0b):**
- quartet symmetry (built into c_ρ);
- every displacement η_i ≤ η (target box-rightmost, where V1(b) assumes it);
- the target and every companion outside the PROVED zero-free regions: 1 − β ≥ max{1/(5.558691 log γ) (MTY Thm 1.3),
  1/(54.004(log γ)^{2/3}(log log γ)^{1/3}) (Bellotti 2306.10680 Thm 1.2)}, with γ > 3·10¹² (Reach);
- the window count D(2, γ) ≤ 4 log(γ/2π) + 11.1 (W1C §4.1, CITED-RECORD);
- consistency with the explicit near-1-line density (Bellotti / KLN), which is automatic for k ≤ 10 since their constants are
  ≥ 10¹¹.

**Width.** ε := ½ − η (the target's distance to the 1-line). ε_P(T) is the M-D width.

## 1. Hypotheses and claims I intend to establish (registered before any reasoning reported as a result)

- **V1(a) BARRIER (∃∀).** For each ladder T and each ε in the admissible window [ε_adm(T), ε_P(T)), there is ONE admissible
  configuration with k(ε, T) companions near T that cancels EVERY d ∈ 𝒟: sup_d F_Z(d) ≤ 0, over all v, L, δ, a, P.
  - Registered: k = 1 suffices on an initial segment ε ∈ [ε_1(T), ε_P(T)) with ε_P/ε_1 ∈ [1.5, 4]. One companion at
    u ≈ π/(2L_mid), η₁ = η (a vertical pair: MP's bow in miniature).
  - The minimal k grows like log(L_hi(ε)/L_lo(T))/log c, with c ∈ [1.5, 8].
  - Certification: Arb box subdivision in (v, L, δ, a), plus an explicit large-L cut-off L* and an explicit large-|v| cut-off.
- **V1(c) CLUSTERING THEOREM (dual order; PROVED via Dirichlet's simultaneous approximation).** For every configuration with k
  off-line companions (any displacements ≤ η, any offsets) near T and 2T, and the rest of the zeros handled by U_on, some d ∈ 𝒟
  fires once ε < ε_k(T) := log(a_1/a_0)/(2L_lo(T)·Q^k)·(1 − o(1)), for a fixed Q (registered Q = 4).
  - Equivalently, a zero at width ε forces k ≥ k(ε) := log(log(a_1/a_0)/(2εL_lo))/log Q companions inside the detector bandwidth
    (displacement within O(1/L) of η, height offset ≲ 1/δ).
  - So k(ε) is UNBOUNDED as T → ∞ at the classical boundary ε ≍ 1/log T. This triggers PLAN_II V1(c)'s STOP. See §4 for how it
    is handled.
- **The companion class is all off-line zeros in the bandwidth (PROVED, registered).** At the window scale no off-line zero can be
  absorbed into Ξ (REVIEW_W1C R2's split). Absorption needs η − η_ρ ≥ log(Aℓ)/(2L) ≈ ½ when L ≍ log log T. So the clustering
  theorem's "companions" are ALL off-line zeros near T and 2T, whatever their displacement.
- **V1(b) rightmost version, hypotheses listed separately (bb minor):**
  - HYP-1: ρ₀ is rightmost in boxes |γ − γ₀| ≤ H and |γ − 2γ₀| ≤ H.
  - HYP-2: an A′-type far field beyond the boxes, with budget S_far, at T and at 2T.
  - UNCONDITIONAL INPUT: explicit density (KLN Thm 1.1; Bellotti 2311.05136 Thm 1.2; Bellotti 2405.12545 Thm 1.1).
  - Registered predictions:
    - (b1) The unconditional input CANNOT meet the S_far budget. The densities are global in height, with constants ≥ 10¹¹ and
      σ₀ ≥ 0.98 (Bellotti) or exponent 8(1−σ)/3 (KLN). They control only zeros with |γ − γ₀| ≥ U_dens(T) ≳ 10⁵ and β ≥ σ₀. Everything
      in between stays HYPOTHESIS.
    - (b2) With unit separation (W1C A′: no other off-line zero within height 1), the window law excludes width ≍ 1/log log T.
      This is classically implied (6c): divide the quartet out, apply Littlewood's local argument on discs of radius < 1 at γ₀ and
      2γ₀, then 3-4-1, as in bb's Ruling 1. Not a candidate.
    - (b3) WITHOUT unit separation (box-rightmost only), barrier (a) applies, since its companions are η₁ = η ≤ η and admissible.
      So the window frame excludes nothing.
    - (b4) MP comparator (6c). MP's half-isolated zeros (Defs 8–9) ALLOW exactly the barrier's companions (same real part,
      above). MP Thm 4 detects them with polynomials of length Y ≥ exp((log log T)³), i.e. x0 ≫ the window scale, consistent with
      M-X. MP Cor 5 is a density statement. V1(b) yields no unconditional statement to compare with it.
- **V1(d).** The pole-law member θ_p = argmin P (θ* = 2π/5 for Fejér K_4; argmin computed for EFS) is sharp to O(1/ℓ).
  - Registered: multi ceil − multi cert ≤ 1/16 at T = 10¹⁰⁰ for all four P (P3's MISS repaired).
  - P(π) > 0 does NOT change M-N: the law uses only P ≥ 0, so the gain log(A_1/a_0) is unchanged.

## 2. Predictions (numbers)

| id | prediction | falsified by |
|---|---|---|
| Q1 | k = 1 barrier certified at T = 3·10¹² for all admissible ε (window [0.0063, 0.0140] for dlVP), since L_hi/L_lo ≤ 2.6 there | k = 1 fails somewhere in the window |
| Q2 | at T = 10¹⁰⁰ and 10¹⁰⁰⁰, the minimal k over the admissible window is ∈ [2, 6] (dlVP) | k = 1 everywhere, or k > 6 |
| Q3 | the best single companion has u·L_mid ∈ [1.2, 2.0] and η₁ = η (displacement equal to the target's) | otherwise |
| Q4 | Dirichlet clustering bound: certified k(ε) ≥ ⌈log(L_hi/L_lo)/log 4⌉, within a factor 3 of the barrier's k | barrier k below the Dirichlet bound (a contradiction: an error somewhere) |
| Q5 | (b1) U_dens(3·10¹²) ≥ 10⁵ for every density source read, even at σ₀ = 0.995 | U_dens < 10³ |
| Q6 | (d) Fejér/EFS argmin member: ceil − cert ≤ 1/16 at T = 10¹⁰⁰ | > 1/16 |
| Q7 | 5c DH: the pole law fails for DH by name (Λ_DH(3) < 0, Phase I FC-DH), so no clustering statement here applies to DH's certified clusters. Also COMPUTED: DH's off-line zeros above height 2000 include pairs within height 1 of each other with similar real parts | DH has no such pairs (then the remark is dropped, nothing else changes) |

## 3. Controls

- FC-Dirichlet: Q4 consistency (the barrier and the clustering theorem must not contradict each other).
- FC-empty: F_∅(d) ≤ 0 for all d (consistency, U_on ≥ cert) on the certification grid.
- FC-M-D: with Z = {target} only, F reproduces Phase I's ε_P(T) to 1e−6.
- FC-DH: Q7.

## 4. STOP rules (V1(c), 6c), stated before any result

- k(ε) unbounded as T → ∞ (registered as expected).
  - Before writing it up I STOP and report to the lead in ≤ 8 lines, with the 6c analysis, and claim nothing.
  - The 6c analysis: the clustering theorem's hypothesis is "< k off-line zeros in the boxes at T and 2T, the rest on the line or
    far-field".
  - Classical consequence (registered expectation, SKETCH): excise those quartets, run Littlewood locally, then 3-4-1. This gives
    1 − β₀ ≫ c_k/log log T with c_k at worst polynomially small in 1/k, against the window's Q^{−k}.
  - So the window clustering law is classically DOMINATED and not a candidate. The Littlewood-with-excision step is FROM MEMORY. If I
    cannot reach it at PROVED-sketch level, the STOP report says so.
- Any unconditional exclusion, any region beyond VK, or density beyond the best known: STOP, claim nothing.

## 5. Runs and budget

v1_run.py stages: barrier (Q1–Q3, FC-empty, FC-M-D), dirichlet (Q4), dens (Q5), argmin (Q6), dh (Q7). python-flint 0.9.0, BLAS
threads 1, ≤ 4 workers, DONE files. Budget 4 CPU-h; expected < 1.5.

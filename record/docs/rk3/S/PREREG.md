# RK-3 track S PREREG: settle RK-2's O(1) race (agent S, 2026-11-06)

Written before any proof write-up and before any deciding computation. Binding: rk3/RULES.md, rk3/PLAN.md §1 S and §4 (KT-RK3
DRAFT), S/PREREG_LEAD.md 54cc4eb5 (not edited). Inputs read to EOF: rk2/A/MEMO.md 8195263e + REVIEW_RK2_A0; rk2/A/a1/MEMO.md
e3228dd4 + REVIEW_A1_FINAL + REVIEW_A1_STOP; rk2/B/MEMO.md fad25f25 + REVIEW_RK2_B. Scripts copied (unedited) to S/copies/
(ORIGIN_MD5.txt). conjecture1_proved = False. Nothing here is progress on RH or GRH.

Notation as rk2/A: ℓ = log|D|, V_L, R_c = pole + arch − P^c, Φ_c = R_c − ℓ‖g‖² (D-free), G_c(L) = −inf_{g∈V_L} Φ_c(g)/‖g‖²
(member c is indefinite on V_{L'}, L' > L, iff ℓ < G_c(L)); class C as rk2/A; box B = {0 ≤ c ≤ 2Λ}. Odd/even sectors.
O_η(g) = ∫g sinh(ηv), E_η(g) = ∫g cosh(ηv); O = O_{1/2}, E = E_{1/2}; s_η = sinh(ηv)1_[−L,L]; C_g(t) = ∫g(v)g(v+t)dv.
R♭_c := R_c − pole (pole-free form). arch_0 = arch − ℓ‖·‖² = −7.60277‖·‖² + D(·), D ≥ 0 (Dirichlet-form part).

## 1. What I intend to prove (hypotheses fixed now)

**(a) Comparison.**
- S-A1 (claim): for any combs 0 ≤ c ≤ c′ (prime powers) and any g ∈ L²[−L,L]: R♭_c(g) ≥ R♭_{c′}(|g|). Route: the
  archimedean term is a Markov (Beurling–Deny) form ½∬|g(u)−g(w)|²k(u−w) + const·‖g‖², k(t) = 1/(2 sinh(|t|/2)) ≥ 0; P^c is
  entrywise ≥ 0. Corollary: λ_min(R♭_c) is antitone in c on B; all-split (c = 2Λ) is extremal for R♭ over B ⊃ C.
- S-A2 (claim, where it fails): R_c ≥ R_{c′} fails as forms (P^{c′−c} is not PSD; explicit certified example), and the |g|
  step fails exactly at the pole: pole(|g|) ≥ |pole(g)|. Sector bounds (even: pole ≥ 0; odd: −2|O|²) are what survive.
- S-A3 (TEST, not a theorem): is all-split extremal for the FULL form R_c over C? Tested by Ritz λ_min over sampled and
  locally-searched patterns. Registered prediction: extremal at every grid L ∈ [1, 5] (P = 0.6). A counterexample is a
  finding ("extremality fails at the pole"), not a STOP.

**(b) Detection.** Family 𝒟_0 := detectors whose certificate is B(g,F) = pair_η(g) + pole_F + arch_F − 2F̂(iη) with
F ≥ 0, F̂ ≥ |ĝ|² on ℝ, g ∈ V_L (Theorem D and D′ are members: F Poisson). Inputs: explicit formula, Hadamard/FE, Λ_K ≥ 0,
(Iso_K), the zero. 𝒟_C^loc := class-aware: F = C_g + Δ, Δ in the closed cone of autocorrelations of V_L functions (plus
nonneg non-local parts), primes bounded by sup over c ∈ C.
- S-B1 (claim, lower bound for 𝒟_0, ℓ ≥ 7.60277): a 𝒟_0 detector fires on V_L only if ℓ < X̃_η(L), where
  X̃_η(L) := 7.60277 + inf_{θ∈[0,1), t*} 2⟨s_η, (I − θT_{t*})^{-1} s_η⟩_odd, T_t the compressed symmetric shift.
  Route: arch_F − arch(g) ≥ Ω(0)(F(0) − ‖g‖²), F(0) − ‖g‖² ≥ −C_g(t*) (dual test 1 − cos ut*), pole mismatch ≥ 0. Crude
  special case θ = 0: X̄_η = 2C_η(0) + 7.60277 ≤ 2(sinh L − L) + 7.60277. CERTIFIED via cell-space (shift by whole cells
  is invariant) + ‖s⊥‖²/(1 − θ).
- S-B2 (claim, a sharper detector D♮ for ½ − η ≤ δ(ℓ,L)): F = C_g + κ·tri_W, κ certified so F ≥ 0. Law constant
  c_♮ := e^L/ℓ_♮(L).
- Planted law (FC4 failing control): for the planted object R_K − pair_η, a class-uniform band
  [L_pl^lo, L_pl^up(g)]: lower from Theorem C + Cauchy–Schwarz, upper from sup_{c∈C} R_c(g) < 2O_η(g)².

**(c) Race.** Barrier hypotheses closed by (c): H-B0 = 𝒟_0 cannot fire below the class ceiling; H-BC = 𝒟_C^loc cannot fire
where every class member is PSD, given the even "de-planted" inert form R_inert − 2|E_η|² is PSD (certified by Schur +
rank-2 bound). Cover rule: with grid L_j, certified X_j ≥ X(L_j) and G_j ≤ G_C(L_j), barrier on ℓ ∈ [G_{j−1}, G_j) iff
X_j ≤ G_{j−1}. The ceiling witnesses are A0-type sinh/cosh witnesses (both parities, split and inert) and Ritz vectors.

## 2. Predictions (falsifiable; registered now)

| # | prediction | falsified by |
|---|---|---|
| P1 | Ritz G_split(L)/e^L ≥ A0's witness value at every grid L; at L = 4: G^Ritz_C/e^L ∈ [1.12, 1.35] | below A0 (bug) / outside range (miss) |
| P2 | L_ceil^Ritz = A0 L_ceil − δ, δ ∈ [0, 0.2] on ℓ ∈ [10, 400] | outside |
| P3 | S-A3 extremality holds (P = 0.6) | a pattern with Ritz λ_min < split − 1e−6 |
| P4 (control, B) | inert Ritz crossing at ℓ = log 403 in (2.0883, 2.1383]; same for 427 in (2.0961, 2.1461] | a CERTIFIED negative witness at L ≤ 2.0883 (= error, STOP and report); crossing outside (miss) |
| P5 (control, A1) | for every A1 record cell certified positive at L_K, the field's own Ritz Rayleigh at L_K is ≥ 0 | a certified negative quotient (= error) |
| P6 | κ_* := 2C(0)/(X̃_{1/2} − 7.60277) at L = 8 in [1.05, 1.5]; > 1.005 at every L ≥ 3 | outside |
| P7 | barrier cover (H-B0) CERTIFIED on ℓ ∈ [ℓ_0, ≈2995] with ℓ_0 ≤ 15, uniformly in η | ℓ_0 > 15 (miss) / any overlap |
| P8 | c_♮ ∈ [1.2, 1.7] at L ∈ [5, 8] (strictly below Theorem D's 2) | outside |
| P9 | NO OVERLAP anywhere: no certified detector value below a certified ceiling | an overlap ⇒ PRESUMPTIVE ERROR: STOP, report to lead, claim nothing |
| P10 (FC4 control) | all 19 A0 FC4 crossings lie in [L_pl^lo, L_pl^up(g_η)]; my Ritz planted crossings for the same cells also | any outside = derivation error |
| P11 (consistency) | Theorem D's law ≥ X̃^{-1} at every a0_det table cell | violation = error |
| P12 | H-BC: the even de-planted inert bound is below the ceiling witnesses on the same range as P7 (P = 0.6) | fails somewhere (then H-BC is scoped down) |

Expected outcome (registered): a definitive barrier RELATIVE to 𝒟_0 (and 𝒟_C^loc where P12 holds): the 𝒟_0-sharp Siegel
constant lies in [κ_*, c_♮] ⊂ (1, 2), strictly above c_ceil → 1, so these window methods cannot reach Siegel zeros on the
certified range. Detectors using inputs outside 𝒟_0 ∪ 𝒟_C^loc (zero density, large sieve, non-window class information)
remain OPEN.

## 3. Controls (failing controls named)
- V1: Toeplitz cell assembly vs direct acb.integral of the piecewise-linear C_g (agreement ≤ 1e−20 in Arb).
- V2: A0 witness replay (my copy of a0_lib) reproduces a0_law.json G values to 1e−8.
- P4, P5, P10, P11 above are failing controls (a wrong derivation or code fails them).
- Every certified quotient: Arb balls, both ends; float Ritz only proposes witnesses.

## 4. Budget and rules
≤ 4 CPU-h, ≤ 4 workers, OPENBLAS_NUM_THREADS=1, Arb = [local venv] (flint 0.9.0). Disk floor 40 GB (44 GB at
start: outputs kept < 200 MB). Writes only in rk3/S. No git, no Lean, no subagents. Any amendment goes in PREREG_AMEND.md.

# RK-5 track W (FULL): PREREG — a band-restricted ∃∀ barrier in the RK window frame, two arms

Agent W, 2026-11-07. Same-session AI work, unreviewed. **conjecture1_proved = False. Nothing here is progress on RH, and nothing here
excludes any zero.** Written BEFORE any run that evaluates a detector functional, a barrier margin, a taper error, a pole or tail
constant, or any control. The only runs before this file: (i) rk4/M/test_m0_lib_quadrature.py (025703a1 on m0_lib da786b9f) →
**FAILS 0** (58 OK); (ii) W/w_tables.py (admissibility, band, 0e grid, R′, crossover, cell counts; allowed by the lead's order (0);
first version w_tables_38fb34f9.py kept, see §2.4 for why it was revised). No F value has been computed.

Binding: rk5/PLAN.md ff1616ad (KT-RK5 IN FORCE); REVIEW_RK5_PLAN.md ad5fdbb2 (R-1..R-10, N-1, N-2 and the two PREREG nits);
CONTRARIAN_OBJECTIONS_W_D2.md 2ef4577d; rk4/RULES.md 2fd49512 (mutatis mutandis). Inputs read to EOF: rk4/M/MEMO.md rev 4 16b8de49;
rk4/M/V1/MEMO.md e8534e33; rk4/N/V2/MEMO.md rev 1b 82c0e4cc; rk4/N/V4/MEMO.md 80eaa746; rk4/GATE_RK4.md 2258fc6f; dq1/Y2/memo.md
f4b0133c (:150–200 NG1 and its embedding SKETCH, :300–345 incl. DH clusters); dq1/W1/memo.md 97d0a3ce :95–125.

Labels: PROVED (argued here, unaudited) · CITED-READ (read at source this session, file:line) · CITED-RECORD (file:line) · CERTIFIED
(python-flint 0.9.0 Arb, both ends of every deciding inequality, prec ≥ 320 set AFTER importing m0_lib and asserted) · COMPUTED
(float) · ESTIMATE (pen-and-paper, written here before any run; never decides) · FROM MEMORY (never load-bearing).

---

## 0. One screen (what is fixed here)

1. **Heights and band** (§1.1): T ∈ {10¹⁰⁰, 10¹⁰⁰⁰}; L ≤ L₁ = min(8 log log T, 0.95 L_w): 43.5136 and 61.9343; 2L₁ against the NG1
   wall ½ log(T/2π): 87.03 < 114.21 and 123.87 < 1150.37.
2. **0e depth grid** (§1.2): ε ∈ {1, 2, 4}·ε₁(T), ε₁ = 1113/10⁶ and 1584/10⁷: rationals just above Littlewood (2.3), which is the
   widest region at both heights. Target ρ₀ = 1 − ε + iT (window coordinate η_c = ½ − ε), with its quartet.
3. **Two arms** (§3): Arm 1 = 𝒟 ∪ N-cone ∪ S_L(κ) (band per family; no Turán) — the only arm that can yield a BARRIER, to be labelled
   **"Turán excluded (trimmed class)"**. Arm 2 = Arm 1 ∪ (R2), with (R2)'s firing criterion in the F currency (§3.5) and the predicted
   crossover registered (§5.2).
4. **The configuration Z_ε** (§2): a Gaussian-profile pair lattice (the c = 0 member of a named erf-box family; the c = λ member is
   also registered), spacing Δ = 4π/ℓ, λ = 3√ℓ, explicit rational data, R′ = 433.5 / 1375.8, explicit far field. Admissibility
   table: ALL clauses PASS at both heights (§2.4; computed, allowed before PREREG).
5. **The ∀d decider** (§4): a uniform analytic route (Poisson summation + contour shift), valid for EVERY window φ supported in
   [−L, L], every centre v ∈ ℝ (core, edge, taper and far), every P, every a in the box — no Lipschitz cell cover. The brute
   cover is infeasible by 10⁴³ / 10⁶⁰ over 2× budget (§6) and is not used.
6. **Controls** (§5): in-space at both heights (bare target fires CERTIFIED; planted abrupt-edge patch fires; core patch non-firing on
   interior centres by direct summation); DMV (named Beurling system at 1e100; Révész Thm 3 live for ζ at 1e1000, shape check only);
   code regressions (V-lat 7.054 / 1.004; DH by name; M-C +2374.606 → −30937.140); quadrature rule.
7. **My registered prediction** (§7): BARRIER in Arm 1 at both T and all three depths (0.75); Arm 2: the same Z_ε, no STOP of any
   kind (0.7); the cone pole constant is the weakest link.

## 1. Heights, band, depth grid

### 1.1 Band (0d) — COMPUTED in Arb (W/out/tables.json 5485e21d; W/out_tables.txt c8855703)

| T | ℓ = log(T/2π) | L_w = ℓ/4 | L₁ | 2L₁ | NG1 wall ½ℓ | gap ½ℓ − 2L₁ | Δ = 4π/ℓ |
|---|---|---|---|---|---|---|---|
| 10¹⁰⁰ | 228.4206 | 57.1052 | 43.5136 (= 8 log log T) | 87.027 | 114.210 | 27.183 | 0.055014 |
| 10¹⁰⁰⁰ | 2300.7472 | 575.1868 | 61.9343 (= 8 log log T) | 123.869 | 1150.374 | 1026.505 | 0.005462 |

1e20 is dropped (4 log log T > L_w), as in PLAN.

### 1.2 Zero-free inputs per T (7a) and the 0e grid (0e)

Source: Bellotti 2311.05136 §2 (rk4/M/refs/2311.05136.txt :236–265), CITED-READ: (2.1) MTY classical, (2.2) Ford–HPY, (2.3)
Littlewood 1 − β > log log|T|/(21.233 log|T|) (constant updated from 21.432, footnote :309–310), (2.4) VK; "all of them hold for
every |T| ≥ 3" (:239). Widths in Arb (tables.json):

| T | MTY (2.1) | Ford (2.2) | Littlewood (2.3) | VK (2.4) | ε₁ (rational, ≥ widest) | grid ε |
|---|---|---|---|---|---|---|
| 10¹⁰⁰ | 7.8129e-4 | 1.0962e-3 | **1.112521e-3** | 2.8035e-4 | **1113/10⁶** (+4.3e-4 rel.) | 1.113e-3, 2.226e-3, 4.452e-3 |
| 10¹⁰⁰⁰ | 7.8129e-5 | 1.2616e-4 | **1.583486e-4** | 5.3695e-5 | **1584/10⁷** (+3.2e-4 rel.) | 1.584e-4, 3.168e-4, 6.336e-4 |

- Littlewood is the widest at both heights, as PLAN says (sharper than MTY). ε₁ is the 4-significant-figure round-UP of the widest
  width, so the target is strictly outside every region; the widths are decreasing in height, so the check is made at the LOWEST site
  height T − R′ − 1 (§2.4: PASS).
- Each depth is scored separately (0e). The 1e1000 grid lies in (1.583e-4, 1e-3), so Révész Thm 3 is live there (§5.4).

## 2. The configuration Z_ε (0b, R-3c)

### 2.1 The named profile family (R-3c)

𝔉_W := { η(x) = η_c·Ψ̃_{c,λ}(x) }, Ψ̃_{c,λ} := Ψ_{c,λ}/Ψ_{c,λ}(0), Ψ_{c,λ}(x) := ½[erf((x + c)/λ) − erf((x − c)/λ)] (the box of half-width
c smoothed by a Gaussian of width λ), with the c → 0 limit Ψ̃_{0,λ}(x) = e^{−x²/λ²}.
- **Core:** |x| ≤ c, where Ψ̃ = 1 up to erfc-small terms; the target pair sits at x = 0 with η exactly η_c (Ψ̃(0) = 1).
- **Taper:** real-analytic (entire), i.e. C^m for every m, of length ≍ λ on each side. Analyticity is chosen BEFORE any run for one
  reason: the pair terms grow like e^{2η L} (≈ 10¹⁹ at L₁(1e100), 10²⁷ at L₁(1e1000)), so the lattice-sum error must decay
  exponentially in frequency, and only an analytic profile gives that through a contour shift (§4.2). A compactly supported C^m taper
  gives polynomial decay (ESTIMATE: it would need m ≳ 20 and λ ≳ 10³ at 1e1000).
- **Parameter box:** c ∈ [0, 50], λ ∈ [√ℓ, 10√ℓ].
- **Registered members (fixed by rule, not fitted; KT1 / early stop (b)):** λ = 3√ℓ(T) = 45.341 (1e100), 143.898 (1e1000);
  **primary c = 0**, secondary c = λ. Both are scored; a BARRIER needs one. The rule λ = 3√ℓ comes from the ESTIMATE in §4.2 that the
  m = 0 error is ≈ ℓ/(2λ²) = 1/18 (pen-and-paper, no run).

### 2.2 Exact rational data

- Spacing Δ_q := ⌊10⁶⁰·4π/ℓ⌋/10⁶⁰ (two zeros per site, so the count density is ρ(T) = ℓ/2π to O(10⁻⁵⁸)).
- Sites x_k := kΔ_q, |k| ≤ K, K := max{k : η_cΨ̃(kΔ_q) ≥ 10⁻⁴⁰}. R′ := KΔ_q.
- Displacements: η_0 := η_c = ½ − ε exactly; η_k := ⌊10⁶⁰·η_cΨ̃(x_k)⌋/10⁶⁰ for k ≠ 0 (Arb-certified floor). All η_k ∈ (0, η_c].
- Off-line zeros: ½ ± η_k + i(T + x_k), |k| ≤ K, and their conjugates (quartet symmetry), multiplicity 1.

### 2.3 Explicit far field (all on-line, multiplicity 1)

- 0 < γ ≤ 3·10¹²: ζ's own zeros (on the line, Platt–Trudgian 2004.09765, CITED-READ wall7/R/refs/…txt :17–20).
- 3·10¹² < γ < T − R′ − Δ_q/2 and γ > T + R′ + Δ_q/2: ½ + iγ at the solutions of ϑ(γ) = (m − ½)π (Riemann–Siegel theta), m ∈ ℤ.
- Conjugates. Inside the patch window the only zeros are the pairs of §2.2.
- The far field enters F only through the detectors' own on-line bounds (U_on), never as data; it is there for admissibility (HSW).

### 2.4 R′ and the admissibility table — COMPUTED IN ARB BEFORE THIS FILE (allowed), tables.json 5485e21d

| T | member | ε | R′ | sites | zero-free (at T − R′) | KLN Table 1 (20 rows σ₀ = 0.60…0.99) | Bellotti 2405.12545 Table 2 (σ ≥ 0.985) + 2311.05136 Thm 1.2 | local Lemma 2.1 (worst count/bound) | local Cor 2.3, r < ½ | HSW |
|---|---|---|---|---|---|---|---|---|---|---|
| 1e100 | c = 0 | 1/2/4·ε₁ | 433.49 | 15 759 | PASS | PASS (e.g. σ₀ = 0.96: 469 ≤ 1.3e19) | PASS (N_Z/bound ≤ 1.2e-5) | PASS (0.462) | PASS (0.470/0.444/0.395) | PASS |
| 1e100 | c = λ | 1/2/4·ε₁ | 470.84 | 17 117 | PASS | PASS | PASS (≤ 1.8e-5) | PASS (0.462) | PASS | PASS |
| 1e1000 | c = 0 | 1/2/4·ε₁ | 1375.79 | 503 781 | PASS | PASS (σ₀ = 0.96: 15 187 ≤ 1.6e118) | PASS (≤ 1.7e-6) | PASS (0.403) | PASS (0.437/0.437/0.387) | PASS |
| 1e1000 | c = λ | 1/2/4·ε₁ | 1494.33 | 547 185 | PASS | PASS | PASS (≤ 2.4e-6) | PASS (0.403) | PASS | PASS |

Sources and method (all CITED-READ this session):
- **Density:** KLN 2101.12263 Theorem 1.1 / Table 1 (rk4/M/refs/2101.12263.txt :1474–1500), N(σ₀, T) ≤ A(log kT)^{2σ₀}(log T)^{5−4σ₀}
  T^{8/3(1−σ₀)} + B(log T)², checked at the table points (the theorem's statements); Bellotti 2405.12545 Thm 1.1 / Table 2 (:94–98,
  :1724–1760) N(σ, T) ≤ C T^{B(1−σ)} for σ ∈ [α₀, 1] = [0.985, 1] (rows (e^{170.2}, e^{500}] and (e^{2000}, e^{2500}]), checked at the
  step points of the patch's counting function including σ → β₀⁻; Bellotti 2311.05136 Thm 1.2 (:101–120) the same way. The patch
  replaces on-line zeros, so N_Z(σ) is the patch count; heights up to T + R′ + 1.
- **Local counts (0b′):** Bellotti 2405.12545 Lemma 2.1 (:253–262), n(r, 1 + it) ≤ r(2 log T − 1) + 4 for 0 < r ≤ 1, and Cor 2.3
  (:284–300) for r < ½. Worst centre; right members (2⌊√(r² − ε²)/Δ⌋ + 1), left members for r > ½, far-field on-line zeros by the HSW
  upper count (V2's online_count, verbatim). Step-function rigour: count at r_{i+1} against the bound at r_i (4000-point grid).
  **Revision before this file (disclosed):** the first version (w_tables_38fb34f9.py, output out_tables_38fb34f9.txt) enclosed the
  term 2r·(1/r) of Cor 2.3 as a ball over [r_i, r_{i+1}]; its lower end fell to ≈ 1 at small r and produced a false "ratio 1.265" at
  1e1000. The current version takes 2r·(1/r) = 2 exactly and encloses only 2r log(1 + 1/r)/(1 + 2r); the other terms are increasing in r
  and are evaluated at r_i. No other line changed.
- **HSW** (Bellotti 2311.05136 Thm 2.2, :282–286): |N(T) − (T/2π)log(T/2πe)| ≤ 0.1038 log T + 0.2573 log log T + 9.3675 = 34.67 /
  250.37. The patch matches the main-term density, so the configuration's excess is ≤ 3 at every height.
- **Quartets:** by construction. **Multiplicities:** all 1.
- **Révész Thm 3** (a theorem about ζ at 1e1000) is not numerically checkable (constants not explicit); it is the DMV control (§5.4).

Planted control configuration (§5.1(ii)) admissibility is checked in the run, by the same code.

## 3. The detector classes and their F (R-3e, R-10(i), N-2)

Common: a detector d has base height T′ = T + v with T′ ≥ 3·10¹² and v ∈ ℝ unrestricted otherwise (ALL centres: core, core edge,
taper, outside); its j-th term (weight a_j) looks at height jT′. P ∈ {dlVP (3,4,1), Fejér K₄, EFS₄, EFS₈} as in m0_lib.poly; A₁ = Σ_{j≥1}a_j.
For real φ supported in [−L, L]: C_φ(y) = ∫φ(x)φ(x + y)dx, ‖φ‖² = C_φ(0), M_a(φ) := sup_u |φ̂(u)|²(u² + a²). An off-line pair
½ ± η + i(jT′ + u) contributes to the j-th term the pair kernel
  c_η(φ; u) := 2∫C_φ(y)cosh(ηy)cos(uy)dy   (= −2Re[φ̂(u − iη)²] for odd φ; quadrature-tested, §5.5).
A detector **fires** on Z iff F(d; Z) > 0 CERTIFIED (lower end > 0).

### 3.1 𝒟 (V1's class; Arm 1 and 2)
Two-bump φ_δ, δ ∈ [0.2, log 2], a ∈ [0.75, 1.5], L ∈ [1.5δ, L₁], all v. F_𝒟(d; Z) := cert_𝒟 − U_𝒟 − Σ_j a_j Σ_{pairs of Z} c_η(φ; u),
with cert_𝒟 and U_𝒟 exactly race_K's cert and zon (rk4/M/m0_run.py :270–279; E-terms included, M_a by tb_Ma), and ALL off-line pairs
of Z at ALL heights in the sum (race_K's "tiny" term is replaced by the exact sum). Band: L ≤ L₁.

### 3.2 N-cone (Arm 1 and 2)
φ ∈ N_L(4) = {real BV φ on [−L, L], Var φ ≤ 4‖φ‖, C_φ(log n) ≤ 0 ∀ n ≥ 2}, L ∈ (0, L₁], a ∈ [0.75, 1.5], all v.
cert_N := Theorem M-N (rk4/M/MEMO.md :164–170): a₀[POLE₀(φ) + Ω(0)‖φ‖²] + Σ_{j≥1}a_j[log(jT′/2π) − E_4(jT′, L)]‖φ‖²;
U_N := a₀(M_a/a)·Xi0_up(a) + Σ_{j≥1}a_j(M_a/a)·Xibar(a, jT′) (m0_lib :152–162, CITED-RECORD; the M-D recipe for general φ).
F_N := cert_N − U_N − Σ_j a_j Σ_{pairs} c_η(φ; ·). The prime term is one-signed and dropped (PLAN, R-3d). Band: L ≤ L₁.

### 3.3 S_L(κ) off the cone (Arm 1 and 2)
φ ∈ S_L(4) \ N_L(4). The law (PROVED from Lemma M1, rk4/M/MEMO.md :108–117, with P = a₀ + P₁, P₁ ∈ [−a₀, A₁]):
cert_S := a₀·L₀(φ) + Σ_{j≥1}a_j[log(jT′/2π) − E_4(jT′, L)]‖φ‖² − A₁Σ_n w_n⁺ − a₀Σ_n w_n⁻, where L₀(φ) ≤ Q_ζ(φ) (ζ's height-0 Weil value)
is the certified lower bound obtained from POLE₀, ARCH₀ and the height-0 prime sum with **Platt–Trudgian Cor 1**, |ψ(x) − x| ≤
(√x/8π)log²x for 59 < x ≤ 2.169·10²⁵ (wall7/R/refs/platt_trudgian_rh_2004.09765.txt :141–152, CITED-READ). U_S, F_S as in §3.2.
- **Band (R-3d): L ≤ 29.17** (e^{2L} ≤ 2.169·10²⁵). No explicit ψ bound valid to e^{2L₁} (10^{37.8} / 10^{53.8}) was found on disk, so
  S_L(κ) off the cone is restricted, as PLAN allows. Reported per family.
- The barrier proof uses only L₀ ≤ Q_ζ, so it covers every L₀ of this type (§4.4).

### 3.4 Arm-1 class
𝒟 (L ≤ L₁) ∪ N-cone (L ≤ L₁) ∪ S_L(4) off-cone (L ≤ 29.17), every P, every a ∈ [0.75, 1.5], every v. A BARRIER here is labelled
**"BARRIER for 𝒟 ∪ cone ∪ S_L(κ) — Turán excluded (trimmed class)"** (bb nit).

### 3.5 (R2) (Arm 2 only): Turán detectors in the F currency (R-10(i), bb nit, N-2)
- d = (P, κ, ν, X, w, T′): κ ∈ (0, 1]; ν ∈ ℤ, ν ≥ 2; X ∈ [4, 2L₁]; w ∈ C²[0, 1], 0 ≤ w ≤ 1, w = 1 on [0, 0.9], w(1) = 0 (θ = 0.1 as V2);
  h(y) = y^ν/ν!·w(y/X); Ĥ(z) = ∫₀^X h(y)e^{zy}dy; s_j = 1 + κ + ijT′. **X ≤ C log T with C = 2.8** (V2-B's scope, N-2); in band X ≤ 2L₁,
  which is the binding constraint (87.0 / 123.9 < 2.8 log T). This contains V2's (0, 2πn) subclass (ν ∈ [m+1, m+n], m = ⌈μn⌉ ≥ 1)
  at every κ ≤ 1.
- **Law (PROVED, explicit formula by contour shift; ν ≥ 2 makes the left contour vanish):** Σ_n Λ(n)n^{−s}h(log n) = Ĥ(1 − s) −
  Σ_ρ Ĥ(ρ − s) − Σ_{k≥1} Ĥ(−2k − s); with Λ ≥ 0, h ≥ 0, P ≥ 0: Σ_j a_j Re Σ_ρ Ĥ(ρ − s_j) ≤ Θ(d) := Σ_j a_j Re[Ĥ(1 − s_j) − Σ_k Ĥ(−2k − s_j)].
- **Firing criterion, stated explicitly (bb nit):** F_R2(d; Z) := Σ_j a_j Re Σ_{ρ ∈ Z off-line} Ĥ(ρ − s_j) − B_on(d) − Θ(d) > 0, where
  B_on(d) := Σ_j a_j·sup over HSW-admissible on-line sets of Σ|Ĥ(½ + iγ − s_j)| (finite for ν ≥ 2). That is the window-law currency:
  a certified lower bound of the zero side exceeding the law's threshold. By V2-A, companion-robust firing needs X ≥ n_adm/A
  (A = κ + ε), i.e. it can only occur at or past the crossover of §5.2. **(R2) fires = F_R2 > 0 at V2-A's threshold** in this sense; Turán's
  own lower bound is NOT the firing criterion.

## 4. The ∀d decider: the uniform analytic route (R-3a), fixed in advance

### 4.1 Reduction (PROVED, to be written in full in the memo)
For every detector of §3.1–3.3 and every configuration of §2:
  F(d; Z_ε) ≤ [cert(d) − U(d)] + 2P(0)·E_prof(L)·‖φ‖² + ρ_err,
where:
- the off-line sum is split as Σ_{k∈ℤ}[c_{η(x_k)} − c_0](x_k − v) (Poisson summation; the profile η extended by its exact real values,
  so the term vanishes where η = 0) plus Σ_{|k|≤K} c_0(x_k − v) ≥ 0 (c_0 = 2|φ̂|²: two on-line zeros) plus rounding/truncation;
- E_prof(L) := (2/Δ)Σ_{m∈ℤ}∫_{−2L}^{2L} |Ĝ_y(2πm/Δ − y)|dy, Ĝ_y the Fourier transform of G_y(x) := cosh(η(x)y) − 1. It is uniform in φ
  (|C_φ| ≤ ‖φ‖²), in v ∈ ℝ, in ε (η_c ≤ ½ is used), and increasing in L, so L = L₁ bounds every L ≤ L₁;
- the factor 2P(0) charges ± E_prof to EVERY height term j = 0…J and to the conjugate lattice (conservative; no argument about which j
  sees the patch);
- ρ_err: η rounding (≤ 10⁻⁶⁰), Δ rounding, and the η < 10⁻⁴⁰ truncation, bounded explicitly.

### 4.2 The taper error (contour shift; PROVED lemma, CERTIFIED numbers)
For the registered members, |η(x − iτ)| ≤ η_c e^{τ²/λ²}Ψ̃(x) (Gaussian, and the erf-box by the same convolution argument), and
|cosh w − 1| ≤ cosh|w| − 1, cosh(Au) − 1 ≤ u²(cosh A − 1) on u ∈ [0, 1], so for every τ ≥ 0:
  |Ĝ_y(ω)| ≤ W₂·e^{−|ω|τ}·(cosh(|y|η_c e^{τ²/λ²}) − 1),  W₂ := ∫Ψ̃² (= λ√(π/2) for c = 0; ≤ 2c/Ψ_{c,λ}(0) + Gaussian tails for c = λ).
τ is chosen per y-cell (any choice is valid). m = 0: a 1-D cover of y ∈ [0, 2L₁] (4000 cells, closed-form ∫e^{−τy}(cosh(Ay) − 1)dy);
m ≠ 0: |2πm/Δ − y| ≥ |m|ℓ/2 − 2L₁ (gap 27.2 / 1026.5), geometric in m.
**ESTIMATE (written now):** E_prof ≈ ℓ/(2λ²) = 0.056 for c = 0 at both T; ≤ 0.2 for c = λ.

### 4.3 The detector-only margins κ_fam with cert − U ≤ −κ_fam‖φ‖² (PROVED lemmas, CERTIFIED constants)
- Common j ≥ 1 part (PROVED): M_a/a ≥ 2‖φ‖² (∫|φ̂|² = 2π‖φ‖² and |φ̂|² ≤ M_a/(u² + a²)), so U_j − cert_j ≥ a_j·2(1/da + da/e + 1/(jT′))‖φ‖²
  ≥ 2.7358·a_j‖φ‖² on da = a − ½ ∈ [¼, 1] (E_4 ≥ 0 dropped).
- **𝒟:** exact two-bump formulas (POLE₀ = −2I_{1/2}² < 0); margin ≍ 2.85·A₁ℓ‖φ‖² (ESTIMATE ≈ 10³).
- **N-cone, Lemma W-P0 (pole bound on the cone, PROVED):** POLE₀ = 2∫C_φ cosh(t/2)dt; C_φ ≤ ‖φ‖² on [0, log 2]; on each gap
  (log n, log(n+1)) C_φ⁺ ≤ Lip·dist(t, {log n}), Lip ≤ ‖φ‖_∞Var φ ≤ Var²/2 ≤ 8‖φ‖². Hence POLE₀ ≤ c_pole‖φ‖² with
  c_pole := 4[2 sinh(½ log 2) + 8 Σ_{n≥2} cosh(½ log(n+1))·log²(1 + 1/n)/4] (sum CERTIFIED with an explicit tail). Then
  cert₀ − U₀ ≤ a₀(c_pole + Ω(0) − 2·Xi0_up(a))‖φ‖² and κ_N = 2(1/da + da/e)A₁ − a₀(c_pole + Ω(0) − 2Xi0_up(a)), minimised over the
  a-box (1-D monotone cover). **ESTIMATE:** c_pole ≈ 9.6, κ_N(dlVP, a = 1.5) ≈ 4.8, worst at a = 1.5.
- **S_L(κ) off-cone (L ≤ 29.17), the explicit j = 0 tail:** cert_S ≤ a₀Q_ζ(φ) + Σ_{j≥1}a_j(ℓ_j − E)‖φ‖² (liabilities ≥ 0 dropped,
  L₀ ≤ Q_ζ); Q_ζ(φ) ≤ (M_a/a)Xi0_up(a) + Tail₀(φ), where Tail₀ is the off-line zeros of ζ above 3·10¹² seen from height 0:
  Tail₀ ≤ 4(4 + √(L/2))²‖φ‖²·𝒯(L), 𝒯(L) := e^{(2σ₁−1)L}S(½) + ∫_{σ₁}^1 2L e^{(2σ−1)L}S(σ)dσ, S(σ) ≤ 2∫_{3e12}^∞ N(σ, t)t^{−3}dt,
  N bounded by HSW (σ < 0.6) and KLN Table 1 rows (σ ≥ 0.6, monotone in σ). κ_S = 2.7358A₁ − 4a₀(4 + √(L/2))²𝒯(L) at L = 29.17.
  **ESTIMATE:** 𝒯(29.17) ≲ 10⁻⁵, so κ_S ≈ 2.7A₁.
- **(R2):** barrier ⟸ E^{R2}(d) ≤ Θ_lo(d), where Σ_{|k|≤K}|K_0| ≤ B_on (the patch's on-line equivalent is an HSW-admissible on-line set),
  E^{R2} is §4.2 with weight 2h(y)e^{−(½+κ)y} in place of 2|C_φ|, and Θ_lo(d) := a₀∫h e^{−κy}(1 − 1/(2 sinh y))dy − Σ_{j≥1}a_j[|Ĥ(−κ − ijT′)| +
  Σ_k|Ĥ(−2k − 1 − κ − ijT′)|]. Uniformity over (ν, κ, X): monotone-likelihood-ratio in ν and κ (the weight ratio is increasing in y and
  1 − 1/(2 sinh y) is increasing), plus a 1-D cover in X. **ESTIMATE:** E^{R2}/Θ_lo ≤ 10⁻³.

### 4.4 The BARRIER inequality per family (DT-W)
2P(0)·E_prof(L_fam) + ρ_err/‖φ‖² < κ_fam(P, a) for all P and all a ∈ [0.75, 1.5] (and, for (R2), E^{R2} ≤ Θ_lo over its box). Plus (b):
the target fires ALONE (§5.1(i)). Plus admissibility (§2.4). Then: BARRIER for that (T, ε, arm, member).

### 4.5 T-uniformity (KT-RK3 item 2; R-4) — attempted, claimed only if every clause closes
A 1-D Arb cover in log T ∈ [log 10¹⁰⁰, log 10¹⁰⁰⁰] of the §4.2–4.4 bounds with the rule λ = 3√ℓ, plus admissibility by monotonicity.
If any clause fails or is not proved, the result is stated at the two grid points only and is **calibration**.

## 5. Controls (fixed in advance)

### 5.1 In-space, at 1e100 and 1e1000, every depth (R-6a, KT 5e)
- **(i) must-detect: the bare target fires alone (CERTIFIED).** Search, then certify: P ∈ {dlVP, EFS₈}, δ = log 2, a = 1.5, v = 0, L on the
  1/8 grid of [2, L₁]; the first L (increasing) with float F > 0 by ≥ 1% of |K| is certified in Arb with Z = {target quartet}. If no
  L in band fires, (b) fails and that (T, ε) is VOID (not scorable). Prediction: dlVP fires at L ∈ [9, 13] (1e100), [11, 15] (1e1000).
- **(ii) must-detect: a planted non-cancelling configuration fires.** P_abrupt: η_k = η_c for |x_k| ≤ 50, nothing else off-line (the
  untapered Y2 sketch). Admissibility checked by the §2.4 code. Search v ∈ 50 + [−2, 2] (step 0.005), L ∈ [8, L₁] (step ½), dlVP,
  δ = log 2, a = 1.5; certify the best in Arb by direct summation. Prediction: fires (an Euler–Maclaurin edge term of size e^{2η_c L}).
  If it does not fire, the control FAILS and the memo says the class cannot see a non-cancelling configuration.
- **(iii) must-pass: the core patch is non-firing on interior centres.** Direct Arb summation over ALL sites of Z_ε (c = 0) for
  𝒟 detectors at v ∈ {0, 0.37Δ, λ/2} and L ∈ {L₁/2, L₁}, dlVP and EFS₈, against the Poisson prediction Σ_off c ≈ a_j ℓ‖φ‖².
  Prediction: F ≤ 0 with relative agreement ≤ 10⁻² to the prediction.

### 5.2 Arm 2: the registered Turán crossover (§1a, R-10(ii))
V2's rule (v2_admiss.py functions copied verbatim): n_adm = min(n_local, n_HSW) for a vertical progression at depth 1 − β = ε, A = κ + ε;
V2-A: X_cross = n_adm/A. COMPUTED (tables.json; ε = ε₁ and 4ε₁):

| T | κ = ε/4, ε | κ = 8ε | κ = 0.1 | κ = 0.5 | κ = 1 | record V2-A |
|---|---|---|---|---|---|---|
| 1e100 | n_adm = 0 (no admissible progression) | n_adm 1/6, L_cross 49.9/74.9 | 15, 74.2/71.8 | 52, 51.9/51.5 | **70, L_cross 35.0/34.8 (IN band)** | 34.5–64.5 |
| 1e1000 | n_adm 0 / 1–2, L_cross ≥ 631 | 2/9, ≥ 701 | 168, ≥ 835 | 433, 433 | 616, 308 | 345–645 |

- **Predicted crossover X ≈ n_adm(L)/A:** in band only at 1e100 for κ ≳ 0.9 (L ≥ 35.0 ≤ L₁ = 43.5); nowhere in band at 1e1000.
- **Scoring (PLAN §1a, R-10(iii)):** a certified ∀Z∃d in Arm 2 at L ≥ L_cross is "classical Turán STOP (known)"; one at L < L_cross goes
  to bb as a presumptive error; either way nothing is claimed. A Turán lower bound that does not exceed Θ + B_on is not a firing.

### 5.3 Code regressions (outside W's space; R-6a)
- V-lat: my lattice-sum code on W1's functional (dq1/W1/w1_lattice.py) at γ₀ = 10¹³, η = 0.3, W1's L-grid: first negative L = 7.054,
  ratio 1.004 (dq1/W1/memo.md :108–114).
- DH by name: Λ_DH(3) = −κ_DH log 3 = −0.31209 (rk4/M/MEMO.md :77, :346). Y2's DH clusters (dq1/Y2/memo.md :324–345) belong to a
  function without an Euler product; every law of §3 uses Λ ≥ 0, which DH fails at n = 3, so they are refused by name, not evaluated.
- M-C: my F_𝒟 code at M-C's d₀ (dlVP, δ = log 2, L = 9.59, a = 1.5, T = 3·10¹²): +2374.606… alone, −30937.140… with the companion
  (rk4/M/out/mc.out), agreement to 10⁻⁶ relative.

### 5.4 DMV (R-6b, KT 5d, N-2)
Révész Thm 3 (wall2/F1/refs/2012.09045.txt :1036–1051, CITED-READ): for β₀ > max(θ, 0.999), 1 − β₀ < (1 − θ)/(40 log log γ₀), 0 < λ_R ≤ ⅔(1 − θ),
Y > max(A₁₀, 4 log log γ₀/(1 − θ)): Σ_{D(1+iγ₀,λ_R)∖ρ₀} e^{−Y(1−β)} + Σ_{D(1+2iγ₀,λ_R)} e^{−Y(1−β)} ≫ λ_R/(Y(1 − β₀)) − c₀, constants
"explicit absolute" but not stated; A₁₀ effective, not stated. So this is a **shape check only** (disclosed).
- **1e1000 (live for ζ, θ = 0):** all three depths satisfy β₀ > 0.999 and 1 − β₀ < 1/(40·7.7418) = 3.229e-3. Check, for Z_ε (c = 0):
  LHS ≥ λ_R/(Y(1 − β₀)) on λ_R ∈ [4Δ, ⅔], Y ∈ [30.97, 1/ε]. PASS = consistent in shape.
- **1e100 (vacuous for ζ: 1 − β ≥ 1.113e-3 > 10⁻³):** on the **named Beurling system of Diamond–Montgomery–Vorhauer** (BDV
  2004.11501, wall9/P/out/refs/BDV.txt :21–39: N(x) = ρx + O(x^θ) for any given θ ∈ (½, 1), realising only the dlVP region), with
  **θ = ¾**. Live depth ε_B := 5·10⁻⁴ (< min(10⁻³, ¼/(40·5.4392) = 1.149e-3)); the same patch rule at 1e100. Check on λ_R ∈ [4Δ, ⅙],
  Y ∈ [87.0, 1/ε_B]. PASS = consistent in shape. (c): RK-4's cluster case is recorded as forced clustering at the Beurling/DMV level only.

### 5.5 Quadrature rule (RULES 2fd49512) — W/w_quad.py, must give FAILS 0 before any certificate is used
At ≥ 3 points each, including small L: (1) c_η(φ; u) closed form (−2Re φ̂²) against direct ∫ of 2C_φ cosh cos, two-bump;
(2) Poisson: finite lattice sum of c_η at constant η against 4π‖φ‖²/Δ (2L < 2π/Δ); (3) the Ĝ_y bound of §4.2 against a direct numerical
Fourier transform (bound ≥ |exact|); (4) ∫e^{−τy}(cosh Ay − 1)dy closed form; (5) W₂ for both members; (6) POLE₀ = 2∫C_φ cosh(t/2) against
2φ̂(i/2)φ̂(−i/2) for random step functions; (7) the KLN t-integral bound against quadrature; (8) Ĥ(z) for h = y^ν/ν!·w against direct
integration; (9) the tail bound for the far sites against direct sums. And rk4/M/test_m0_lib_quadrature.py re-run: FAILS 0 (done, §0).

## 6. Budget re-price and the cell-count feasibility estimate (§1a; C-5)

| route | 1e100 | 1e1000 | vs 2× budget (1.44·10⁹ Arb evaluations at ~10 µs) |
|---|---|---|---|
| Brute Lipschitz cover of 𝒟's (v, L, δ, a) continuum against Z_ε (cell 6.9e-22 / 4.5e-30 in v; Lip ≈ a₁·2L·16e^{2η_cL}π/Δ) | 1.6·10⁵² cells | 3.8·10⁶⁹ cells | **INFEASIBLE** (both T, both arms): not used |
| Analytic route of §4 (y-covers, a-cover, pole sum, tail integrals, (R2) corners) + controls (direct sums ≈ 5·10⁵ sites × 6 detectors) | ≈ 6·10⁶ | ≈ 6·10⁶ | feasible (≈ 0.1 CPU-h) |

- So no T is dropped. The cover's infeasibility is why the continuum must be handled by bounds uniform in (φ, v); a witness certified
  only on samples is never read as ∃∀ (R-3a).
- **Budget:** ≤ 2 CPU-h; predicted use ≤ 0.5 CPU-h; stop and report at 4 CPU-h. ≤ 4 workers, BLAS threads 1. Disk < 20 MB.

## 7. DT-W scoring, STOP rules, and my registered prediction

**Scoring (PLAN §3, verbatim quantifier ∃∀).** For each arm, T, ε and member:
- **BARRIER** = (b) the target fires alone, CERTIFIED; Z_ε admissible, Arb; and the §4.4 inequality CERTIFIED for every family of the
  arm, i.e. F(d; Z_ε) ≤ 0 for EVERY d over the whole continuum. Arm 1 label: "Turán excluded (trimmed class)".
- **OPEN** = anything else: an inequality that does not close for some family (stated per family and per P), a void target, or a T-uniform
  attempt that fails (then the grid result is calibration). "Route closed for family F" is OPEN.
- **STOP** = any certified ∀Z∃d (a dual, a Farkas certificate, a proved lemma that every admissible Z is fired). Report to the lead in
  ≤ 8 lines, claim nothing; Arm 2 at or past L_cross: "classical Turán STOP (known)". The LP is not used at all: the analytic route
  needs no search, so no float solver status exists to misread (R-2).
- A per-T hit never decides an exclusion (5f): nothing here is an exclusion in any case.

**What a BARRIER would add beyond NG1 (C-10):** explicit R′ and tail, admissibility at the actual depth, the boundary and taper
detectors, all centres. **Scope (R-4):** method scope only; no claim on RK-4's full-𝒟 ∀P or V4 beyond the band; even a full BARRIER
covers only L ≤ L₁, 15–60% of RK-4's firing range L_hi. (6d) Any (R2) bite at L ≍ log T is classical-scale. **1c:** the barrier is Y2's
NG1 (a band-limited invisibility) made explicit; it is not an instance of O2‴, O-Fourier (dq1/S3/memo.md :733–735), orth2 Thm B/B′,
Cor O′ or the rank-1 lemma, and it claims no new mathematics beyond C-10's list.
**(Derived sign lost):** (i) avoided (no Lorentzian generating form). (ii): the detectors' positivity is the completion's (Γ_ℝ at heights
jT′); the prime-derived sign enters only as the one-signed prime term on 𝒟 and the cone, and through L₀ ≤ Q_ζ on S_L(κ). The barrier
shows that those positivity laws cannot see the band-limited structure of Z_ε; it supplies no sign.

**My registered prediction (written now; failable):**
- Arm 1, BARRIER at both T and all three depths for c = 0: **0.75** (c = λ: 0.65). The weakest link is Lemma W-P0 (c_pole). If
  c_pole > c_crit(dlVP) ≈ 11, the cone family is OPEN for dlVP (only), and the Arm-1 result is stated per P.
- Numbers: E_prof(L₁) ∈ [0.03, 0.15] (c = 0), [0.05, 0.4] (c = λ); c_pole ∈ [8, 11]; κ_N(dlVP, a = 1.5) ∈ [3, 6]; 𝒯(29.17) ≤ 10⁻³;
  E^{R2}/Θ_lo ≤ 10⁻³.
- Controls: (i) fires in the predicted L-ranges; (ii) fires at L ≤ 20; (iii) F ≤ 0 with Σ_off c within 1% of a_j ℓ‖φ‖²; regressions
  reproduce to the stated tolerances; DMV shape checks PASS.
- Arm 2: the same Z_ε is a BARRIER for Arm 1 ∪ (R2) with no STOP of any kind (0.7). Turán's guaranteed signal is predicted to stay
  below Θ + B_on everywhere in band, including past L_cross at 1e100.
- T-uniform claim over [10¹⁰⁰, 10¹⁰⁰⁰]: closes (0.5).
- bb's unaudited prior for comparison (PLAN): BARRIER ~0.5, OPEN ~0.35, NO-BARRIER ~0.1.

## 8. Files so far (W/, md5 first 8)
- w_tables.py 692fe23c → out_tables.txt c8855703, out/tables.json 5485e21d, out/tables.DONE. Pre-edit copies: w_tables_38fb34f9.py,
  out_tables_38fb34f9.txt, out/tables_38fb34f9.json (first version, Cor 2.3 artefact; §2.4).
- Planned (after the go): w_lib.py (W's functions, importing m0_lib), w_quad.py (§5.5), w_regress.py (§5.3), w_ctrl.py (§5.1, §5.4),
  w_barrier.py (§4), w_tunif.py (§4.5), MEMO.md.

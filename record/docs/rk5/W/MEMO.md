# RK-5 track W (FULL): a band-restricted ∃∀ barrier in the RK window frame, two arms: MEMO (rev 1)

Agent W, 2026-11-08. Same-session AI work.

**Revision 1 (lead's request; pre-edit copy MEMO_50463044.md).** §1.7 is added. It discloses two post-observation changes precisely:
the ρ-factor fix, with a cell-by-cell before/after table (Appendix A), and the direct cone certificate replacing the registered
reduction. It also flags WR-2(b)'s 0.97. No number or verdict elsewhere changed. **Not reviewed by bb and NOT an operator read-back. conjecture1_proved = False. Nothing
here is progress on RH, and nothing here excludes any zero.** A BARRIER below counts only after bb audits §4 (bb's standing
condition, REVIEW_RK5_W_PREREG ad89fc4a). Until then each one is a CANDIDATE BARRIER (method scope).

Binding:
- PLAN ff1616ad (KT-RK5 IN FORCE);
- W/PREREG.md 1e2e96ea (mtime 2026-11-07 16:37:02);
- W/PREREG_AMEND.md 27134d54 (17:26:13), which carries WR-1..WR-5 and the nits;
- bb G-6 GO ad89fc4a, relayed by the lead.

Labels: PROVED (argued here, unaudited) · CITED-READ (read at source this session, file:line) · CITED-RECORD (file:line) · CERTIFIED
(python-flint 0.9.0 Arb; prec 320 is set AFTER m0_lib's import and asserted in every script; both ends of every deciding
inequality) · COMPUTED (float) · FROM MEMORY (never load-bearing).

---

## 0. One screen

1. **Arm 1 = 𝒟 ∪ N-cone ∪ S_L(κ) off the cone (L ≤ 29.17): CANDIDATE BARRIER at both heights, all three depths and both profile
   members, uniformly over the whole continuum.**
   - It is held only for bb's §4 audit. It is calibration at two grid points: T-uniformity was not attempted (AMEND WR-3).
   - Label: **"BARRIER for 𝒟 ∪ cone ∪ S_L(κ) — Turán excluded (trimmed class)"**, for each of the two profile members:
     - c = 0 (Gaussian; no constant core: the core is the single target site, disclosed);
     - c = λ (erf-box core of half-width λ).
   - Every ε₁ result is **"admissible against the stated theorems"** (W-E1: the ε₁ margin over Littlewood (2.3) is 4.3e-4 / 3.2e-4
     relative, and its 21.233 is "communicated by the author").
   - The deciding inequality 2P(0)(E_prof + ρ_err) < κ_fam is CERTIFIED for every (T, ε, member, family, P). Its smallest slack is
     the cone family under dlVP: 3.90 (c = 0) and 3.10 (c = λ), at both heights (§4.9).
   - (b) The bare target fires alone (CERTIFIED) at every (T, ε), under all four P, as a 𝒟 member and directly as a cone member
     (§5.1).
   - Admissibility v3b PASSES every clause (§2).
2. **Arm 2 = Arm 1 ∪ (R2 with w = w₅, κ ∈ (0, 1], ν ≥ 2, X ∈ [4, 2L₁]): OPEN as registered. No STOP of any kind.**
   - The same Z_ε satisfies the (R2) barrier inequality for **2 ≤ ν ≤ 2·10⁴** (CERTIFIED, §4.7).
   - For ν > 2·10⁴ my bound on the pole and trivial-zero terms at heights jT′ does not close. That part of the registered box is
     OPEN. The PREREG put no cap on ν, which is a defect of mine (disclosed).
   - (R2) is NOT vacuous in band: the bare target fires alone at every (T, ε) (§5.2).
   - No ∀Z∃d was found or proved, so there is no "classical Turán STOP", including past the registered crossover (L_cross ≈ 35.0 at
     1e100, κ = 1).
3. **Controls.**
   - (ii) The planted abrupt-edge patch fires at all 6 (T, ε) (CERTIFIED).
   - (iii) The core patch is non-firing, with S_off within 0.2% of ℓ‖φ‖².
   - WR-2(a): the toy test passes, max ratio 0.71 ≥ 0.3, so it is failable.
   - WR-2(b): the bound holds on all 288 in-space direct sums, at worst 0.967 of the bound.
   - DMV: the Révész shape check passes at 1e1000 (min ratio 1.34).
   - Regressions: M-C, V-lat and DH reproduce.
   - Quadrature: FAILS 0, and the shared library's test gives FAILS 0.
   - The **1e100 named-Beurling DMV check was NOT performed as registered.** Its λ_R range [4Δ, ⅙] is empty, because
     4Δ = 0.22 > ⅙. This is a registration defect; I do not count it as a pass, and it goes to bb.
4. **Corrections found in my own registered text (disclosed, §1):**
   - AMEND's cone reduction "cert_N = cert_𝒟" is not exact (E_4 against E_{κ_tb}). I replaced it by a direct cone certificate.
   - ρ_err needed the factor 2P(0); this is immaterial.
   - The ν cap was missing.
   - The 1e100 DMV range was empty.
5. **Cost:** ≈ 0.5 CPU-h of the 2 allowed; ≤ 4 workers; disk 0.8 MB. No process is left running.

## 1. What ran, in order, and every deviation

Everything below ran after the GO. Before the PREREG, only the allowed tables ran (PREREG §0).

| # | script (final md5) | what | result |
|---|---|---|---|
| 1 | rk4/M/test_m0_lib_quadrature.py 025703a1 (m0_lib da786b9f) | shared-library regression | **FAILS 0** (58 OK) |
| 2 | w_quad.py bad90cfc → out/quad.out 38cec77d | items (1)–(10) of PREREG §5.5 + AMEND WR-2(a) | **FAILS 0** |
| 3 | w_regress.py f84bf5cd → out/regress.out 86b7b4bc | M-C, V-lat, DH | all PASS |
| 4 | w_tables.py v3b 7440eb0b → out_tables.txt e41635b3, out/tables.json 4427d2e8 | admissibility v3b (AMEND W-A1/W-A2) | all clauses PASS |
| 5 | w_barrier.py e4821484 → out/barrier.out e5c73c3c / .json 3c5777f8 | the §4 decider | Arm 1 all PASS; (R2) PASS for ν ≤ 2·10⁴ |
| 6 | w_sums.py 9becbb7d → out/sums.out 93c02607 / .json d8773350 | WR-2(b), (iii), the Xibar check (4 workers) | all PASS |
| 7 | w_ctrl.py b0c25c14 → out/ctrl.out df5ea6a6 / .json 8c421f8b | (i), (i′), (ii), DMV | all PASS, except the 1e100 DMV, which was NOT PERFORMED |

**Deviations and code fixes (pre-edit copies kept where a version ran to output):**

1. **w_lib.py.**
   - The first version took the floors of 10⁶⁰·η and 10⁶⁰·4π/ℓ through `float`, which loses digits. Its exact-rational asserts
     stopped it before any output, so no copy exists.
   - Fixed: Arb `floor().unique_fmpz()`.
   - φ̂ was then rewritten in the entire form φ̂(w) = 2iδ·sin(wM)·sinc(wδ/2), because a ball containing w = 0 gave NaN at the
     v = R′ centre. Pre-edit copy: w_lib_85f27ed2.py.
   - Quadrature item (1) tests the new form, rel ≤ 4e-32.
2. **w_quad.py.** The first run FAILED item (1) because the TEST had a sign error in one linear piece of C_φ. On [2L−2δ, 2L−δ] the
   piece is −(t − (2L − 2δ)). The library was right, and the test was fixed.
   - That first version was overwritten without a copy (disclosed). Its log was overwritten too. The FAIL is recorded here only.
   - The second run (out/quad_run1.out) showed the NaN of item 1 above.
3. **w_tables.py.**
   - v3 (pre-edit copy w_tables_692fe23c.py) added the Lemma 2.1 chain, the Lemma 2.2 sum form, the worst-centre count ⌊2h/Δ⌋ + 1,
     the constant 4.7098 and an r-grid from ε.
   - v3a (copy w_tables_b989d468.py, output out_tables_b989d468.txt) gave a false Lemma 2.2 "1.042" at 1e1000, ε₁. Both sides of
     Lemma 2.2 decrease in r, and the first arithmetic cell compared LHS(r₀ = ε) with RHS(r₁).
   - v3b uses a geometric grid r_i = ε·1.002^i.
4. **w_barrier.py.**
   - Rev 1 (copy w_barrier_7de4b362.py, outputs barrier_7de4b362.*) gave a false (R2) FAIL at 1e100. It multiplied one sup of the
     taper bound Gb over [0.3, 2L₁], which is dominated at y ≈ 0.3, by the whole kernel mass.
   - Rev 2 splits it as Gb_lo on [0.3, 1] and Gb_hi on [1, 2L₁]. This is the same registered bound, evaluated less lossily.
   - Rev 3 (copy w_barrier_f03cca2c.py) charges ρ_err with the factor 2P(0) as well. The slacks are unchanged to 3 significant
     figures.
5. **w_ctrl.py.**
   - The first run (copy w_ctrl_55b719a4.py) completed (i) and (i′), then crashed in (ii) on numpy's float repr.
   - The fix is `str(float(·))`, and the full re-run reproduced (i) and (i′).
6. **Defects in my registered text** (none changes a registered threshold after seeing data; each makes a claim weaker):
   - (a) AMEND WR-5's cone reduction "cert_N = cert_𝒟" is not exact. race_K uses E_lower(·, κ_tb) with κ_tb = 4/√(2δ) ≤ 4, while the
     cone law uses E_4 ≥ E_{κ_tb}. So cert_N ≤ cert_𝒟, by a quantity of order 10⁻⁴⁹. I certified F_N directly instead (§4.6).
   - (b) The registered (R2) box had no cap on ν. The decider closes only for ν ≤ 2·10⁴ (§4.7), so Arm 2 is OPEN as registered.
   - (c) PREREG §5.4's 1e100 range λ_R ∈ [4Δ, ⅙] is empty.
   - (d) PREREG §4.3's Tail₀ estimate (1e-5) was wrong. AMEND WR-1 fixed the method before the run, and the computed
     𝒯 = 4.72e-4 matches bb's figure.

### 1.7 Post-observation changes, disclosed precisely (rev 1, at the lead's request)

**(1) The ρ-factor fix.**
- **What was registered.** PREREG §4.1 and §4.4 state the barrier inequality as 2P(0)·E_prof(L) + ρ_err/‖φ‖² < κ_fam. The factor 2P(0)
  multiplies E_prof only, which was a slip in my own text.
- **What is correct.** Proposition W-R (§4.4) charges ±(E_prof + ρ_err)‖φ‖² to each of the P(0)-weighted height terms and to each of
  the two lattices. So the correct inequality is 2P(0)(E_prof + ρ_err) < κ_fam.
- **What ran.**
  - Rev 2 of w_barrier.py (pre-edit copy w_barrier_f03cca2c.py; outputs out/barrier_f03cca2c.json 06b1d16d and
    out/barrier_f03cca2c.out e5c73c3c) evaluated the registered form.
  - Rev 3 (w_barrier.py e4821484; outputs out/barrier.json 3c5777f8 and out/barrier.out e5c73c3c) evaluates the correct, stronger
    form.
  - The two .out files are byte-identical: they print slacks to 3 significant figures, and the label text was not changed. The
    .json files differ.
  - Rev 1 (w_barrier_7de4b362.*) is the earlier (R2) bookkeeping version; its window-family rows are identical to rev 2's.
- **The comparison** (Appendix A; also out/rho_fix_table.md 4698be53).
  - All **144 cells** (2 T × 2 members × 3 ε × 4 P × 3 families) were compared.
  - The maximum |slack before − slack after| is **2.76e-5**, at 1e1000, c = λ: there ρ_err ≤ 1.84e-6 and 2P(0) − 1 ≤ 15.
  - **No verdict changed** (144/144 PASS before and after).
  - The minimum slack is 3.101575 after the fix (1e100, c = λ, 2ε₁, dlVP, cone; 3.1015750561849735) and 3.1015750561849798 before it, a difference of 6e-15.
- **The effect** of the change is to make the certified inequality stronger, i.e. harder to pass.

**(2) Certifying F_N directly instead of the registered cone reduction.**
- **What was registered.** AMEND WR-5, "Fire-alone status ... N-cone (PROVED reduction)", reads: "for the two-bump with δ ≥ ½
  (κ = 4/√(2δ) ≤ 4), cert_N = cert_𝒟 and M_a ≤ tb_Ma, so F_N ≥ F_𝒟. A certified 𝒟 firing at δ = log 2 is therefore a certified cone
  firing."
- **Why it is not exact.**
  - cert_𝒟 is race_K's cert. It uses E_lower(jT′, L, κ_tb) with κ_tb = tb_kappa(δ) = 4/√(2δ) (= 3.397 at δ = log 2).
  - cert_N (Theorem M-N, the cone law) uses E_4 = E_lower(jT′, L, 4).
  - E_lower is increasing in κ (m0_lib :44–52: the t2 term is ∝ κ², and pole_ratio is increasing in κ), so E_4 ≥ E_{κ_tb} and
    cert_N ≤ cert_𝒟.
  - The difference is Σ_{j≥1}a_j(E_4 − E_{κ_tb})·2δ. At these heights it is of order 10⁻⁴⁹, but it is not zero.
  - So the registered identity "cert_N = cert_𝒟" is false, and "F_N ≥ F_𝒟" does not follow from it as stated.
  - The correct inequality is F_N ≥ F_𝒟 − Σ_{j≥1}a_j(E_4 − E_{κ_tb})‖φ‖² + (U_𝒟 − U_N), with U_𝒟 − U_N ≥ 0 because M_a ≤ tb_Ma.
- **What was done.** For each of the 24 (T, ε, P) firing detectors found by §5.1(i), F_N was certified directly in Arb (w_ctrl.py;
  out/ctrl.out df5ea6a6):
  - cert_N with E_4 (κ = 4) exactly as the cone law states it;
  - U computed with tb_Ma, a certified upper bound of M_a, so U ≥ U_N;
  - the target's cross-height tiny term;
  - the target pair's contribution.
  This gives a lower bound on F_N. All 24 are > 0, and equal F_𝒟 to 10 digits.
- **Why the direct certificate is stronger, not weaker.** It evaluates the registered cone law itself (Theorem M-N with E_4) at the
  registered detector. The reduction's identity is not needed at all. The registered reduction would have implied the cone firing
  only through a false identity; the direct certificate implies it from the cone law's own definition.
- **bb rules on whether this substitution stands** (it is post-observation: I found the inexactness while writing §4.6, after the
  sums had run).

**(3) WR-2(b)'s maximum ratio is 0.9666, close to 1.**
- **Where it occurs.** T = 1e1000, member c = 0, centre v = 0, two-bump δ = log 2:
  - D(0) = 0.074508268597 against E_prof‖φ‖² = 0.077084443, for every L tested (4, L₁/2, L₁);
  - also at v = 0.37Δ, with D = 0.074508268509.
- **Next highest.**
  - 0.9542: 1e1000, c = 0, v = 0, cone member δ = 0.5.
  - 0.8902: 1e100, c = 0, v = 0, δ = log 2.
  - The c = λ maxima are 0.254 (1e1000) and 0.240 (1e100).
- **Why it is near 1 (structural, PROVED in outline).**
  - At the centre the m = 0, small-y part dominates both D(0) and E_prof: Ĝ_y(y) ≈ (y²η_c²/2)W₂e^{−y²λ²/8}, which is real and
    positive.
  - D(0) ≈ (2/Δ)·2∫C_φ(y)Ĝ_y(y)dy, while E_prof‖φ‖² replaces C_φ(y) by its bound ‖φ‖² = C_φ(0).
  - For the two-bump, C_φ(y) = C_φ(0)(1 − |y|/δ) near 0, and the weight lives at |y| ≲ 2√2/λ = 0.020 (1e1000) or 0.062 (1e100).
  - So the ratio is ≈ 1 − O(1/(λδ)). It is closer to 1 at larger T (λ = 3√ℓ grows), and smaller for smaller δ (0.954 at δ = 0.5).
  - This matches the observed 0.967 / 0.954 / 0.890.
- **Validity.** The bound is a proved upper bound (|C_φ| ≤ ‖φ‖²), and the 3.4% gap is that structural one. The ratio would reach 1
  only for C_φ ≡ C_φ(0) on |y| ≲ 1/λ, which is impossible for an L²-normalised window with jumps.
- **Why it does not affect any verdict.** The margins are 2P(0)·E_prof ≤ 0.9–1.7 against κ ≥ 4.79, so even an E_prof of twice the
  certified value would leave every slack ≥ 2.2. The flag concerns the tightness of the bound only.

## 2. The configuration Z_ε and its admissibility (v3b)

- **Data** (PREREG §2.2 + AMEND W-H1):
  - Δ_q = ⌊10⁶⁰·4π/ℓ⌋/10⁶⁰; λ = 3√ℓ; x_k = kΔ_q for |k| ≤ K;
  - η_0 = ½ − ε exactly; η_k = ⌊10⁶⁰η_cΨ̃(x_k)⌋/10⁶⁰ (certified floors);
  - off-line zeros ½ ± η_k + i(T + x_k) and their conjugates, multiplicity 1;
  - the far field is on the line: ζ's zeros up to γ_J (its last ordinate ≤ 3·10¹²), then the HSW-steered rule of §4.8.
- **Sizes:**
  - 1e100: K = 7879 (c = 0) / 8558 (c = λ), so 2K + 1 = 15 759 / 17 117 sites; R′ = 433.49 / 470.84.
  - 1e1000: K = 251 890 / 251 889 / 251 888 (c = 0, ε₁/2ε₁/4ε₁) and 273 592 / 273 592 / 273 591 (c = λ); R′ = 1375.8 / 1494.3.
- **Admissibility v3b (out_tables.txt e41635b3).** Every clause PASSES at both heights, for all 12 (member, ε):

| clause (source, CITED-READ) | 1e100 worst | 1e1000 worst |
|---|---|---|
| zero-free regions (2.1)–(2.4) at T − R′ − 1 (Bellotti 2311.05136 :236–265) | PASS | PASS |
| KLN Table 1, 20 rows (2101.12263 :1474–1500) | PASS (e.g. σ₀ = 0.96: 469 ≤ 1.3e19) | PASS |
| Bellotti 2405.12545 Table 2 + 2311.05136 Thm 1.2 (σ ≥ 0.985) | PASS (N_Z/bound ≤ 1.8e-5) | PASS (≤ 2.4e-6) |
| Lemma 2.1, n(r, 1 + it) (2405.12545 :253–262) | 0.463 | 0.403 |
| Lemma 2.1 chain, n(2r, 1 + r + it) | 0.602 | 0.562 |
| Lemma 2.2 sum form (constant 4.7098) | 0.630 | 0.704 |
| Cor 2.3, r < ½ | 0.467 | 0.458 |
| HSW (§4.8, PROVED) | excess ≤ E(γ_J) + 2 ≤ 34.67 | ≤ 250.37 |

## 3. The classes (as PREREG §3 + AMEND; recalled only)

- **Window families.**
  - 𝒟: race_K, with all off-line pairs of Z at all heights.
  - N-cone (κ = 4): the M-N law, with U_N = a₀(M_a/a)Xi0_up(a) + Σ_{j≥1}a_j(M_a/a)Xibar(a, jT′).
  - S_L(4) off the cone (L ≤ 29.17): any law a₀L₀ + Σ_{j≥1}a_j(ℓ_j − E_4)‖φ‖² − A₁Σw⁺ − a₀Σw⁻ with L₀ ≤ Q_ζ (PT Cor 1).
  - Common parameters: P ∈ {dlVP, Fejér K₄, EFS₄, EFS₈}, a ∈ [0.75, 1.5], every base height T′ ≥ 3·10¹², every centre.
  - The pair kernel is c_η(φ; u) = 2∫C_φ(y)cosh(ηy)cos(uy)dy.
- **(R2), Arm 2:**
  - F_R2 = Σ_j a_jRe Σ_{Z off}Ĥ(ρ − s_j) − B_on − Θ, with Θ = Σ_j a_jRe[Ĥ(1 − s_j) − Σ_{k≥1}Ĥ(−2k − s_j)];
  - h = y^ν/ν!·w₅(y/X), with w₅ the quintic smoothstep cut-off on [0.9, 1].

## 4. The lemmas, in full (PROVED, unaudited; numbers CERTIFIED). bb's standing condition: audit before any BARRIER counts

Notation:
- T is the patch height, ℓ = log(T/2π), Δ = Δ_q, λ = 3√ℓ.
- The profile is η̃(x) = η_cΨ̃(x), with Ψ̃ = e^{−x²/λ²} (c = 0) or Ψ̃ = Ψ_{c,λ}/Ψ_{c,λ}(0) with
  Ψ_{c,λ}(z) = (λ√π)⁻¹∫_{−c}^{c}e^{−(z−s)²/λ²}ds (c = λ). In both cases 0 < Ψ̃ ≤ 1, Ψ̃ is even and decreasing in |x|, Ψ̃(0) = 1, and
  η_c = ½ − ε ≤ ½.
- φ is real and supported in [−L, L]; C(y) = C_φ(y) = ∫φ(x)φ(x + y)dx, so |C| ≤ ‖φ‖² (Cauchy–Schwarz), C is even, and
  supp C ⊂ [−2L, 2L].
- φ̂(w) = ∫φ(x)e^{−iwx}dx.

### 4.1 Lemma W-1 (the pair kernel)

**Statement.** A zero ρ = ½ + iτ_ρ, with τ_ρ := (γ_ρ − t) − i(β_ρ − ½), contributes H(τ_ρ) := φ̂(τ_ρ)φ̂(−τ_ρ) to the Weil form W_t(φ)
(rk3/H Lemma H1, CITED-RECORD). Then:
- H(τ) = ∫C(y)e^{−iτy}dy;
- a pair ½ ± η + i(t + u) contributes c_η(u) := H(u − iη) + H(u + iη) = 2∫C(y)cosh(ηy)cos(uy)dy;
- for odd φ, c_η(u) = −2Re[φ̂(u − iη)²];
- c_0(u) = 2|φ̂(u)|² ≥ 0.

**Proof.**
- φ̂(τ)φ̂(−τ) = ∫∫φ(x)φ(x′)e^{−iτ(x−x′)} = ∫C(y)e^{−iτy}dy, with y = x − x′.
- Since C is even, the two exponentials combine: H(u − iη) + H(u + iη) = ∫C(y)(e^{−ηy} + e^{ηy})e^{−iuy}dy = 2∫C cosh(ηy)cos(uy).
- **Odd φ.** Here φ̂(−w) = −φ̂(w), so H(w) = −φ̂(w)². Reality gives conj φ̂(u − iη) = φ̂(−u − iη) = −φ̂(u + iη), hence
  φ̂(u + iη)² = conj(φ̂(u − iη)²). ∎
- **Quadrature item (1).** Against direct ∫ at (L, δ, η, u) = (1, 0.3, 0.2, 0.7), (5, log 2, 0.45, 2.3), (12, ½, 0.49, 0.1): rel ≤ 6e-32.

### 4.2 Lemma W-2 (the Poisson split; the taper error E_prof)

**Statement.** For every real φ supported in [−L, L] with 2L < 2π/Δ, and every v ∈ ℝ:

  Σ_{|k|≤K} c_{η_k}(x_k − v) = 𝒮(v) + Σ_{|k|≤K} c_0(x_k − v) + R, with |𝒮(v)| ≤ E_prof(L)‖φ‖² and |R| ≤ ρ_err‖φ‖²,

where 𝒮(v) := Σ_{k∈ℤ}[c_{η̃(x_k)} − c_0](x_k − v), E_prof(L) := (2/Δ)Σ_{m∈ℤ}∫_{−2L}^{2L}|Ĝ_y(2πm/Δ − y)|dy, G_y(x) := cosh(η̃(x)y) − 1, and
ρ_err := 16L cosh(L)·[(2K + 1)·10⁻⁶⁰ + 2Σ_{k>K}η̃(x_k)].

**Proof.**
1. **R** collects two things: the rounding of η_k (at most 10⁻⁶⁰ for 0 < |k| ≤ K, and 0 at k = 0), and the profile sites |k| > K
   that Z_ε places on the line (η̃ < 10⁻⁴⁰ there). Since η ↦ c_η(u) is C¹ with
   |∂_ηc_η(u)| = |2∫C(y)y sinh(ηy)cos(uy)dy| ≤ 4‖φ‖²∫_0^{2L}y sinh(y/2)dy = 4‖φ‖²[4L cosh L − 4 sinh L] ≤ 16L cosh(L)‖φ‖² for η ≤ ½,
   the mean value theorem gives the bound. The tail Σ_{k>K}η̃(x_k) is bounded by a geometric series: Gaussian for c = 0, and via
   erfc(z) ≤ e^{−z²} for c = λ. Quadrature item (9) checks this against direct sums.
2. **The function.** f(x) := [c_{η̃(x)} − c_0](x − v) = 2∫C(y)G_y(x)cos((x − v)y)dy is entire in x and decays like η̃(x)², so
   Poisson summation applies: Σ_k f(kΔ) = (1/Δ)Σ_m f̂(2πm/Δ).
3. **Its Fourier transform.** With cos = (e^{i·} + e^{−i·})/2, f̂(ω) = ∫dy C(y)[e^{−ivy}Ĝ_y(ω − y) + e^{ivy}Ĝ_y(ω + y)]. Since C and G
   are even in y, |f̂(ω)| ≤ 2∫_{−2L}^{2L}|C(y)||Ĝ_y(ω − y)|dy ≤ 2‖φ‖²∫_{−2L}^{2L}|Ĝ_y(ω − y)|dy. Summing over m gives the claim. ∎
4. **Properties.** The bound is uniform in v ∈ ℝ, in every φ supported in [−L, L], in ε (via η_c ≤ ½ in Lemma W-3) and in the
   height term j. It is increasing in L, so E_prof(L₁) bounds every L ≤ L₁. The m = 0 term (ω = 0, frequency y) is the material one,
   and it is included.

### 4.3 Lemma W-3 (contour shift)

**Statement.** For every τ ≥ 0 and real y, ω:

  |Ĝ_y(ω)| ≤ W₂·e^{−|ω|τ}·(cosh(|y|η_c e^{τ²/λ²}) − 1),

with W₂ := ∫Ψ̃² dx: W₂ = λ√(π/2) for c = 0, and W₂ ≤ ∫Ψ̃ = 2c/Ψ_{c,λ}(0) = 2λ/erf(1) for c = λ.

**Proof.**
- **(a)** |η̃(x − iτ)| ≤ η_c e^{τ²/λ²}Ψ̃(x) for real x.
  - c = 0: |e^{−(x−iτ)²/λ²}| = e^{−(x²−τ²)/λ²}.
  - c = λ: |Ψ_{c,λ}(x − iτ)| ≤ (λ√π)⁻¹∫_{−c}^{c}|e^{−(x−s−iτ)²/λ²}|ds = e^{τ²/λ²}Ψ_{c,λ}(x).
- **(b) The shift is legitimate.** G_y is entire. On the strip |Im x| ≤ τ, (a) gives η̃ → 0 as |Re x| → ∞, uniformly, and so
  |G_y| ≤ cosh(|y||η̃|) − 1 → 0 with Gaussian decay. For ω ≥ 0 (and symmetrically for ω < 0), Cauchy's theorem gives
  Ĝ_y(ω) = ∫G_y(s − iτ)e^{−iω(s−iτ)}ds = e^{−ωτ}∫G_y(s − iτ)e^{−iωs}ds.
- **(c) The bound.** From the power series, |cosh w − 1| ≤ cosh|w| − 1. For u ∈ [0, 1], cosh(Au) − 1 ≤ u²(cosh A − 1), because
  (cosh(Au) − 1)/u² = Σ_{k≥1}A^{2k}u^{2k−2}/(2k)! is increasing in u. With u = Ψ̃(s) and A = |y|η_c e^{τ²/λ²},
  ∫|G_y(s − iτ)|ds ≤ (cosh A − 1)∫Ψ̃² = W₂(cosh A − 1). ∎

**Evaluation (CERTIFIED, w_lib.E_prof).**
- **m = 0.** E_prof ⊃ (2/Δ)·2∫_0^{2L}|Ĝ_y(y)|dy. y ∈ [0, 2L₁] is covered by 4000 cells, 2000 of them on [0, ½]. On each cell τ is
  fixed: a float choice minimising the bound at the midpoint (any τ ≥ 0 is valid). The integral then has the closed form
  ∫e^{−τy}(cosh(Ay) − 1)dy = ½[e^{(A−τ)y}/(A − τ) − e^{−(A+τ)y}/(A + τ)] + e^{−τy}/τ (and sinh(Ay)/A − y at τ = 0). Quadrature item
  (4): rel ≤ 2e-94.
- **m ≠ 0.** τ₁ = λ and |2πm/Δ − y| ≥ |m|2π/Δ − 2L, so the m ≠ 0 part is
  ≤ (2/Δ)·4L·W₂(cosh(2Lη_c e) − 1)·2e^{−λ(2π/Δ − 2L)}/(1 − e^{−2πλ/Δ}). It is ≤ 1e-478 at 1e100 and ≤ 1e-64070 at 1e1000.
- **Item (3)** checks the pointwise bound against a direct numerical Fourier transform, at 3 points per member.

| T | member | E_prof(L₁) (CERTIFIED upper) | PREREG ESTIMATE ℓ/(2λ²) = 1/18 |
|---|---|---|---|
| 1e100 | c = 0 | 0.0558468 | 0.0556 |
| 1e100 | c = λ | 0.1057536 | — |
| 1e1000 | c = 0 | 0.0556047 | 0.0556 |
| 1e1000 | c = λ | 0.1052950 | — |

### 4.4 Proposition W-R (reduction to a detector-only margin; window families)

**Statement.** For every detector d of §3's window families, F(d; Z_ε) ≤ −(U(d) − cert(d)) + 2P(0)(E_prof(L) + ρ_err)‖φ‖².

**Proof.**
- F = cert − U − Σ_j a_j Σ_{pairs of Z_ε} c(height-j offsets).
- Z_ε's off-line pairs form two lattices: the patch at height T and its conjugate at −T.
- Each height term j (weight a_j, look-height jT′) sees each lattice at some offset v ∈ ℝ. By Lemma W-2, each sum is
  ≥ −(E_prof + ρ_err)‖φ‖² + Σ c_0, and Σ c_0 ≥ 0 is dropped.
- Summing over j, with Σ_j a_j = P(0), and over the two lattices gives the factor 2P(0).
- The far field and ζ's low zeros are on the line, so they enter only through U. ∎

**Corollary.** A BARRIER for a window family follows from (b), admissibility, and κ_fam > 2P(0)(E_prof + ρ_err), where
κ_fam := inf_d (U − cert)/‖φ‖².

### 4.5 The margins κ_fam (PROVED; constants CERTIFIED by a-covers and (a, δ)-covers)

- **Lemma W-J (common j ≥ 1 part).**
  - For every real BV φ: M_a(φ)/a ≥ 2‖φ‖². (Plancherel: 2π‖φ‖² = ∫|φ̂|² ≤ M_a∫du/(u² + a²) = πM_a/a.)
  - So U_j = a_j(M_a/a)[1/da + da/e + ½ℓ_j + 1/(jT′)] ≥ a_j‖φ‖²[2(1/da + da/e) + ℓ_j].
  - Since cert_j = a_j(ℓ_j − E_4)‖φ‖² with E_4 ≥ 0 (each term of m0_lib.E_lower is ≥ 0), U_j − cert_j ≥ 2(1/da + da/e)a_j‖φ‖².
  - On da = a − ½ ∈ [¼, 1] the minimum is 2(1 + 1/e) = 2.7358. ∎
- **Lemma W-D (𝒟).**
  - With M = tb_Ma = 16(1 + a²δ²/4) and ‖φ‖² = 2δ:
    U − cert ≥ Σ_{j≥1}a_j[(M/a)(1/da + da/e) + ℓ_j(M/(2a) − 2δ)] + a₀[(M/a)Xi0_up(a) + 2I_{1/2}² + |Ω(0)|2δ].
  - Drop the terms ℓ_j(M/(2a) − 2δ) ≥ 0 (since M/(2a) ≥ 16/3 > 2δ) and 2I_{1/2}² ≥ 0. Then
    κ_𝒟 ≥ [A₁(1/da + da/e) + a₀Xi0_up(a)]·M/(2aδ) + a₀|Ω(0)|.
  - CERTIFIED by a 60 × 60 ball cover of (a, δ). ∎
- **Lemma W-P0 (the cone pole constant).**
  - **Statement.** For every φ ∈ N_L(4): POLE₀(φ) ≤ c_pole‖φ‖², where c_pole = 4[2 sinh(½ log 2) + 8·Σ_{n≥2}cosh(½log(n+1))·log²(1 + 1/n)/4]
    = **9.58237686** (CERTIFIED).
  - **(i) POLE₀ = 2∫C(t)cosh(t/2)dt = 4∫_0^{2L}C(t)cosh(t/2)dt.** POLE₀ = 2φ̂(i/2)φ̂(−i/2) = 2(∫φe^{x/2})(∫φe^{−x/2})
    = 2∫∫φ(x)φ(x′)e^{(x−x′)/2}, and C is even. Quadrature item (6) checks this on random step functions.
  - **(ii) C is Lipschitz with constant Lip ≤ 8‖φ‖².** |C(t + h) − C(t)| ≤ ‖φ‖_∞∫|φ(y + h) − φ(y)|dy ≤ ‖φ‖_∞Var(φ)|h|. For a
    compactly supported BV function, ‖φ‖_∞ ≤ Var/2. And Var ≤ 4‖φ‖. So Lip ≤ Var²/2 ≤ 8‖φ‖².
  - **(iii) The pieces.** On [0, log 2], C ≤ C(0) = ‖φ‖², and ∫_0^{log 2}cosh(t/2) = 2 sinh(½ log 2) = 0.70711. On each gap
    (log n, log(n + 1)), n ≥ 2, the cone gives C ≤ 0 at both ends, so C⁺(t) ≤ Lip·dist(t, {log n, log(n+1)}). Hence
    ∫_gap C⁺cosh(t/2) ≤ Lip·cosh(½log(n+1))·g_n²/4, with g_n = log(1 + 1/n) and ∫_0^g min(s, g − s)ds = g²/4. Beyond t > 2L, C = 0.
  - **(iv) The sum.** Exact Arb for n ≤ 2·10⁶ (0.2107074), plus the tail ≤ ¼Σ_{n>N₀}(n^{−3/2} + ½n^{−5/2}) ≤ (2/√N₀ + N₀^{−3/2}/3)/4
    = 3.54e-4. (Uses cosh(½ log(n+1)) ≤ √(n+1) ≤ √n + 1/(2√n) and log²(1 + 1/n) ≤ 1/n².) ∎
  - bb's panel figure: 9.5767. Mine is a valid upper bound, 0.06% larger, with the tail included.
- **Lemma W-N (the cone margin).**
  - **Statement.** κ_N = 2A₁(1/da + da/e) − a₀(c_pole + Ω(0) − 2Xi0_up(a)).
  - **Proof.** cert₀ = a₀(POLE₀ + Ω(0)‖φ‖²) ≤ a₀(c_pole + Ω(0))‖φ‖² by W-P0. U₀ = a₀(M_a/a)Xi0_up(a) ≥ 2a₀Xi0_up(a)‖φ‖², by W-J's
    inequality and Xi0_up > 0 on the box (CERTIFIED minimum 0.6258). Combine with W-J. ∎
  - The worst a is 1.5; the a-cover has 300 ball cells.
- **Lemma W-S (S_L(κ) off the cone; the explicit j = 0 tail; AMEND WR-1).**
  - **(i) cert_S ≤ a₀Q_ζ(φ) + Σ_{j≥1}a_j(ℓ_j − E_4)‖φ‖².** The liabilities A₁Σw⁺ + a₀Σw⁻ ≥ 0 are dropped, and L₀ ≤ Q_ζ.
  - **(ii) Q_ζ(φ) ≤ (M_a/a)Xi0_up(a) + Tail₀(φ).**
    - By the Weil explicit formula at height 0, Q_ζ = Σ_ρ H(γ_ρ − i(β_ρ − ½)) over ALL zeros of ζ.
    - On-line zeros: H = |φ̂(γ)|² ≤ M_a/(a² + γ²) = (M_a/a)Re 1/(½ + a − ρ). Every zero has Re(½ + a − ρ) > 0, so
      Σ_on ≤ (M_a/a)Σ_ρ Re 1/(½ + a − ρ) = (M_a/a)Re ξ′/ξ(½ + a) ≤ (M_a/a)Xi0_up(a) (m0_lib, CITED-RECORD).
    - Off-line zeros occur only at |γ| > H₀ = 3·10¹² (Platt–Trudgian, CITED-READ). For η = |β − ½| ≤ ½, |φ̂(u ∓ iη)| ≤
      Var(φe^{±η·})/|u| ≤ e^{ηL}(Var φ + η‖φ‖₁)/|u| ≤ e^{ηL}(4 + √(L/2))‖φ‖/|u|, using ‖φ‖₁ ≤ √(2L)‖φ‖. So
      |H| ≤ e^{(2β−1)L}(4 + √(L/2))²‖φ‖²/γ².
    - Counting the quartet (β, 1 − β, ±γ) gives Tail₀ ≤ 4(4 + √(L/2))²‖φ‖²·Σ_{β>½,γ>H₀}e^{(2β−1)L}/γ².
  - **(iii) The sum Σ ≤ 𝒯(L).**
    - Write e^{(2β−1)L} ≤ e^{(2σ₁−1)L} + ∫_{σ₁}^{β}2Le^{(2σ−1)L}dσ, with σ₁ = 0.60. Then
      Σ_{β>σ,γ>H₀}γ^{−2} = 2∫_{H₀}^∞N(σ, t)t^{−3}dt (by parts, using N(σ, H₀) = 0 for σ > ½).
    - Bound N(σ, t) ≤ min(N⁺(t), KLN row σ_i(t)) pointwise for σ ∈ [σ_i, σ_{i+1}), and N(σ, t) ≤ N⁺(t) for σ < 0.6. Both bounds are
      valid upper bounds and increasing in t.
    - The t-integrals use an 8000-cell u = log t cover with an upper-end cell bound, plus a closed-form tail beyond u = 400 (item (7)).
  - **Values (CERTIFIED).** 𝒯(L_S) = 4.7166e-4 at L_S = ½log(2.169·10²⁵) = 29.1694. So Tail₀ ≤ 0.11534‖φ‖² and
    κ_S = 2A₁(1/da + da/e) − a₀·0.11534. ∎
  - **The band.** L ≤ 29.17 is the Platt–Trudgian Cor 1 range (CITED-READ :141–152). S_L(κ) off the cone with L > 29.17 is not in
    the class.

| P | P(0) | κ_𝒟 ≥ | κ_N ≥ | κ_S ≥ | bb's κ_S (WR-1) |
|---|---|---|---|---|---|
| dlVP | 8 | 99.20 | **4.794** | 13.32 | 13.3 |
| Fejér K₄ | 5 | 64.02 | 7.977 | 10.82 | 10.8 |
| EFS₄ | 4.6427 | 59.28 | 7.000 | 9.844 | 9.85 |
| EFS₈ | 7.9727 | 103.46 | 16.10 | 18.95 | 19.0 |

### 4.6 The cone reduction (corrected) and the direct cone certificate

- **Membership (PROVED).** A two-bump φ_δ with δ ∈ [½, log 2] lies in N_L(4):
  - Var = 4 and ‖φ‖² = 2δ ≥ 1, so Var ≤ 4‖φ‖;
  - for t ≥ δ the first term of C(t) = 2(δ − t)⁺ − (δ − |t − (2L − δ)|)⁺ vanishes, and log n ≥ log 2 ≥ δ, so C(log n) ≤ 0.
- **AMEND's "cert_N = cert_𝒟, so F_N ≥ F_𝒟" is NOT exact.**
  - race_K uses E_lower(jT′, L, κ_tb) with κ_tb = 4/√(2δ) = 3.397 at δ = log 2, while the cone law uses E_4.
  - E_lower is increasing in κ (its t2 term is ∝ κ², and pole_ratio is increasing), so cert_N ≤ cert_𝒟, by a quantity of order
    10⁻⁴⁹ at these heights.
  - The correct statement is F_N ≥ F_𝒟 − Σ_{j≥1}a_j(E_4 − E_{κ_tb})‖φ‖² + (U_𝒟 − U_N), where U_N ≤ U_𝒟 because M_a ≤ tb_Ma.
- **Instead of the reduction, F_N is CERTIFIED directly** for every firing detector found in §5.1(i). The certificate uses cert_N
  with E_4 and U computed with tb_Ma, an upper bound of M_a. All 24 (T, ε, P) cells fire as cone members, with F_N equal to F_𝒟
  to 10 digits (out/ctrl.out).

### 4.7 (R2): the law, the patch side, and the margins (Arm 2)

- **The law (PROVED).**
  - Let ν ≥ 2 and h = y^ν/ν!·w₅(y/X), so that h, h′ vanish at 0 and at X and h ∈ C². Write Ĥ(z) = ∫_0^X h e^{zy}dy.
  - (−ζ′/ζ)(s + w) has a residue at s + w = 1, at s + w = ρ and at s + w = −2k. Moving the inverse-Laplace contour to the left (the
    integrand decays because |Ĥ(w)| ≤ ‖h″‖₁/|w|² and |ζ′/ζ| grows like log|w| on suitable far-left lines) gives
    Σ_nΛ(n)n^{−s}h(log n) = Ĥ(1 − s) − Σ_ρĤ(ρ − s) − Σ_{k≥1}Ĥ(−2k − s).
  - With Λ ≥ 0, h ≥ 0 and P ≥ 0: Σ_j a_jRe Σ_ρĤ(ρ − s_j) ≤ Θ(d).
  - Quadrature item (8) tests Ĥ for w₅, rel ≤ 9e-90.
- **The patch side (PROVED).**
  - A pair ½ ± η + i(jT′ + u) contributes K_η(u) = ∫_0^X h(y)e^{−(½+κ)y}2cosh(ηy)e^{iuy}dy.
  - The argument of Lemma W-2 gives |Σ_{k∈ℤ}[K_{η̃(x_k)} − K_0](x_k − v)| ≤ (2/Δ)∫_0^X h e^{−(½+κ)y}Σ_m|Ĝ_y(2πm/Δ − y)|dy.
  - The patch's on-line equivalent (two zeros at each site) is an HSW-admissible on-line set counted with multiplicity, so
    Σ_{|k|≤K}|K_0| ≤ B_on (nit AN-N1).
  - Hence F_R2(d; Z_ε) ≤ E^{R2} + J − θ, where:
    - θ := a₀∫_0^X h e^{−κy}u₀(y)dy, with u₀ = 1 − 1/(2 sinh y) (the j = 0 pole and trivial zeros, exactly);
    - J bounds the j ≥ 1 pole and trivial-zero terms;
    - E^{R2} := 2P(0)·(2/Δ)∫(y^ν/ν!)e^{−κy}Gb(y)dy, with Gb the bound of Lemma W-3 summed over m, using the larger W₂ of the two
      members.
- **J (PROVED).** Integrating by parts twice in h, with β = κ + 2k·[k ≥ 1] + 1·[k ≥ 1] + iω and |β| ≥ ω = jT′ ≥ 3·10¹²:
  |∫h e^{−βy}| ≤ ∫|h″|e^{−Re β·y}/ω². Sum over k ≤ K₀ = 10⁶ using Σ_{k=1}^{K₀}e^{−(2k+1)y} ≤ min(K₀, 1/(2y)). For k > K₀ use
  ∫h e^{−cy} ≤ c^{−ν−1}, so Σ_{k>K₀} ≤ (2K₀ + 1)^{−ν}/(2ν). And |h″| ≤ y^{ν−2}/(ν−2)! + (37.5/X)y^{ν−1}/(ν−1)!·1_{[0.9X,X]}
  + (577.35/X²)(y^ν/ν!)·1_{[0.9X,X]}, from ‖w₅′‖∞ = 18.75 and ‖w₅″‖∞ = 577.35 (bb-checked).
- **Regime A, 2 ≤ ν ≤ 149 (CERTIFIED).**
  - θ ≥ a₀[0.765(P_ν(κ, 0.9X) − P_ν(κ, 1.5)) − 0.8814^ν/(2ν·ν!)]. This uses u₀ ≥ 0.765 on [1.5, ∞); the u₀ < 0 part (y < 0.8814)
    is bounded with 1/(2 sinh y) ≤ 1/(2y); the w-region contributes ≥ 0 and is dropped.
  - J and E^{R2} are written with P_m(κ, X) = ∫_0^X y^m e^{−κy}/m! (incomplete gamma). The E^{R2} split is: y ≤ 0.3 via
    y^ν ≤ 0.3^{ν−2}y²; [0.3, 1] via ∫ ≤ 1/(ν + 1)!; [1, X] via sup Gb.
  - Cover: κ ∈ [0, 1] in 20 cells × X in ratio-1.05 cells (64 / 71). Each cell takes the lower ends for θ and the upper ends for
    J and E.
  - Result: **0 failures** under every P. Worst (E + J)/θ = 8.7e-3 (1e100, EFS₈) and 8.6e-4 (1e1000), both at ν = 2, κ ≈ 1, X = 4.
- **Regime B, 150 ≤ ν ≤ 2·10⁴ (PROVED + CERTIFIED).**
  - Here ν − √ν ≥ 2L₁max ≥ κX, so p = y^νe^{−κy}/ν! is increasing and convex on [0, X].
  - Then ∫|h″|e^{−κy} ≤ p(X)[ν²(2 + 2^{1−ν}e^{62}) + 4.17ν + 57.8]/X.
  - The w₅-mass gives θ ≥ a₀[0.9727·62.5·X p(X)/ν⁴ − neg]. (Use w₅(s) ≥ ((1 − s)/0.1)³ on [0.9, 1], since 1 − S(t) = S(1 − t) ≥
    (1 − t)³ from 6x² − 15x + 9 ≥ 0 on [0, 1], together with p(X(1 − 1/ν)) ≥ p(X)/4.)
  - p(X) ≥ 4^νe^{−4}/ν!.
  - The ratio bound is increasing in ν. It is checked on a 12-point grid including both ends: PASS under every P, worst
    4.7e-2 (EFS₈) at ν = 2·10⁴.
- **ν > 2·10⁴: OPEN.** The relative bound grows like ν⁶/T′², so it fails near ν ≈ 2.4·10⁴. A sharper treatment of the w₅ cut-off
  would be needed. The registered box admits all ν ≥ 2 (defect §1.6(b)).

### 4.8 The HSW junction (PROVED; AMEND W-H1)

- Let γ_J be the largest ordinate of ζ ≤ 3·10¹² (on the line, Platt–Trudgian). Write m(t) = (t/2π)log(t/2πe), E = E_HSW, and
  e₀ = N_ζ(γ_J) − m(γ_J).
- **Slack.** ζ has no zero in (γ_J, 3·10¹²], and HSW (Bellotti 2311.05136 Thm 2.2, CITED-READ :282–286) holds for ζ at every t. So
  for t ∈ (γ_J, 3·10¹²], e₀ − (m(t) − m(γ_J)) ≥ −E(t). At t = 3·10¹² this gives e₀ ≥ −E(3·10¹²) + (m(3·10¹²) − m(γ_J)).
  - If γ_J < 3·10¹², the increment of m (rate ≈ 4.3) exceeds that of E (rate ≈ 3.5·10⁻¹⁴), so e₀ > −E(γ_J) strictly.
  - If γ_J = 3·10¹², then HSW for ζ just above 3·10¹² (before ζ's next zero) forces the same strict inequality, by continuity of m
    and E.
  - Also e₀ ≤ E(γ_J).
- **Construction.** The far-field ordinates γ_m solve m(γ) = m − e₀ − b for m = N_ζ(γ_J) + 1, …, with
  b := min(max(½, 1 − E(γ_J) − e₀), E(γ_J) − e₀). Since E ≥ ½ and e₀ ∈ (−E, E], b ∈ [0, 1).
- **The excess.** On [γ_m, γ_{m+1}), N_Z − m(t) = m − m(t) ∈ (e₀ + b − 1, e₀ + b]. On (γ_J, γ_first), N_Z − m(t) =
  e₀ − (m(t) − m(γ_J)) ∈ (e₀ + b − 1, e₀]. Both intervals lie in [−E(γ_J), E(γ_J)] ⊂ [−E(t), E(t)], because E is increasing.
- **The patch window.** Inside it, Z has 2 zeros per site at spacing Δ_q ≤ 4π/ℓ(T), against main-term increase
  (1/2π)log(t/2π)Δ_q = 2 + O(R′/T + 10⁻⁵⁸). Removing or inserting far-field zeros at the two window ends changes the excess by ≤ ±1
  each. So the excess stays ≤ E(γ_J) + 2 ≤ E(t) for t ≥ T − R′. ∎
- **Consistency check (CERTIFIED, nit AN-N1).** Σ_{ρ∈Z}Re 1/(s − ρ) ≤ Xibar(a, T) at s = ½ + a + iT, a ∈ {0.75, 1.5}, both T,
  both members. The patch sum is exact. The far field is bounded by summation by parts (out/sums.out). Margins: 4.06–4.08
  (a = 0.75) and 1.34–1.35 (a = 1.5).

### 4.9 The deciding inequality per (T, ε, member, family, P) (CERTIFIED, out/barrier.out e5c73c3c)

**Statement.** 2P(0)(E_prof(L₁) + ρ_err) < κ_fam holds at **every one of the 2 × 3 × 2 × 3 × 4 = 144 cells**.
- ρ_err ≤ 4.0e-16 (1e100) and 1.84e-6 (1e1000, c = λ).
- For S_L(κ) the left side uses E_prof(L₁) ≥ E_prof(29.17), which is conservative.

Slack κ − 2P(0)(E + ρ), identical over ε to 3 significant figures:

| T, member | dlVP 𝒟 / N / S | Fejér K₄ 𝒟 / N / S | EFS₄ 𝒟 / N / S | EFS₈ 𝒟 / N / S |
|---|---|---|---|---|
| 1e100, c = 0 | 98.3 / **3.90** / 12.4 | 63.5 / 7.42 / 10.3 | 58.8 / 6.48 / 9.33 | 103 / 15.2 / 18.1 |
| 1e100, c = λ | 97.5 / **3.10** / 11.6 | 63.0 / 6.92 / 9.76 | 58.3 / 6.02 / 8.86 | 102 / 14.4 / 17.3 |
| 1e1000, c = 0 | 98.3 / **3.90** / 12.4 | 63.5 / 7.42 / 10.3 | 58.8 / 6.48 / 9.33 | 103 / 15.2 / 18.1 |
| 1e1000, c = λ | 97.5 / **3.11** / 11.6 | 63.0 / 6.92 / 9.77 | 58.3 / 6.02 / 8.87 | 102 / 14.4 / 17.3 |

## 5. Controls (in space at both heights unless stated)

### 5.1 (i) The bare target fires alone (CERTIFIED), per P and per family (AMEND WR-5)

- **𝒟:** δ = log 2, a = 1.5, v = 0. The first firing L on the 1/8 grid is:
  - 1e100: dlVP 9.25 / 9.375 / 9.625 (ε₁/2ε₁/4ε₁); Fejér 9.5 / 9.625 / 9.75; EFS₄ 9.25 / 9.25 / 9.375; EFS₈ 9.625 / 9.75 / 9.875.
  - 1e1000: dlVP 11.5 / 11.5 / 11.625; Fejér 11.75 / 11.75 / 11.875; EFS₄ 11.5 everywhere; EFS₈ 12.0 everywhere.
- The firing margin F_𝒟 lies in [168, 1205] at 1e100 and [1497, 13358] at 1e1000 (e.g. dlVP ε₁: +278.048 and +4656.88).
- **Cone:** every one of these also fires as an N-cone member, with F_N certified directly (§4.6).
- **S_L(κ) off the cone:** non-vacuity not shown. No fire-alone search was registered; DT-W needs only the class-level (b).

### 5.2 (i′) (R2) fires alone (CERTIFIED): (R2) is NOT vacuous in band

- In the registered search order (ν increasing, then κ, then P), the first certified firing is at ν = 20, κ = 0.5, P = dlVP,
  X = 2L₁, w₅, at every (T, ε).
- F_R2 ≥ 1.71e6 / 1.35e6 / 6.68e5 (1e100) and 2.01e6 / 1.95e6 / 1.84e6 (1e1000).
- The cost terms are B_on ≤ 4.2e3 / 3.2e4 and J ≤ 1.2e-127.

### 5.3 (ii) The planted abrupt-edge patch fires (CERTIFIED)

- The configuration: η_k = η_c for |x_k| ≤ 50, which is 1817 sites (1e100) or 18 309 sites (1e1000).
- It is admissible: its density passes KLN and Bellotti Table 2. Its local counts are dominated by the worst case already checked
  in §2.
- Search: dlVP, δ = log 2, a = 1.5, v ∈ 50 + [−2, 2] in steps of 0.005, L ∈ [8, L₁) in steps of ½. The best point is certified by
  a direct Arb sum.
- **It fires at all 6 (T, ε):**
  - F = +2.10e4 / +1.34e4 / +4.58e3 (1e100, at L = 12 / 11.5 / 11, v ≈ 49.91);
  - F = +1.05e27 / +1.01e27 / +9.27e26 (1e1000, at L = 61.5, v = 49.885).
- So the class sees a non-cancelling configuration in space. The taper is what makes Z_ε invisible.

### 5.4 (iii) The core patch is non-firing on interior centres (direct sums over ALL sites)

- At v ∈ {0, 0.37Δ, λ/2} and L ∈ {L₁/2, L₁}: S_off = Σ_{|k|≤K}c_{η_k}(x_k − v) = 316.06 against ℓ‖φ‖² = 316.66 at 1e100
  (relative 1.9e-3), and 3187.46 against 3189.51 at 1e1000 (6.4e-4).
- Since U − cert > 0, F = −(U − cert) − a_jS_off < 0. Prediction (within 1%): HIT.

### 5.5 WR-2: end-to-end checks of E_prof, the only Z-dependent constant

- **(a) Toy** (ℓ = 40, λ = 3√40, L = 8, two-bump δ = log 2; quadrature item 10):
  - |D(v)| ≤ E_prof‖φ‖² + ρ at all 12 centres, for both members;
  - the c = 0 max ratio is 0.7146, at v = 0, which is ≥ 0.3, so the test is failable;
  - D changes sign at λ/2 as predicted (ratio 0.05 there) and is negative at (√3/2)λ (−0.024; ratio 0.31).
- **(b) In space**, on Z_ε at ε₁, by direct Arb sums over all sites:
  - both T, both members, 12 centres (λ/2 kept for information only), L ∈ {4, L₁}, φ ∈ {two-bump δ = log 2, δ = 0.2, cone δ = 0.5};
  - **all 288 within the bound**;
  - max ratio 0.9666 (1e1000, c = 0, v = 0) and 0.890 (1e100). The bound is nearly sharp at the centre and valid everywhere
    (out/sums.out 93c02607).

### 5.6 DMV (shape-only: implied constant 1, c₀ = 0; Révész Thm 3, wall2/F1/refs/2012.09045.txt :1036–1051)

- **1e1000, live for ζ:** min LHS/RHS over λ_R ∈ [4Δ, ⅔] and Y ∈ [30.97, 1/ε] is 1.3405 / 2.6679 / 5.2838 (ε₁/2ε₁/4ε₁), each at
  (λ_R, Y) = (4Δ, 30.97). **PASS (shape).**
- **1e100, named DMV system θ = ¾: NOT PERFORMED as registered.** The registered λ_R ∈ [4Δ, ⅙] is empty (4Δ = 0.220 > ⅙). The
  value the script printed (1.1356) sits at λ_R ∈ [⅙, 0.22], outside Révész's λ_R ≤ ⅔(1 − θ). **It is not a check.** For bb: the
  rule says a 1e1000 shape FAIL holds the 1e1000 BARRIER, and it does not say what a missing 1e100 control does.
- (c), RK-4's cluster case, is recorded as forced clustering at the Beurling/DMV level only.

### 5.7 Code regressions (outside W's space)

- **M-C** (rk4/M/out/mc.out f412e5f8): +2374.606298… alone and −30937.139522… with the companion, rel 1e-45. PASS.
- **V-lat** (dq1/W1/memo.md :108–114): first negative L = 7.054, ratio 1.004 (independent vectorised code, W1's grid). PASS.
- **DH by name:** Λ_DH(3) = −0.3120927 < 0 (CERTIFIED). Y2's DH clusters (dq1/Y2/memo.md :324–345) are refused at Λ ≥ 0 and not
  evaluated.

## 6. DT-W scoring (PLAN §3; AMEND labels)

| arm | T | ε | c = 0 | c = λ |
|---|---|---|---|---|
| Arm 1, "Turán excluded (trimmed class)" | 1e100 | ε₁, 2ε₁, 4ε₁ | **CANDIDATE BARRIER** (bb audit of §4 pending; 1e100 DMV not performed, §5.6) | **CANDIDATE BARRIER** (same) |
| Arm 1 | 1e1000 | ε₁, 2ε₁, 4ε₁ | **CANDIDATE BARRIER** (bb audit pending) | **CANDIDATE BARRIER** (same) |
| Arm 2 (R2 with w₅, κ ∈ (0, 1], ν ≥ 2, X ∈ [4, 2L₁]) | both | all | **OPEN**: ν ≤ 2·10⁴ CERTIFIED, ν > 2·10⁴ not closed | OPEN (same) |

- Every grid result is **calibration**: two heights, no T-uniformity (KT-RK3 item 2; AMEND WR-3).
- **Scope (R-4).**
  - It is method scope only. It makes no claim on RK-4's full-𝒟 ∀P or on V4 beyond the band.
  - It covers L ≤ L₁, about 15–60% of RK-4's firing range L_hi.
  - What it adds beyond NG1 (C-10): an explicit R′ and tail, admissibility at the actual depth, and every centre including core edge,
    taper and far.
- **STOP:** none. No dual, no Farkas certificate, and no proved ∀Z∃d; nothing at n_adm = 0. The LP was not used.

## 7. PREREG predictions against outcomes (PREREG §7 + AMEND)

| prediction | outcome |
|---|---|
| Arm 1 BARRIER at both T, all depths, c = 0 (0.75); c = λ (0.65) | HIT (candidate, audit pending) |
| E_prof ∈ [0.03, 0.15] (c = 0), [0.05, 0.4] (c = λ) | HIT (0.0558 / 0.0556; 0.1058 / 0.1053) |
| c_pole ∈ [8, 11]; κ_N(dlVP, 1.5) ∈ [3, 6] | HIT (9.582; 4.794) |
| 𝒯(29.17) ≤ 1e-3 (AMEND ≈ 5e-4; PREREG's 1e-5 was wrong) | HIT on the AMEND figure (4.72e-4); the original estimate MISSED |
| E^{R2}/Θ ≤ 1e-3 | MISS (worst 8.7e-3 in regime A, 4.7e-2 in regime B; still < 1) |
| (i) dlVP fires at L ∈ [9, 13] (1e100), [11, 15] (1e1000) | HIT (9.25–9.625; 11.5–11.625) |
| (i′) fires at κ = 1, ν ∈ [30, 120] | fires: HIT; parameters MISS (first found κ = 0.5, ν = 20) |
| (ii) fires, at L ≤ 20 | fires: HIT; at 1e1000 the best point is L = 61.5, and L ≤ 20 was not checked: MISS on the L clause |
| (iii) S_off within 1% | HIT |
| WR-2(a) max ratio ∈ [0.3, 1]; WR-2(b) PASS | HIT (0.71; all 288; max 0.9666, flagged in §1.7(3)) |
| DMV shape PASS | HIT at 1e1000; at 1e100 NOT PERFORMED |
| Arm 2: barrier, no STOP (0.7) | no STOP: HIT; barrier only for ν ≤ 2·10⁴, so OPEN: MISS |
| bb's prior: BARRIER ~0.5, OPEN ~0.35, NO-BARRIER ~0.1 | Arm 1 a candidate BARRIER, Arm 2 OPEN |

## 8. KT-RK5 scoring (by reference: KT-RK4 + 0c, 0d, 0e, 1c, 3d, 5d, 5e, 5f, 6d, 7a, 0f)

| item | status |
|---|---|
| 0 / 0a | No exclusion claimed. Frame (A) for the window families; (R2) is a one-sided P-combination (frame (B)-type kernels at σ = 1 + κ), labelled |
| 0b / 0b′ | The companion class is exact: Z_ε, every zero listed by rule. Admissibility per §2, local counts included |
| 0c | The quantifier ∃∀ is in the name (CANDIDATE BARRIER = ∃Z ∀d) |
| 0d | 2L₁ against the NG1 wall: 87.03 < 114.21 and 123.87 < 1150.37. Detection scope is [L_lo, L₁], with L_lo ≈ 9–12 |
| 0e | Scored per depth (§6) |
| 1 / 1c | All labelled. The barrier is Y2's NG1 band-limited invisibility made explicit; it is not O2‴, O-Fourier, orth2 B/B′, Cor O′ or the rank-1 lemma |
| 2 | Calibration at two heights |
| 3 / 3a / 3d | No member-GRH or zero-free-strip-strength input. Zero-free regions, densities and counts enter only as admissibility constraints on Z |
| 4 / 4a / 4b | The j = 0 term is handled per family (the cone pole by W-P0; S_L's j = 0 tail by W-S; 𝒟 exactly) |
| 5 / 5b / 5c / 5d | DH refused by name. DMV: shape check at 1e1000; 1e100 not performed (§5.6) |
| 5e | In-space controls (i), (i′), (ii), (iii), WR-2(b) |
| 5f | Margins against errors: slack ≥ 3.10 against the charged ≤ 1.7; the toy ratio 0.71 shows the bound is not loose |
| 6 / 6a / 6b / 6c / 6d | No density, exclusion or conditional claim. Any (R2) bite at L ≍ log T would be classical-scale; none is claimed |
| 7 / 7a | Unreviewed; bb audits §4. Zero-free inputs are attributed per T at source (§2) |
| 0f | Phase 2 (Lean) is not started |

**(Derived sign lost).**
- (i) is avoided: no Lorentzian generating form is used.
- (ii): the detectors' positivity is the completion's (Γ_ℝ at heights jT′). The prime-derived sign enters only as the one-signed
  prime term on 𝒟 and the cone, and as L₀ ≤ Q_ζ on S_L(κ). Z_ε defeats the class through band-limited invisibility and supplies
  no sign.

## 9. OPEN

1. **bb's audit of §4** (W-1, W-2, W-3, W-R, W-J, W-D, W-P0, W-N, W-S, §4.6, §4.7, §4.8). Until it is done, nothing is a BARRIER.
2. **(R2) with ν > 2·10⁴.** The j ≥ 1 pole and trivial-zero terms need a sharper w₅ cut-off analysis.
3. **The 1e100 named-Beurling DMV check** (its registered range was empty). The ruling is bb's.
4. **S_L(κ) off the cone:** non-vacuity not shown, and no members with L > 29.17 (no ψ bound to e^{2L₁} on disk).
5. **T-uniformity** over [10¹⁰⁰, 10¹⁰⁰⁰] (not attempted).
6. Phase 2 (a Lean statement) only on bb's PASS and the user's word (0f).

## 10. Files (W/, md5 first 8) and cost

- **Registration:** PREREG.md 1e2e96ea; PREREG_AMEND.md 27134d54.
- **Code:** w_lib.py b7619f7c (pre-edit copy w_lib_85f27ed2.py); w_quad.py bad90cfc; w_regress.py f84bf5cd; w_tables.py 7440eb0b
  (copies _38fb34f9, _692fe23c, _b989d468); w_barrier.py e4821484 (copies _7de4b362, _f03cca2c); w_sums.py 9becbb7d; w_ctrl.py
  b0c25c14 (copy w_ctrl_55b719a4.py).
- **Outputs (out/):** quad.out 38cec77d; regress.out 86b7b4bc; tables.json 4427d2e8 (copies tables_38fb34f9 / _5485e21d.json);
  barrier.out e5c73c3c / .json 3c5777f8 (copies barrier_7de4b362.*, barrier_f03cca2c.*); sums.out 93c02607 / .json d8773350;
  ctrl.out df5ea6a6 / .json 8c421f8b. Each stage has its DONE file.
- **Cost:** ≈ 0.5 CPU-h (sums 270 s × 4 workers; barrier 80 s × 3; ctrl 150 s × 2; the rest < 1 min). Disk 0.8 MB.
- **Environment:** python-flint 0.9.0, [local venv]; BLAS/OMP/MKL threads 1. No git, no Lean, no subagents.

## Appendix A. The ρ-factor fix: every margin before and after (§1.7(1); out/rho_fix_table.md)

| T | member | eps | P | family | slack before (rev 2) | slack after (rev 3) | difference | verdict before/after |
|---|---|---|---|---|---|---|---|---|
| 1e100 | c0 | eps1 | dlVP | D | 98.3068869246 | 98.3068869246 | 1.421e-14 | True/True |
| 1e100 | c0 | eps1 | dlVP | N | 3.90008309645 | 3.90008309645 | 4.441e-16 | True/True |
| 1e100 | c0 | eps1 | dlVP | S | 12.4300208378 | 12.4300208378 | 0.000e+00 | True/True |
| 1e100 | c0 | eps1 | Fejer4 | D | 63.4644404346 | 63.4644404346 | 0.000e+00 | True/True |
| 1e100 | c0 | eps1 | Fejer4 | N | 7.41855472518 | 7.41855472518 | 8.882e-16 | True/True |
| 1e100 | c0 | eps1 | Fejer4 | S | 10.2618673057 | 10.2618673057 | 1.776e-15 | True/True |
| 1e100 | c0 | eps1 | EFS4 | D | 58.7645383638 | 58.7645383638 | 0.000e+00 | True/True |
| 1e100 | c0 | eps1 | EFS4 | N | 6.48172365344 | 6.48172365344 | 8.882e-16 | True/True |
| 1e100 | c0 | eps1 | EFS4 | S | 9.32503623391 | 9.32503623391 | 0.000e+00 | True/True |
| 1e100 | c0 | eps1 | EFS8 | D | 102.570807954 | 102.570807954 | 0.000e+00 | True/True |
| 1e100 | c0 | eps1 | EFS8 | N | 15.2136236368 | 15.2136236368 | 0.000e+00 | True/True |
| 1e100 | c0 | eps1 | EFS8 | S | 18.0569362173 | 18.0569362173 | 0.000e+00 | True/True |
| 1e100 | c0 | 2eps1 | dlVP | D | 98.3068869246 | 98.3068869246 | 1.421e-14 | True/True |
| 1e100 | c0 | 2eps1 | dlVP | N | 3.90008309645 | 3.90008309645 | 4.441e-16 | True/True |
| 1e100 | c0 | 2eps1 | dlVP | S | 12.4300208378 | 12.4300208378 | 0.000e+00 | True/True |
| 1e100 | c0 | 2eps1 | Fejer4 | D | 63.4644404346 | 63.4644404346 | 0.000e+00 | True/True |
| 1e100 | c0 | 2eps1 | Fejer4 | N | 7.41855472518 | 7.41855472518 | 8.882e-16 | True/True |
| 1e100 | c0 | 2eps1 | Fejer4 | S | 10.2618673057 | 10.2618673057 | 1.776e-15 | True/True |
| 1e100 | c0 | 2eps1 | EFS4 | D | 58.7645383638 | 58.7645383638 | 0.000e+00 | True/True |
| 1e100 | c0 | 2eps1 | EFS4 | N | 6.48172365344 | 6.48172365344 | 8.882e-16 | True/True |
| 1e100 | c0 | 2eps1 | EFS4 | S | 9.32503623391 | 9.32503623391 | 0.000e+00 | True/True |
| 1e100 | c0 | 2eps1 | EFS8 | D | 102.570807954 | 102.570807954 | 0.000e+00 | True/True |
| 1e100 | c0 | 2eps1 | EFS8 | N | 15.2136236368 | 15.2136236368 | 0.000e+00 | True/True |
| 1e100 | c0 | 2eps1 | EFS8 | S | 18.0569362173 | 18.0569362173 | 0.000e+00 | True/True |
| 1e100 | c0 | 4eps1 | dlVP | D | 98.3068869246 | 98.3068869246 | 1.421e-14 | True/True |
| 1e100 | c0 | 4eps1 | dlVP | N | 3.90008309645 | 3.90008309645 | 4.441e-16 | True/True |
| 1e100 | c0 | 4eps1 | dlVP | S | 12.4300208378 | 12.4300208378 | 0.000e+00 | True/True |
| 1e100 | c0 | 4eps1 | Fejer4 | D | 63.4644404346 | 63.4644404346 | 0.000e+00 | True/True |
| 1e100 | c0 | 4eps1 | Fejer4 | N | 7.41855472518 | 7.41855472518 | 8.882e-16 | True/True |
| 1e100 | c0 | 4eps1 | Fejer4 | S | 10.2618673057 | 10.2618673057 | 1.776e-15 | True/True |
| 1e100 | c0 | 4eps1 | EFS4 | D | 58.7645383638 | 58.7645383638 | 0.000e+00 | True/True |
| 1e100 | c0 | 4eps1 | EFS4 | N | 6.48172365344 | 6.48172365344 | 8.882e-16 | True/True |
| 1e100 | c0 | 4eps1 | EFS4 | S | 9.32503623391 | 9.32503623391 | 0.000e+00 | True/True |
| 1e100 | c0 | 4eps1 | EFS8 | D | 102.570807954 | 102.570807954 | 0.000e+00 | True/True |
| 1e100 | c0 | 4eps1 | EFS8 | N | 15.2136236368 | 15.2136236368 | 0.000e+00 | True/True |
| 1e100 | c0 | 4eps1 | EFS8 | S | 18.0569362173 | 18.0569362173 | 0.000e+00 | True/True |
| 1e100 | clam | eps1 | dlVP | D | 97.5083788843 | 97.5083788843 | 0.000e+00 | True/True |
| 1e100 | clam | eps1 | dlVP | N | 3.10157505618 | 3.10157505618 | 6.217e-15 | True/True |
| 1e100 | clam | eps1 | dlVP | S | 11.6315127975 | 11.6315127975 | 7.105e-15 | True/True |
| 1e100 | clam | eps1 | Fejer4 | D | 62.9653729094 | 62.9653729094 | 7.105e-15 | True/True |
| 1e100 | clam | eps1 | Fejer4 | N | 6.91948720001 | 6.91948720001 | 3.553e-15 | True/True |
| 1e100 | clam | eps1 | Fejer4 | S | 9.76279978053 | 9.76279978053 | 3.553e-15 | True/True |
| 1e100 | clam | eps1 | EFS4 | D | 58.3011307694 | 58.3011307694 | 7.105e-15 | True/True |
| 1e100 | clam | eps1 | EFS4 | N | 6.01831605903 | 6.01831605903 | 3.553e-15 | True/True |
| 1e100 | clam | eps1 | EFS4 | S | 8.8616286395 | 8.8616286395 | 3.553e-15 | True/True |
| 1e100 | clam | eps1 | EFS8 | D | 101.775025657 | 101.775025657 | 0.000e+00 | True/True |
| 1e100 | clam | eps1 | EFS8 | N | 14.4178413399 | 14.4178413399 | 7.105e-15 | True/True |
| 1e100 | clam | eps1 | EFS8 | S | 17.2611539204 | 17.2611539204 | 7.105e-15 | True/True |
| 1e100 | clam | 2eps1 | dlVP | D | 97.5083788843 | 97.5083788843 | 0.000e+00 | True/True |
| 1e100 | clam | 2eps1 | dlVP | N | 3.10157505618 | 3.10157505618 | 6.217e-15 | True/True |
| 1e100 | clam | 2eps1 | dlVP | S | 11.6315127975 | 11.6315127975 | 7.105e-15 | True/True |
| 1e100 | clam | 2eps1 | Fejer4 | D | 62.9653729094 | 62.9653729094 | 7.105e-15 | True/True |
| 1e100 | clam | 2eps1 | Fejer4 | N | 6.91948720001 | 6.91948720001 | 3.553e-15 | True/True |
| 1e100 | clam | 2eps1 | Fejer4 | S | 9.76279978053 | 9.76279978053 | 3.553e-15 | True/True |
| 1e100 | clam | 2eps1 | EFS4 | D | 58.3011307694 | 58.3011307694 | 7.105e-15 | True/True |
| 1e100 | clam | 2eps1 | EFS4 | N | 6.01831605903 | 6.01831605903 | 3.553e-15 | True/True |
| 1e100 | clam | 2eps1 | EFS4 | S | 8.8616286395 | 8.8616286395 | 3.553e-15 | True/True |
| 1e100 | clam | 2eps1 | EFS8 | D | 101.775025657 | 101.775025657 | 0.000e+00 | True/True |
| 1e100 | clam | 2eps1 | EFS8 | N | 14.4178413399 | 14.4178413399 | 7.105e-15 | True/True |
| 1e100 | clam | 2eps1 | EFS8 | S | 17.2611539204 | 17.2611539204 | 7.105e-15 | True/True |
| 1e100 | clam | 4eps1 | dlVP | D | 97.5083788843 | 97.5083788843 | 0.000e+00 | True/True |
| 1e100 | clam | 4eps1 | dlVP | N | 3.10157505618 | 3.10157505618 | 6.217e-15 | True/True |
| 1e100 | clam | 4eps1 | dlVP | S | 11.6315127975 | 11.6315127975 | 7.105e-15 | True/True |
| 1e100 | clam | 4eps1 | Fejer4 | D | 62.9653729094 | 62.9653729094 | 7.105e-15 | True/True |
| 1e100 | clam | 4eps1 | Fejer4 | N | 6.91948720001 | 6.91948720001 | 3.553e-15 | True/True |
| 1e100 | clam | 4eps1 | Fejer4 | S | 9.76279978053 | 9.76279978053 | 3.553e-15 | True/True |
| 1e100 | clam | 4eps1 | EFS4 | D | 58.3011307694 | 58.3011307694 | 7.105e-15 | True/True |
| 1e100 | clam | 4eps1 | EFS4 | N | 6.01831605903 | 6.01831605903 | 3.553e-15 | True/True |
| 1e100 | clam | 4eps1 | EFS4 | S | 8.8616286395 | 8.8616286395 | 3.553e-15 | True/True |
| 1e100 | clam | 4eps1 | EFS8 | D | 101.775025657 | 101.775025657 | 0.000e+00 | True/True |
| 1e100 | clam | 4eps1 | EFS8 | N | 14.4178413399 | 14.4178413399 | 7.105e-15 | True/True |
| 1e100 | clam | 4eps1 | EFS8 | S | 17.2611539204 | 17.2611539204 | 7.105e-15 | True/True |
| 1e1000 | c0 | eps1 | dlVP | D | 98.3107609441 | 98.310759326 | 1.618e-06 | True/True |
| 1e1000 | c0 | eps1 | dlVP | N | 3.90395711594 | 3.90395549788 | 1.618e-06 | True/True |
| 1e1000 | c0 | eps1 | dlVP | S | 12.4338948573 | 12.4338932392 | 1.618e-06 | True/True |
| 1e1000 | c0 | eps1 | Fejer4 | D | 63.4668616563 | 63.4668606855 | 9.708e-07 | True/True |
| 1e1000 | c0 | eps1 | Fejer4 | N | 7.42097594691 | 7.42097497607 | 9.708e-07 | True/True |
| 1e1000 | c0 | eps1 | Fejer4 | S | 10.2642885274 | 10.2642875566 | 9.708e-07 | True/True |
| 1e1000 | c0 | eps1 | EFS4 | D | 58.766786574 | 58.7667856803 | 8.938e-07 | True/True |
| 1e1000 | c0 | eps1 | EFS4 | N | 6.48397186362 | 6.48397096986 | 8.938e-07 | True/True |
| 1e1000 | c0 | eps1 | EFS4 | S | 9.32728444409 | 9.32728355033 | 8.938e-07 | True/True |
| 1e1000 | c0 | eps1 | EFS8 | D | 102.574668749 | 102.574667137 | 1.612e-06 | True/True |
| 1e1000 | c0 | eps1 | EFS8 | N | 15.2174844318 | 15.2174828196 | 1.612e-06 | True/True |
| 1e1000 | c0 | eps1 | EFS8 | S | 18.0607970123 | 18.0607954001 | 1.612e-06 | True/True |
| 1e1000 | c0 | 2eps1 | dlVP | D | 98.3107609441 | 98.3107593253 | 1.619e-06 | True/True |
| 1e1000 | c0 | 2eps1 | dlVP | N | 3.90395711589 | 3.90395549716 | 1.619e-06 | True/True |
| 1e1000 | c0 | 2eps1 | dlVP | S | 12.4338948572 | 12.4338932385 | 1.619e-06 | True/True |
| 1e1000 | c0 | 2eps1 | Fejer4 | D | 63.4668616563 | 63.466860685 | 9.712e-07 | True/True |
| 1e1000 | c0 | 2eps1 | Fejer4 | N | 7.42097594686 | 7.42097497562 | 9.712e-07 | True/True |
| 1e1000 | c0 | 2eps1 | Fejer4 | S | 10.2642885274 | 10.2642875561 | 9.712e-07 | True/True |
| 1e1000 | c0 | 2eps1 | EFS4 | D | 58.766786574 | 58.7667856798 | 8.941e-07 | True/True |
| 1e1000 | c0 | 2eps1 | EFS4 | N | 6.48397186357 | 6.48397096945 | 8.941e-07 | True/True |
| 1e1000 | c0 | 2eps1 | EFS4 | S | 9.32728444405 | 9.32728354992 | 8.941e-07 | True/True |
| 1e1000 | c0 | 2eps1 | EFS8 | D | 102.574668749 | 102.574667136 | 1.613e-06 | True/True |
| 1e1000 | c0 | 2eps1 | EFS8 | N | 15.2174844317 | 15.2174828189 | 1.613e-06 | True/True |
| 1e1000 | c0 | 2eps1 | EFS8 | S | 18.0607970123 | 18.0607953994 | 1.613e-06 | True/True |
| 1e1000 | c0 | 4eps1 | dlVP | D | 98.310760944 | 98.3107593252 | 1.619e-06 | True/True |
| 1e1000 | c0 | 4eps1 | dlVP | N | 3.90395711588 | 3.903955497 | 1.619e-06 | True/True |
| 1e1000 | c0 | 4eps1 | dlVP | S | 12.4338948572 | 12.4338932383 | 1.619e-06 | True/True |
| 1e1000 | c0 | 4eps1 | Fejer4 | D | 63.4668616563 | 63.4668606849 | 9.713e-07 | True/True |
| 1e1000 | c0 | 4eps1 | Fejer4 | N | 7.42097594685 | 7.42097497552 | 9.713e-07 | True/True |
| 1e1000 | c0 | 4eps1 | Fejer4 | S | 10.2642885274 | 10.264287556 | 9.713e-07 | True/True |
| 1e1000 | c0 | 4eps1 | EFS4 | D | 58.766786574 | 58.7667856797 | 8.942e-07 | True/True |
| 1e1000 | c0 | 4eps1 | EFS4 | N | 6.48397186356 | 6.48397096935 | 8.942e-07 | True/True |
| 1e1000 | c0 | 4eps1 | EFS4 | S | 9.32728444404 | 9.32728354982 | 8.942e-07 | True/True |
| 1e1000 | c0 | 4eps1 | EFS8 | D | 102.574668749 | 102.574667136 | 1.613e-06 | True/True |
| 1e1000 | c0 | 4eps1 | EFS8 | N | 15.2174844317 | 15.2174828187 | 1.613e-06 | True/True |
| 1e1000 | c0 | 4eps1 | EFS8 | S | 18.0607970123 | 18.0607953993 | 1.613e-06 | True/True |
| 1e1000 | clam | eps1 | dlVP | D | 97.5157132348 | 97.5156856479 | 2.759e-05 | True/True |
| 1e1000 | clam | eps1 | dlVP | N | 3.10890940667 | 3.10888181971 | 2.759e-05 | True/True |
| 1e1000 | clam | eps1 | dlVP | S | 11.638847148 | 11.6388195611 | 2.759e-05 | True/True |
| 1e1000 | clam | eps1 | Fejer4 | D | 62.9699561888 | 62.9699396366 | 1.655e-05 | True/True |
| 1e1000 | clam | eps1 | Fejer4 | N | 6.92407047939 | 6.92405392721 | 1.655e-05 | True/True |
| 1e1000 | clam | eps1 | Fejer4 | S | 9.76738305991 | 9.76736650773 | 1.655e-05 | True/True |
| 1e1000 | clam | eps1 | EFS4 | D | 58.3053864278 | 58.3053711897 | 1.524e-05 | True/True |
| 1e1000 | clam | eps1 | EFS4 | N | 6.0225717174 | 6.02255647933 | 1.524e-05 | True/True |
| 1e1000 | clam | eps1 | EFS4 | S | 8.86588429787 | 8.86586905981 | 1.524e-05 | True/True |
| 1e1000 | clam | eps1 | EFS8 | D | 101.782334965 | 101.782307479 | 2.749e-05 | True/True |
| 1e1000 | clam | eps1 | EFS8 | N | 14.425150648 | 14.4251231614 | 2.749e-05 | True/True |
| 1e1000 | clam | eps1 | EFS8 | S | 17.2684632285 | 17.268435742 | 2.749e-05 | True/True |
| 1e1000 | clam | 2eps1 | dlVP | D | 97.5157132354 | 97.5156856572 | 2.758e-05 | True/True |
| 1e1000 | clam | 2eps1 | dlVP | N | 3.10890940726 | 3.10888182903 | 2.758e-05 | True/True |
| 1e1000 | clam | 2eps1 | dlVP | S | 11.6388471486 | 11.6388195704 | 2.758e-05 | True/True |
| 1e1000 | clam | 2eps1 | Fejer4 | D | 62.9699561894 | 62.9699396425 | 1.655e-05 | True/True |
| 1e1000 | clam | 2eps1 | Fejer4 | N | 6.92407047998 | 6.92405393304 | 1.655e-05 | True/True |
| 1e1000 | clam | 2eps1 | Fejer4 | S | 9.76738306049 | 9.76736651356 | 1.655e-05 | True/True |
| 1e1000 | clam | 2eps1 | EFS4 | D | 58.3053864284 | 58.3053711951 | 1.523e-05 | True/True |
| 1e1000 | clam | 2eps1 | EFS4 | N | 6.02257171798 | 6.02255648475 | 1.523e-05 | True/True |
| 1e1000 | clam | 2eps1 | EFS4 | S | 8.86588429845 | 8.86586906522 | 1.523e-05 | True/True |
| 1e1000 | clam | 2eps1 | EFS8 | D | 101.782334966 | 101.782307488 | 2.748e-05 | True/True |
| 1e1000 | clam | 2eps1 | EFS8 | N | 14.4251506486 | 14.4251231707 | 2.748e-05 | True/True |
| 1e1000 | clam | 2eps1 | EFS8 | S | 17.2684632291 | 17.2684357513 | 2.748e-05 | True/True |
| 1e1000 | clam | 4eps1 | dlVP | D | 97.5157132353 | 97.5156856548 | 2.758e-05 | True/True |
| 1e1000 | clam | 4eps1 | dlVP | N | 3.10890940711 | 3.10888182661 | 2.758e-05 | True/True |
| 1e1000 | clam | 4eps1 | dlVP | S | 11.6388471485 | 11.638819568 | 2.758e-05 | True/True |
| 1e1000 | clam | 4eps1 | Fejer4 | D | 62.9699561892 | 62.9699396409 | 1.655e-05 | True/True |
| 1e1000 | clam | 4eps1 | Fejer4 | N | 6.92407047983 | 6.92405393153 | 1.655e-05 | True/True |
| 1e1000 | clam | 4eps1 | Fejer4 | S | 9.76738306034 | 9.76736651205 | 1.655e-05 | True/True |
| 1e1000 | clam | 4eps1 | EFS4 | D | 58.3053864282 | 58.3053711937 | 1.523e-05 | True/True |
| 1e1000 | clam | 4eps1 | EFS4 | N | 6.02257171783 | 6.02255648334 | 1.523e-05 | True/True |
| 1e1000 | clam | 4eps1 | EFS4 | S | 8.8658842983 | 8.86586906381 | 1.523e-05 | True/True |
| 1e1000 | clam | 4eps1 | EFS8 | D | 101.782334966 | 101.782307486 | 2.748e-05 | True/True |
| 1e1000 | clam | 4eps1 | EFS8 | N | 14.4251506484 | 14.4251231683 | 2.748e-05 | True/True |
| 1e1000 | clam | 4eps1 | EFS8 | S | 17.2684632289 | 17.2684357488 | 2.748e-05 | True/True |

cells 144; verdicts changed 0; max |difference| 2.759e-05

## Erratum (2026-11-08; found in RK-6 W2a, value from rk6/W2 quadrature rule rev 4c; bb REVIEW_RK6_W2A_PREREG delta 5)

- **What is wrong.** §2's law (Θ = Σ_j a_jRe[Ĥ(1 − s_j) − Σ_{k≥1}Ĥ(−2k − s_j)]) sums the trivial zeros over k ≥ 1, which is
  correct. §4.7's θ integrand u₀ = 1 − 1/(2 sinh y) does not match it: 1/(2 sinh y) = Σ_{k≥0}e^{−(2k+1)y}, so u₀ also subtracts a
  k = 0 term e^{−y}, which corresponds to no zero of ζ. The exact j = 0 integrand is 1 − 1/(e^{3y} − e^y).
- **Effect on the barrier claims: none (conservative).** W's θ equals the exact value minus a₀∫h e^{−(κ+1)y} ≥ 0. So W's θ is a
  lower bound of the true one, and every inequality F_R2 ≤ E^{R2} + J − θ in §4.7 stays valid.
- **Effect on the firing control (i′): immaterial.** At W's (i′) point (ν = 20, κ = 0.5, dlVP, X = 2L₁, w₅) the spurious term is
  a₀∫h e^{−(κ+1)y} = 6.01457e-4 ± 3.2e-10 (both heights; rk6/W2/out/quad4.out). W's certified F_R2 at the weakest depth is
  ≥ 6.68·10⁵ (10¹⁰⁰) and ≥ 1.84·10⁶ (10¹⁰⁰⁰). The (i′) verdicts stand.
- RK-6's W2 code uses the exact integrand. Its quadrature item Q5 checks that the two integrands differ by exactly this term
  (20/20 cells, resolved > 0).
- Pre-erratum copy: MEMO_70373c15.md.
- **Second omission, same date (bb, REVIEW_RK6_W2A_PREREG delta 6, S3-R1).** §4.7's patch side bounds the sites with the smooth
  profile η̃(x_k). Z_ε itself has the floored η_k for |k| ≤ K and on-line sites for |k| > K. Arm 1 charges that difference as ρ_err
  (§4.2), but (R2) omitted it. The (R2) analogue: |K_η − K_η′| ≤ X|η − η′|∫h e^{−κy}. So the term is ≤ 2P(0)·X·B·∫h e^{−κy}, with
  B = (2K + 1)·10⁻⁶⁰ + 2Σ_{k>K}η̃(x_k) = ρ_err/(16L cosh L). Relative to Θ's main part it is ≤ 9.85e-33 at every (height,
  member, depth, P) (rk6/W2/out/step3r.out), against the regime A/B margins: negligible. RK-6 W2 carries it explicitly (w2_step3r.py).
  Pre-edit copy of this addition: MEMO_519f1608.md.
- **Wording nits from bb's independent verifier C (2026-11-08, REVIEW_RK6_W2A_PREREG delta 12; none changes a cell):**
  - ‖w₅″‖∞ is 577.3503…, not 577.35. The 1.14 slack factor in J absorbs the difference.
  - Regime B's u₀ ≥ 0.9727 holds on [X(1 − 1/ν), X] ⊂ [3.973, ∞), not on [3.6, ∞): u₀(3.6) = 0.97266.
  - The rounding term B should use 2·10⁻⁶⁰ per site, because the straddle branch of sites() floors one unit further. ρ_err's
    first term is understated by at most a factor 2, and it is negligible against every margin.
  - Pre-edit copy of this addition: MEMO_38e1f711.md.
  - (bb delta 7) Regime B's "the bound is increasing in ν" is not literally true: its exponential pieces decrease. Termwise
    monotonicity gives sup ≤ ratio(150) + ratio(2·10⁴) ≤ 9.4·10⁻², so the conclusion holds. RK-6 AMEND5 then checked every integer
    ν ∈ [150, 2·10⁴] directly: worst 4.680·10⁻².
- **Correction to this erratum's (i′) bullet (bb, 2026-11-08).** W's (i′) control does not use §4.7's θ. Its main term is pole-only:
  a₁Ĥ(−(κ + ε)) − a₀Ĥ(−κ) (w_ctrl.py :75), which drops every trivial zero. A pole-only Θ exceeds the true Θ, so W's (i′) firing
  claim is conservative, and the spurious k = 0 term does not enter it at all. The 6.01457e-4 figure is the size of that term at
  the (i′) point, given for scale only. Pre-edit copy: MEMO_a44c8136.md.

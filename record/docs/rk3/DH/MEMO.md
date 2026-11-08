# RK-3 track DH (one memo): the Siegel-zero dichotomy against RK-2's windows

Agent DH, 2026-11-06. Same-session AI work. Reviewed by bb (REVIEW_RK3_DH e389dd5f: PASS, CONFIRMED; nits N-1 to N-3 applied here, pre-edit copy
MEMO_15c7b15b.md). NOT an operator read-back. **conjecture1_proved = False.
Nothing here is progress on RH or GRH, and nothing here excludes any zero.**

Binding: rk3/RULES.md; rk3/PLAN.md §1 DH and §4 (KT-RK3, IN FORCE); DH/PREREG_LEAD.md 9cf3bbf9 (not edited);
**PREREG.md 549e25ea** (17:38:46; md5 sent to the lead before any proof write-up or deciding run). dh_arb.py ran three times, all after the
PREREG: runs 1–2 at 17:42:44–48 and 17:43:01–05, and **the run of record** at 17:43:23–26 (§9). No PREREG_AMEND.
Inputs read to EOF: rk3/S/MEMO.md 52977570; rk2/A/MEMO.md 8195263e + REVIEW_RK2_A0; rk2/B/MEMO.md fad25f25; CORE.md 066f9c35
(:30–32, :63, (Reach), (Derived sign lost)); KT_INDEX KT53/KT60 rows.

Labels: PROVED (argued here, unaudited) · CITED-READ (read at source this session; location given) · CITED-RECORD (file:line) ·
CERTIFIED (python-flint 0.9.0 Arb, ball ends) · COMPUTED (float / Arb at located points, uncertified elsewhere) · FROM MEMORY
(never load-bearing). Notation as rk2/A and rk3/S: ℓ = log|D|, V_L, x = ηL, B(g, F) = S's 𝒟_0 certificate (S §2.1),
X̃_η(L) = S's floor (S §2.2), ε₁ := 1 − β₁, q the modulus.

---

## 0. One screen

1. **Verdict: Landau–Page strength, no more (registered expectation HIT). NO candidate, STOP rule not triggered, no exclusion.**
   The dichotomy gives windows nothing that B0's family did not already have:
   - on the zero side it only weakens the hypotheses detection runs under;
   - on the prime side it gives nothing at polylog scale.
2. **(i) An exceptional β₁ of L(s, χ_{D₁}) exists.**
   - **DH-1 (CITED-READ + CERTIFIED).** BGTZ Cor. 1.1 repels the other zeros (β > ½, |γ| ≤ T) of every L(s, χ) mod q to
     β < 1 − δ_DH, with δ_DH = log(1/(16 ε₁ M))/M and M = 10 log q + log T + 107. This covers L(s, χ_D) for D ≠ D₁ through
     q = lcm, ζ, and L(s, χ_{D₁}) itself.
   - With the only effective lower bound, ε₁ ≥ 100/(√q log²q) (Bordignon, via BGTZ Thm 2.7), the width is
     **sup δ_DH ≤ 0.049764 on log q ≤ 2995.5 and < 0.0500023 for every q** (CERTIFIED).
   - The width is ≤ 0 (DH says nothing) for q ≤ e^{15.027} ≈ 3.36·10⁶, and it is below McCurley's region for log q < 17.58.
   - **So DH does NOT prove Theorem D′'s far-field hypothesis (F_h) at any height, for any D.** (F_h) needs β = ½ for every
     non-real zero below h₀ ≈ 3–8ℓ. DH constrains only β > 1 − 0.0501.
   - **DH-3: the natural DH-substituted detector D″ (lower bound CERTIFIED given HSW's Maple-numerical count).** This is Theorem D′ with the DH/McCurley region in
     place of (F_h). It fires only on windows **L ≥ 66.34** for every ℓ ∈ [log 4·10⁵, 2995.5] and every admissible ε₁. COMPUTED:
     it fires at L ≈ 90–612, against L_ceil ≈ log ℓ ≤ 8.1.
   - For D ≠ D₁ the target zero is itself repelled to the same bound, so D″ has no margin at all.
   - **DH-2 (PROVED, a reduction to S).** Every detector whose certificate is B(g, F) + E < 0 with E ≥ 0 (class 𝒟_DH⁺, which
     contains D″) fires only where ℓ < X̃_η(L). So **Theorem B0's no-overlap holds verbatim for 𝒟_DH⁺ on ℓ ∈ [12.90, 2995.455)**.
   - **DH-5 (PROVED).** Case (i)'s zero-side input is implied by an (Iso)-type hypothesis. It can never make a detector fire
     earlier than the best detector under (Iso).
3. **(ii) No exceptional zero in a range.**
   - The hypothesis is McCurley's region alone: width 1/(10 log(q·max(1, |t|))) ≤ 1/(10ℓ) ≤ 0.0078.
   - The window law that holds is Theorem C (class-uniform; unchanged). Detection only gets worse.
   - **DH-4.** No CITED-READ dichotomy statement constrains any χ_D(p) at polylog scale. So the class ceiling L_ceil
     (Theorem O) and Corollary O′ stand.
   - **It beats L_ceil for no D as a law.** For D with no prime factor ≤ e^{2L′}, beating it is, by O′, a split prime
     p ≤ e^{2L′} ≈ (cℓ)². Combined with DH-6 that would be an effective Ankeny-scale bound for all but one D per range: beyond
     Landau–Page, so CANDIDATE-shaped. It is not claimed and was not found.
4. **(iii) Combined (DH-6, PROVED from CITED-READ).** For every Q ≥ 4, at most one fundamental D < 0 with |D| ≤ Q has a real
   zero β > 1 − 1/(20 log Q). For the rest, (i) gives DH repulsion. Windows add nothing: DH-2 (barrier), DH-3 (L ≥ 66 against
   ≤ 8), DH-4 (prime side), Lemma R (resolution). **Strength = Landau–Page.**
5. **Verified ranges (CITED-READ, LZZ).** No exceptional zero for |D| ≤ 10¹⁰ (ℓ ≤ 23.03; unrefereed, not reproduced). No real
   zero at all for odd χ, |D| ≤ 3·10⁸ (Watkins, as quoted in LZZ). So case (i) can only occur at ℓ > 23.03, and both T2
   thresholds lie inside the verified range.
6. **Controls.**
   - FC-A (F_t) and FC-B (the Epstein pairs −232, −235, −403, −427) are excluded by nothing. The failing input is named: BGTZ
     (4.2)–(4.3), a(n) = Σ_{d|n}χ₁(d) multiplicative, i.e. the Euler product. For F_t the sign also fails.
   - FC-C is out of scope by type.
   - FC-D: every constant is effective (McCurley 1/10; Bordignon B = 100 at ε = ½; Thorner–Zaman A = 3). BGTZ Cor. 1.2 and Siegel
     are not used.
   - The controls are vacuous as numerical exclusion tests (§5, disclosed).
7. **Cost:** about 10 s CPU (3 runs of about 3.4 s each) of 2 CPU-h. One worker. Outputs 20 KB. Disk 45 GB free. No process left
   running.

---

## 1. Sources (CITED-READ at source this session) and the exact statements used

- **[BGTZ]** Benli–Goel–Twiss–Zaman, *Explicit Deuring–Heilbronn phenomenon for Dirichlet L-functions*, arXiv:2410.06082v3 (8 Jan
  2026; PAMS 154 (2026)). All 15 pages were read (alphaXiv PDF).
  - **(1.2), McCurley's region.** For q ≥ 3, L_q(s) := ∏_{χ mod q} L(s, χ) has at most one zero in
    Re s > 1 − 1/(10 log max{q, q|Im s|, 10}). If one exists, it is a simple real zero of a real quadratic χ₁ (p. 1).
  - **Cor. 1.1 (p. 1).** Hypotheses: T ≥ 4, q > 400 000, a real zero β₁ > 1 − 1/(10 log q) of L_q, and another zero ρ = β + iγ of
    L_q with β > ½ and |γ| ≤ T. Conclusion:
    β < 1 − log(c₄/((1 − β₁)(c₁ log q + c₂ log T + c₃)))/(c₁ log q + c₂ log T + c₃), with c₁ = 10, c₂ = 1, c₃ = 107, c₄ = 1/16.
    - Remark (1): Platt shows no Landau–Siegel zero for q ≤ 400 000.
  - **Thm 1.3 (pp. 2–3).** M = Kq^{8θ+2ε}T^{4θ}. Cor. 1.1 takes θ = ¼ with A = 3 (Thorner–Zaman, Prop. 2.3: 2.97655) and ε = ½ with
    B = 100 (Thm 2.7, Bordignon: "Hypothesis 2.5 holds with ε = ½ and B = 100", i.e. β₁ < 1 − 100/(q^{1/2}(log q)²)) (pp. 4–6).
  - **Lemma 2.8 (p. 5).** 0.72 ≤ L(1, χ₁)/(1 − β₁) ≤ 0.18(log q)² for q > 400 000.
  - **Proof inputs (pp. 6–14).**
    - a(n) = Σ_{d|n}χ₁(d) is "a non-negative multiplicative function", with Σa(n)n^{−s} = ζ(s)L(s, χ₁) ((4.2)).
    - The Euler product F(s, χ) = Σa(n)χ(n)n^{−s} = ∏_p(…) ((4.3)), equal to L(s, χ)L(s, χχ₁) (Prop. 5.1 proof).
    - Selberg weights built from the multiplicative g, h ((4.6)–(4.9)).
    - Positivity in (5.4).
    - Convexity on Re s = ½.
    - The proof uses no individual value χ(p) and outputs only zero-free regions.
- **[LZZ]** Lu–Zaman–Zhao, *Numerical computations concerning Landau–Siegel zeros*, arXiv:2602.03626v2. Read: pp. 1–5, 7, 9, 11,
  13, 17–21.
  - **Thm 1.1.** For q ≤ 10¹⁰ and quadratic χ mod q, L(σ, χ) ≠ 0 for σ ≥ 1 − 1/(5 log q). It is a FLINT/Arb computation of about
    150 000 core-h, not reproduced here.
  - **As quoted on p. 2 (secondary):** Platt (L(σ, χ) ≠ 0 for σ > 0, q ≤ 4·10⁵) and Watkins (odd χ, q ≤ 3·10⁸, σ > 0).
  - **Cor. 1.3.** L(1, χ) ≥ 1/(8 log q) for q ≤ 10¹⁰.
- **Abstracts only:** Kadiri math/0510570 (R = 5.60 for 3 ≤ q ≤ 400 000); Conrey–Iwaniec math/0111012 (small gaps ⇒ h ≫
  √q (log q)^{−A}; this is CORE :30–32's direction, from zeros to L(1), and is not a forward Siegel ⇒ zeros statement).
- **Not read (FROM MEMORY, not load-bearing):** Iwaniec–Kowalski §5.10, Linnik/Knapowski/Bombieri expositions, Bordignon's own
  papers. BGTZ supersedes them for explicit constants.

## 2. Case (i): an exceptional zero exists

**Lemma DH-0 (scope of BGTZ for our objects; PROVED).**
- Let D₁ be the exceptional discriminant and D ≠ D₁ another fundamental discriminant. Put q = lcm(|D|, |D₁|).
- The characters χ_D, χ_{D₁} induced mod q are distinct factors of L_q. The extra Euler factors ∏_{p|q}(1 − χ(p)p^{−s}) vanish
  only on Re s = 0.
- So every zero of L(s, χ_D), of L(s, χ_{D₁}) other than β₁, and of ζ, in 0 < Re s < 1, is a zero of L_q.
- The hypothesis β₁ > 1 − 1/(10 log q) is stronger for larger q. Bordignon's lower bound in the modulus q is the most favourable
  admissible ε₁, since 100/(√q log²q) decreases in q.

**Theorem DH-1 (the repulsion width; CITED-READ + PROVED + CERTIFIED; out/dh_arb.out (a), (b)).**
- **Definition.** Put δ_DH(q, T, ε₁) := log(1/(16 ε₁ M))/M, with M = 10 log q + log T + 107. Under case (i) and BGTZ's hypotheses,
  every other zero with β > ½ and |γ| ≤ T has β < 1 − δ_DH.
- **(a) Monotonicity (PROVED).**
  - δ_DH decreases in ε₁.
  - Where δ_DH ≥ 0 it also decreases in T: d/dM[log(a/M)/M] = −(1 + log(a/M))/M² < 0 when log(a/M) > −1. Where δ_DH(T = 4) ≤ 0,
    δ_DH ≤ 0 for every larger T as well.
  - So the sup over admissible data sits at T = 4 and ε₁ = ε_min(q) := 100/(√q log²q).
  - In ℓ = log q the numerator ℓ/2 + 2 log ℓ − log 1600 − log M is increasing: its derivative ½ + 2/ℓ − 10/M > 0, since M > 10ℓ.
- **(b) The sup (CERTIFIED).**

| range of ℓ = log q | cells | certified sup δ_DH |
|---|---|---|
| [log 4·10⁵ = 12.899, 2995.5] | 298 261 (width 0.01) | **≤ 0.049764052** (at the right end) |
| [2995.5, 10⁶] | 997 005 (width 1) | ≤ 0.049999922 |

  - **For every q (PROVED):** δ_DH ≤ 1/20 + e^{−(log 16000 + 1)}/10 = **0.0500022993**. Proof: log M ≥ log 10ℓ gives numerator
    ≤ ℓ/2 + log ℓ − log 16000. If it is positive, divide by M ≥ 10ℓ, and use sup (log ℓ − a)/ℓ = e^{−(a+1)}.
- **(c) Thresholds (CERTIFIED / COMPUTED).**
  - δ_DH(T = 4, ε_min) ≤ 0, so DH is vacuous, exactly for **ℓ ≤ ℓ₀ = 15.02710409**, i.e. q ≤ 3.36·10⁶. The bisection has certified
    signs at both ends.
  - δ_DH(T = 4) exceeds McCurley's 1/(10 log 4q) only for **ℓ > ℓ₁ ∈ [17.58, 17.59]**. Signs are certified on a 0.01 grid to
    ℓ = 40; between grid points this is COMPUTED.
  - Both thresholds lie below LZZ's 23.03, so on that range case (i) is verified empty anyway.
- **(d) Answer to PREREG_LEAD (i): DH does NOT prove Theorem D′'s far-field hypothesis (F_h), for any D, at any height.**
  - (F_h) asserts that no non-real zero of L(s, χ_D) with |γ| < h has β > ½. DH's conclusion is silent on ½ < β ≤ 1 − δ_DH.
  - That strip has width at least ½ − 0.0500023 > 0.449 at every height. At the heights D′ needs (h₀ ≈ 3–8ℓ, rk2/A table :253),
    M is larger and δ_DH smaller.
  - This is a non-implication of statements (PROVED, logical): any derivation of (F_h) "via DH" must supply the strip from
    elsewhere, i.e. be (F_h)-strength already.
- **(e) Side fact (CITED-RECORD).** For |D| ≤ 4·10⁵, (F_{h₀}) is VERIFIED: Platt checks GRH to height t₀ = max(10⁸/q, ·) + 200 ≥ 450
  for every q ≤ 4·10⁵ (wall7/R/refs/platt_grh_1305.3087.txt l.10–23, a local copy of arXiv:1305.3087v1). h₀ ≤ 8.2ℓ ≤ 106 there. So D′ is
  unconditional for those D. They have no real zero anyway.

**Theorem DH-2 (the barrier extends to dichotomy detectors; PROVED, by reduction to rk3/S Theorems X̃ and B0, CITED-RECORD S
:203–221, :285–297).**
- **The class 𝒟_DH⁺.** A detector for a real zero ½ + η of L(s, χ_D), g ∈ V_L, whose final certificate reads B(g, F) + E < 0.
  - F is in S's majorant class: even, F ≥ 0, F̂ ≥ |ĝ|² on ℝ, explicit formula valid.
  - E ≥ 0 is any bound for the off-line non-real zeros that the hypotheses permit. In the explicit formula those zeros enter
    twice:
    - as Σ_off ĥ(z_ρ) on the g side;
    - as −Σ_off F̂(z_ρ) when the on-line sum is bounded through F.
  - Both are bounded in absolute value, so E := |Σ_off ĥ| + |Σ_off F̂| or any upper bound for it.
  - Other real zeros are handled exactly as in S §2.1.
- **Statement.** If a 𝒟_DH⁺ detector fires on V_L, then ℓ < X̃_η(L). Hence, for ℓ ∈ [11.54667, 2995.45528) (in particular on
  [12.90, 2995.455), where BGTZ applies), the all-split class-C member is indefinite on V_{L′} for every L′ > L, and no class-uniform
  certification law overlaps any 𝒟_DH⁺ detector.
- **Proof.**
  - B + E < 0 and E ≥ 0 give B(g, F) < 0.
  - S's proof of Theorem X̃ (steps 1–5, S :207–217) uses only F ≥ 0, F̂ ≥ |ĝ|², η < ½, Ω monotone and Lemma A.0, all applied to
    the expression B(g, F) itself. It uses no hypothesis on zeros: (Iso_K) entered S only in deriving B as a certificate. So
    ℓ < X̃_η(L).
  - B0's cover argument (S :289–295) uses only ℓ < X̃. ∎
- **PREREG T4: HIT.** The falsifier (a step of X̃ that uses (Iso) itself) was checked line by line and is absent.

**Lemma DH-3 (the natural member D″ fires only on huge windows; PROVED, values CERTIFIED; out/dh_arb.out (c)).**
- **The detector D″.**
  - Take Theorem D′ (rk2/A :227–236) with (F_h) replaced by the region of DH-1 or McCurley: every off-line non-real zero has
    η_ρ ≤ η_m := ½ − δ*, with δ* = max(δ_DH(q, 4, ε₁), 1/(10ℓ)).
  - This is used at ALL heights, which is optimistic for the detector.
  - The zeros with |γ| ≤ 1 are paid by |ĝ(w)| ≤ I₀ := 2∫_0^L sinh(ηv)e^{η_m v}dv, with count N_K(1) from HSW (CITED-RECORD rk2/A
    :233).
  - Those above height 1 are paid by 4cosh²((η + η_m)L)·S̄(1) (rk2/A :235).
  - D″ fires iff (sinh 2x − 2x)² > 8a cosh²x·Ξ_rest(a) + 8η²[N_K(1)I₀² + 4cosh²((η + η_m)L)S̄(1)] for some a > ½.
- **Claim.** For every ℓ ∈ [log 4·10⁵, 2995.5] and every admissible ε₁ ∈ [ε_min, 1/(10ℓ)), D″ fires only on windows with
  **L ≥ 66.3411**. The minimum is at ℓ ≈ 113.6.
  - **Label caveat (bb N-2).** This is CERTIFIED GIVEN HSW's count. N_K(1) and S̄ use HSW Cor. 1.2, whose constants come from a
    Maple numerical computation, not interval arithmetic (rk2/A :238). That step is CITED-READ in rk2/A, not CERTIFIED.
- **Proof.**
  1. Ξ_rest > 0 (rk2/A Lemma D5, ℓ > 4.84) and S̄ ≥ 0. With sinh 2x − 2x < e^{2x}/2, firing forces e^{2ηL}/2 > √(8N_K(1))·η·I₀.
  2. For u := η + η_m ≤ 1, I₀ = (e^{uL} − 1)/u − (1 − e^{(η_m−η)L})/(η − η_m) ≥ e^{uL} − 1 − L.
  3. u = 2η − Δ′, where Δ′ = δ* − ε₁ ≤ Δ := δ*(ε_min). Hence e^{−ΔL} < (1 + L)e^{−2ηL} + 1/(2√(8N_K(1))η).
  4. Firing also implies Theorem D's condition (E ≥ 0), so L > L_det ≥ L₀ := log(2ℓ − 4 log 2π − 4γ) (Lemma D5). For L ≥ L₀ ≥ 1,
     (1 + L)e^{−2ηL} is decreasing.
  5. So L > log(1/R)/Δ, with R = (1 + L₀)e^{−2η_min L₀} + 1/(2√(8N_K(1))η_min) and η_min = ½ − 1/(10ℓ).
  6. Evaluate in Arb on 59 653 cells of width 0.05, with every ingredient monotone on the cell. ∎
- **COMPUTED (Arb-confirmed firing at the located point, most favourable ε₁ = ε_min; a on a grid):**

| ℓ | δ* | certified L ≥ | D″ fires at L ≈ | one-quadruple sensitivity | L_ceil ≈ log ℓ |
|---|---|---|---|---|---|
| 12.90 | 0.00775 (McCurley) | 158.5 | 502.5 | 458.1 | 2.56 |
| 15.04 | 0.00665 (McCurley) | 207.2 | 535.3 | 488.6 | 2.71 |
| 23.03 | 0.01354 | 128.4 | 257.1 | 235.1 | 3.14 |
| 100 | 0.04044 | 66.5 | 93.9 | 86.8 | 4.61 |
| 1000 | 0.04919 | 80.8 | 96.0 | 90.5 | 6.91 |
| 2995 | 0.04976 | 92.1 | 105.4 | 100.1 | 8.00 |

  - "One-quadruple" replaces N_K(1) by 4 (a single off-line quadruple). It is not a valid detector; it shows that the count is
    not what blocks D″.
  - Theorem C certifies at most L ≤ 8 on its range, and the class ceiling sits at log ℓ + O(1).
- **PREREG T3 (L_D″ ≥ 30): HIT** (≥ 66.34).
- **The case D ≠ D₁ (PROVED).** A real zero of L(s, χ_D), D ≠ D₁, is itself a zero of L_q other than β₁. DH-1 bounds it by the same
  η ≤ ½ − δ_DH that bounds the far field, so D″'s margin η − η_m is ≤ 0 and D″ never fires. Only the exceptional zero itself has
  a margin, and that margin is ≤ 0.0500023.

**Proposition DH-5 (monotonicity; PROVED).**
- Case (i)'s zero-side information is: other zeros with β > ½ and |γ| ≤ T lie left of 1 − δ_DH, plus McCurley's uniqueness.
- It is implied by (Iso_K) together with (R_δ): "no real zero other than β₁ above 1 − δ_DH".
- So any statement "case (i) ⇒ R_K(g) < 0" is also a theorem under (Iso_K) + (R_δ). The best detection threshold under case (i)
  is never below the best one under (Iso_K) + (R_δ).
- Other real zeros only lower R_K(g) on the planted odd sector (rk2/A Lemma D1), so (R_δ) cannot help detection.
- **How DH could help, and why it does not.**
  - DH could enter only by replacing (F_h), and DH-1(d) shows it cannot.
  - It could also have let a in Ξ_rest go below ½. It cannot: Lemma D3's Euler-product step needs σ = ½ + a > 1 (rk2/A :186).
- **PREREG T5: HIT.**

## 3. Case (ii): no exceptional zero in a range

**Proposition DH-4 (the dichotomy is inert on the window's prime side; PROVED by inspection of CITED-READ statements, plus
CITED-RECORD Corollary O′).**
- **(a) Inspection.** Every dichotomy statement read in §1 concerns zeros (in σ > 1 − 0.0501 or the McCurley/LZZ widths) or
  L(1, χ₁): BGTZ (1.2), Cor. 1.1, Cor. 1.2, Thm 1.3, Thms 2.6–2.7, Lemma 2.8; LZZ Thm 1.1, Cor. 1.2, Cor. 1.3. None constrains
  any finite set of values χ_D(p). BGTZ's proofs use χ only through a(n) ≥ 0, multiplicativity and convexity.
- **(b) Consequence.** A certification law in 𝒞_DP gets no window-local prime input beyond class C. R_K on V_L depends only on Γ,
  the conductor, the pole and Λ_K(n) for n ≤ e^{2L} (rk2/B :61–62, PROVED there), so the class members of Theorem O remain the
  window data the law must face.
  - Under case (ii) the zero side carries only McCurley's width ≤ 1/(10ℓ). A zero-side certification of R_K ≥ 0 would have to
    pay every zero the hypothesis allows below 1 − 1/(10ℓ) at |ĝ|-cost: the same arithmetic as DH-3, with δ* ≤ 0.0078. It is
    hopeless on V_L for L ≤ 8.
- **(c) What a gain would mean.**
  - By Corollary O′ (rk2/A :325–330, bb ✓): for D with no prime factor ≤ e^{2L′}, any law certifying R_K ≥ 0 on V_{L′} with
    L′ > L_ceil(ℓ) proves a split prime p ≤ e^{2L′} ≈ (cℓ)².
  - A law under case (ii) that beats L_ceil would therefore, through DH-6, give that bound for all D with |D| ≤ Q except at most
    one: an effective Ankeny-scale least-split-prime theorem. That goes beyond Landau–Page, so it is CANDIDATE-shaped.
  - None is claimed and none was found. Whether one exists is not decided here (OPEN 2).
- **The window law that does hold under (ii)** is Theorem C (D-uniform, unconditional), with the ceiling of Theorem O.
- **Per-field certified windows** beat the sharp ceiling for particular D (rk2/A1 records, 0.46–0.72 beyond: S :153). They are
  computations with the field's actual χ_D(p), not laws (KT-RK3 item 2).
- **PREREG T6: HIT.**

**Lemma R (windows do not resolve the Landau–Page scale; PROVED).**
- For g ∈ L²[−L, L] and 0 < η, η′ < ½:
  |O_η(g) − O_{η′}(g)| ≤ |η − η′|·‖g‖·‖v cosh(v/2)‖_{L²[−L,L]} ≤ |η − η′|·L·‖g‖·(sinh L + L)^{1/2}.
  The same holds for E_η. (Mean value theorem: |sinh ηv − sinh η′v| ≤ |η − η′||v|cosh(v/2).)
- The pair term is 2(|E_η|² − |O_η|²) and |O_{1/2}(g)| is at most ‖g‖(sinh L − L)^{1/2}. Moving the real zero by the Landau–Page
  width 1/(20 log Q) therefore changes every window functional on V_L by relative order L/(20 log Q).
- On L ≤ L_ceil ≈ log ℓ + 0.14 that is ≈ 0.015 for ℓ ≥ 12.9. This is L/(20 log Q) ≈ 0.0105 times the norm-ratio factor
  ((sinh L + L)/(sinh L − L))^{1/2} ≈ 1.47 at L ≈ 2.7. The earlier figure 0.014 omitted that factor (bb N-1).
- So no window law at log scale can sharpen the dichotomy's threshold. "Exceptional" and "non-exceptional but near 1" look the same
  on V_L.

## 4. (iii) The combined statement and its strength

**Proposition DH-6 (explicit Landau–Page; PROVED from BGTZ (1.2) and LZZ Thm 1.1).**
- **(a) One field per range.** For every Q ≥ 4, at most one fundamental D < 0 with |D| ≤ Q has a real zero in (1 − 1/(20 log Q), 1).
  - *Proof.* For two such D ≠ D′, q = lcm(|D|, |D′|) ≤ Q² and q ≥ 12. Both real zeros are zeros of L_q (Lemma DH-0) in
    Re s > 1 − 1/(10 log q), against (1.2)'s "at most one zero". ∎
- **(b) Its own modulus.** That zero is simple, and it is the only zero of L_{|D|} in McCurley's region.
- **(c) Repulsion.** If it exists, every other zero of every L(s, χ) mod q (|γ| ≤ T, β > ½) satisfies DH-1. Effectively that is
  1 − β > δ_DH ≤ 0.0500023, i.e. more than Landau's 1/(10 log qT) only by DH-1(c)'s margin.
- **(d) Verified range.** No such D exists with |D| ≤ 10¹⁰, even with 1/(5 log|D|) (LZZ).

**Strength.**
- The window method adds nothing to DH-6:
  - DH-2 (no overlap for 𝒟_DH⁺ on [12.90, 2995.455));
  - DH-3 (the natural member fires at L ≥ 66, against certification at ≤ 8);
  - DH-4 (no prime-side input);
  - Lemma R (no resolution at the 1/ℓ scale).
- So the combined statement is **exactly Landau–Page: effective except for at most one D per range**. That is the lead's registered
  expectation. **PREREG T7: HIT.** No gain, no candidate, no STOP.

**Where the effective constant comes from (Siegel's ineffectivity respected).**
- The width 1/10 is McCurley's: effective and explicit.
- The DH region's constants come from BGTZ Cor. 1.1. It uses Thorner–Zaman's explicit convexity (A = 3, θ = ¼) and Bordignon's
  explicit B = 100 at ε = ½.
- The only place an ineffective constant could enter is a D-uniform lower bound on ε₁ = 1 − β₁ stronger than the √q scale: Siegel's
  ε < ½ (BGTZ Thm 2.6), and the ineffective Cor. 1.2 built on it. Neither is used.
- Consequently every case (i) statement here is uniform only through Bordignon, and that is why δ_DH ≤ 1/20 (the ½ in √q
  against c₁ = 10).

## 5. Controls (PREREG §3)

| control | result |
|---|---|
| FC-A: F_t (rk2/A §6.6; D = −20; σ₀ = 0.8, 0.95) | Excluded by NO law here. Named failing inputs: BGTZ (4.2)–(4.3) need a(n) = Σ_{d∣n}χ₁(d) multiplicative and ≥ 0; F_t's coefficients are SIGNED (c_t(2) = −0.640) and not supported on prime powers (c_t(6) ≠ 0) (rk2/A :409–411). Also q = 20 < 4·10⁵ (Cor. 1.1 not applicable), and 1 − β = 0.2, 0.05 > McCurley's 0.03338 (CERTIFIED; out (d)). **PASS** |
| FC-B: Epstein E_Q, D = −232, −235, −403, −427 (rk2/B) | Excluded by NO law here. Positivity is NOT the failing step (c_E ≥ 0 holds to n ≤ 400 for these D, rk2/B :126–127). The named step is multiplicativity, the Euler product (4.3) and the factorisation F = L(s, χ)L(s, χχ₁) in BGTZ's Prop. 5.1: E_Q has no χ₁ with a = 1 ∗ χ₁ (a(119) ≠ a(7)a(17) at −427, rk2/B :133). 1 − β = 0.336, 0.330, 0.185, 0.176 against McCurley widths 0.0184, 0.0183, 0.0167, 0.0165 (CERTIFIED; out (d)). **PASS** |
| FC-C: FC4 planted pairs (formal) | Not L-functions, so no dichotomy statement applies, and nothing is excluded. **PASS (by type)** |
| FC-D: Siegel ineffectivity | Every constant traced (§4). No D-uniform bound on 1 − β₁ beyond Bordignon is produced. **PASS** |

**Disclosure (ORTH-1 lesson).**
- As numerical exclusion tests these controls cannot fail: this memo proves no exclusion law, and every control sits outside the
  McCurley width and below BGTZ's q > 4·10⁵.
- Their content is the named failing step, which is a structural check, not a test.
- The failable tests of this memo are T1–T3 (numbers that a successful source would move) and the falsifiers of T4 and T6.

## 6. KT-RK3 scoring (PLAN §4, IN FORCE), KT60, CORE

| item | status |
|---|---|
| 0 Statement exact | No exclusion claimed. The results are exact: DH-1 (ℓ ≥ 12.899, T ≥ 4, all admissible ε₁; widths certified); DH-2 (class 𝒟_DH⁺, ℓ ∈ [12.90, 2995.455), every η ∈ (0, ½)); DH-3 (ℓ ∈ [12.899, 2995.5], L ≥ 66.34); DH-6 (every Q ≥ 4) |
| 1 Labels | Every step labelled. Load-bearing CITED-READ: BGTZ (1.2), Cor. 1.1, Thm 2.7, proof inputs; LZZ Thm 1.1 (unrefereed computation). Load-bearing CITED-RECORD: S Theorems X̃/B0; rk2/A Theorem D′, Lemma D5, Corollary O′, HSW count. Numbers CERTIFIED |
| 2 Uniformity | DH-1's sup is proved for every q (analytic bound) and certified on cells with proved monotonicity. DH-2 is a theorem on the stated range. DH-3 is certified on cells covering the range |
| 3 Circularity | (3a) No Σp^{−1/2−iT}-type or χ-sum input at polylog length is used. The dichotomy inputs are unconditional named theorems (McCurley, BGTZ, Bordignon), and none is RH-strength. (3b) Not needed: no realisability claim; Theorem O's members are used as in S. (3c) The Euler-product inputs are named: Λ_K ≥ 0 (D, D″); a = 1 ∗ χ₁ ≥ 0 multiplicative (BGTZ); class C (certification) |
| 4 Detection | Height 0, via rk2/A Theorem D/D′ and S's 𝒟_0. W1C Theorem A is not used. (Iso_K)/(F_h) remain HYPOTHESES (CONDITIONAL): DH-1(d) proves that the dichotomy does not discharge them |
| 5 Calibration | FC-A to FC-D (§5). DH's off-line zeros and EP5 do not apply: complex zeros of non-Euler objects, outside class C at the Euler-product input (rk2/A §7, unchanged). The minimal pair: BGTZ's machinery fails EP5/E_Q at multiplicativity (§5), as clause (vi) proposes |
| 6 Known limits | Consistent with Siegel (ineffective, unused), Landau–Page (reproduced, DH-6), Deuring–Heilbronn (BGTZ; reproduced, DH-1), GGZ and CI (nothing excluded) |
| 7 Governance | bb PASS, CONFIRMED (REVIEW_RK3_DH e389dd5f; dh_arb.py re-run, exact match). Nothing leaves the team |

- **Gate (exclusion): NO.**
- **Early stop (a) (a proved barrier) extended:** S's B0 barrier now covers the dichotomy-augmented detectors 𝒟_DH⁺ (DH-2), and
  the natural member is quantified (DH-3).
- **KT60 declaration: outcome (α).** Fed ζ_K, the window mechanism with dichotomy input concludes nothing about β₁ beyond the
  literature's own Landau–Page / DH statements (DH-6), which it merely reproduces. (γ) is checked: the only repulsion statements
  are BGTZ's own, quoted with their constants.
- **(Derived sign lost) (CORE v18.4).**
  - (i) is avoided: no multiplicative weight is used.
  - (ii) is inherited, not avoided: the barrier DH-2 is S's pole/majorant mechanism.
  - The dichotomy derives no sign for R. Its signs (a(n) ≥ 0 and the positivity in (5.4)) are signs of Dirichlet coefficients of
    ζL(s, χ₁), and they buy zero-free regions only within 0.0501 of the 1-line.

**Proposed CORE sentence (for the lead; NOT applied).**
> RK-3 DH: the Siegel-zero dichotomy buys RK windows nothing beyond Landau–Page. Explicit DH (BGTZ Cor. 1.1 with Bordignon's
> effective bound) repels other zeros by at most 0.0501 from the 1-line (vacuous for q ≤ 3.4·10⁶), so it never supplies
> Theorem D′'s low-height GRH hypothesis. Every majorant detector using it is inside S's B0 barrier, its natural member fires
> only at L ≥ 66 (certification reaches ≤ 8), and no dichotomy statement constrains polylog χ_D(p). The combined result is
> explicit Landau–Page: at most one D with |D| ≤ Q has a real zero above 1 − 1/(20 log Q), and none for |D| ≤ 10¹⁰ (LZZ).

## 7. Predictions against outcomes (PREREG 549e25ea)

| prediction | outcome |
|---|---|
| T1: sup δ_DH ∈ [0.045, 0.06]; success (≥ ½) predicted to FAIL | **HIT**: 0.049764 (ℓ ≤ 2995.5); < 0.0500023 for all q; success FAILS |
| T2: ℓ₀ ∈ [15, 40] | **HIT** (15.0271, at the edge) |
| T2: ℓ₁ ∈ [20, 80] | **MISS**: 17.58 (DH beats McCurley earlier than predicted) |
| T3: L_D″ ≥ 30 on the range | **HIT**: certified ≥ 66.34; located firing 90–612 |
| T4: 𝒟_DH⁺ inside B0 | **HIT** (PROVED, DH-2) |
| T5: monotonicity | **HIT** (PROVED, DH-5) |
| T6: no polylog prime-side constraint | **HIT** (inspection, DH-4) |
| T7: combined = Landau–Page | **HIT** (DH-6 + §4) |
| T8: verified ranges | **HIT** (LZZ / Watkins as quoted) |

## 8. OPEN

1. **Non-majorant detectors** (zero counting with explicit N(T) in place of F; zero density; large sieve) are outside 𝒟_DH⁺, as
   in S OPEN 1. DH gives such detectors nothing on the on-line part, since DH says nothing about on-line zeros. Whether a
   counting detector plus DH meets the ceiling is not decided here. A0's density heuristic (rk2/A :527) puts the counting
   detector at the ceiling to leading order.
2. **Least split prime from the dichotomy.**
   - Does "no exceptional zero" (McCurley / LZZ) imply a split prime ≤ (log|D|)^A for some fixed A? DH-4(c) shows this is exactly
     what any 𝒞_DP gain would need.
   - FROM MEMORY: known unconditional bounds are power-of-|D|, and (log)² is GRH (Ankeny/Bach). Not read here.
   - The way around would be an explicit short-Euler-product approximation of L(1, χ) at polylog length. It is not provided by
     any source read.
3. **"β₁ ⇒ inert window pattern at D₁".**
   - If β₁ forced χ_{D₁}(p) = −1 for all p ≤ e^{2L}, then R_K = R_inert on V_L (Corollary O′'s reduction). The ceiling for that
     single member is higher at small L (G_inert,odd(3) = 16.31 against G_split(3) = 24.25, S table).
   - But a sound detector can then fire only where R_inert is itself indefinite, so no overlap is possible, trivially.
   - In any case no read source gives such a pattern statement. FROM MEMORY: the classical "χ₁(p) = −1 for most p" holds for
     primes in ranges like [q^A, q^B], not at polylog scale.
4. **The two-field (biquadratic) Weil form** ζ_{K₁K₂} = ζL(χ_D)L(χ_{D′})L(χ_{DD′}), with both real zeros as targets.
   HEURISTIC leading constants: conductor ≈ 4ℓ, certification e^L ≈ 4ℓ/5, ceiling ≈ 4ℓ/3, Theorem-D-type detection e^{L} ≈ 4ℓ.
   The certification-to-detection ratio improves slightly (5 against 6), but the ceiling-to-detection ratio worsens (3 against 2).
   Not computed or certified.
5. **LZZ's Theorem 1.1** is an unrefereed computation, not reproduced. It is used only for the verified-range remark (T8), never
   load-bearing for DH-1 to DH-6.
6. **ℓ > 2995.5** for DH-2 inherits S's OPEN 3. DH-1's width bound holds for all q, and DH-3's mechanism (Δ ≤ 0.0501 against
   L ≈ log ℓ) extends with L_D″ ≳ log(Cℓ)/0.1. That is a trend, not certified beyond 2995.5.

## 9. Files (rk3/DH/; md5)

- PREREG_LEAD.md 9cf3bbf9 (unedited); **PREREG.md 549e25ea**.
- dh_arb.py **c0f2f487**, the run of record (17:43:23–26). The times of runs 1–2 come from this session's tool-result
  timestamps (22:42:48Z and 22:43:05Z = 17:42:48 and 17:43:05 local). Their outputs were overwritten by run 3 and their script
  versions were edited in place, so no file mtimes survive for them.
  - **Run 1** (about 17:42:44–48), after the PREREG. It crashed in a print statement after (a), (b) and the certified part of (c).
    It decided nothing that run 3 does not reproduce: the same numbers, including 66.3411.
  - **Run 2** (about 17:43:01–05), after the PREREG. It widened the firing search (doubling to 1e5). It decided nothing beyond
    run 3; its numbers are identical.
  - **Run 3** (17:43:23–26), the run of record. It made Lemma D5's constant exact (it had been 9.66037, rounded the wrong way by
    1e−6). No number in (a)–(b) changed, and the certified bound 66.3411 was identical in runs 1–3.
- out/dh_arb.out 778a6ec7; out/dh_arb.json 0a3c35d8; out/run.log 2b7733f3; out/DONE.
- Environment: python-flint 0.9.0 ([local venv]), prec 128, BLAS threads 1, 1 worker.
